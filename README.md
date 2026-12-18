# FastSigns Morning Trivia for Fire TV

The morning-meeting trivia game as an app for the Amazon Fire TV Stick. It runs offline, with music and fonts built in, and plays entirely with the remote.

## Download

Direct link (type this into the Downloader app):

```
https://raw.githubusercontent.com/sergiosimi/fs-trivia/main/FastSigns-Morning-Trivia.apk
```

This link always points to the newest version.

## Install on a Fire TV Stick

1. On the Fire TV, open **Settings → My Fire TV → Developer Options**. If you don't see Developer Options, go to **Settings → My Fire TV → About** and click the device name 7 times.
2. Install **Downloader** (by AFTVnews) from the Fire TV app store.
3. In Developer Options, open **Install unknown apps** and turn **Downloader** on.
4. Open Downloader, type the link above into the URL box and press **Go**.
5. When the download finishes, choose **Install**, then **Open**. Afterwards you can choose **Delete** to remove the downloaded file; the app stays installed.

The app appears under **Your Apps & Channels**.

## Remote controls

| Button | Does |
| --- | --- |
| Arrows | Move the yellow highlight |
| OK (center) | Select |
| Back | Close a popup, then return to the menu, then exit |
| Menu (☰) | Open game settings |
| Play/Pause | Reveal the response |

## Updating

New versions replace `FastSigns-Morning-Trivia.apk` in this repository. Install a new version with the same link: it installs over the old one and keeps the leaderboard and settings.

## Source

`source/` has everything needed to rebuild the app:

- `source/index.html` and `source/music.mp3`: the game, the same as the browser version.
- `source/firetv/`: the Fire TV wrapper. `tv.js` adds remote-control navigation, `app/` is the Android app, and `build.sh` builds and signs the APK.

The signing key (`release.keystore`) is not in this repository, on purpose. Keep it somewhere safe: updates must be signed with the same key to install over the existing app. To build:

```
KEYSTORE=/path/to/release.keystore KS_PASS=yourpassword ./source/firetv/build.sh
```

Raise `versionCode` in `source/firetv/app/AndroidManifest.xml` before each new release.
