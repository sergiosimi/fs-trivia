#!/bin/bash
# Builds and signs the Fire TV APK from ../index.html and ../music.mp3.
# Needs: aapt, dalvik-exchange, zipalign, apksigner, javac (Java 8+) and android.jar
#   Ubuntu/Debian: apt-get install aapt apksigner zipalign dalvik-exchange android-sdk-platform-23
# Signing: set KEYSTORE to the path of release.keystore and KS_PASS to its password.
#   Always sign with the same key, or the app won't install over the old one.
set -e
cd "$(dirname "$0")"
: "${KEYSTORE:?Set KEYSTORE to the path of release.keystore (the original signing key)}"
: "${KS_PASS:?Set KS_PASS to the keystore password}"
[ -f "$KEYSTORE" ] || { echo "Keystore not found: $KEYSTORE" >&2; exit 1; }
AJ=/usr/lib/android-sdk/platforms/android-23/android.jar
[ -f "$AJ" ] || AJ=$(ls /usr/lib/android-sdk/platforms/*/android.jar | head -1)
python3 make-html.py ../index.html tv.js app/assets/index.html
cp ../music.mp3 app/assets/music.mp3
rm -rf build && mkdir -p build/classes build/gen build/dex
aapt package -f -m -J build/gen -M app/AndroidManifest.xml -S app/res -I "$AJ"
javac -nowarn --release 8 -cp "$AJ" -d build/classes $(find app/src build/gen -name '*.java') 2>&1 | grep -v "warning\|^Note" || true
[ -f build/classes/com/fastsignsrgv/trivia/MainActivity.class ]
dalvik-exchange --dex --min-sdk-version=22 --output=build/dex/classes.dex build/classes
aapt package -f -M app/AndroidManifest.xml -S app/res -A app/assets -I "$AJ" -F build/unsigned.apk -0 mp3 -0 woff2
(cd build/dex && aapt add ../unsigned.apk classes.dex >/dev/null)
zipalign -f -p 4 build/unsigned.apk build/aligned.apk
apksigner sign --ks "$KEYSTORE" --ks-pass env:KS_PASS --key-pass env:KS_PASS --ks-key-alias trivia --out FastSigns-Morning-Trivia.apk build/aligned.apk
rm -f FastSigns-Morning-Trivia.apk.idsig
apksigner verify --print-certs FastSigns-Morning-Trivia.apk | head -2
ls -la FastSigns-Morning-Trivia.apk
echo "Before building a new version, raise versionCode in app/AndroidManifest.xml."
