package com.fastsignsrgv.trivia;

import android.app.Activity;
import android.graphics.Color;
import android.os.Bundle;
import android.view.KeyEvent;
import android.view.View;
import android.view.Window;
import android.view.WindowManager;
import android.webkit.ValueCallback;
import android.webkit.WebChromeClient;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;

public class MainActivity extends Activity {
  private WebView web;

  @Override protected void onCreate(Bundle b) {
    super.onCreate(b);
    requestWindowFeature(Window.FEATURE_NO_TITLE);
    getWindow().addFlags(WindowManager.LayoutParams.FLAG_FULLSCREEN | WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
    web = new WebView(this);
    web.setBackgroundColor(Color.rgb(0, 0x1b, 0x5e));
    WebSettings s = web.getSettings();
    s.setJavaScriptEnabled(true);
    s.setDomStorageEnabled(true);
    s.setDatabaseEnabled(true);
    s.setMediaPlaybackRequiresUserGesture(false);
    s.setAllowFileAccess(true);
    s.setLoadWithOverviewMode(true);
    s.setUseWideViewPort(true);
    web.setWebViewClient(new WebViewClient() {
      @Override public boolean shouldOverrideUrlLoading(WebView v, String url) { return !url.startsWith("file:///android_asset/"); }
    });
    web.setWebChromeClient(new WebChromeClient());
    web.setFocusable(true);
    web.setFocusableInTouchMode(true);
    setContentView(web);
    hideBars();
    if (b != null) web.restoreState(b); else web.loadUrl("file:///android_asset/index.html");
    web.requestFocus();
  }

  private void hideBars() {
    getWindow().getDecorView().setSystemUiVisibility(View.SYSTEM_UI_FLAG_FULLSCREEN | View.SYSTEM_UI_FLAG_HIDE_NAVIGATION
        | View.SYSTEM_UI_FLAG_IMMERSIVE_STICKY | View.SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN | View.SYSTEM_UI_FLAG_LAYOUT_HIDE_NAVIGATION);
  }

  @Override public void onWindowFocusChanged(boolean f) { super.onWindowFocusChanged(f); if (f) hideBars(); }

  @Override public boolean dispatchKeyEvent(KeyEvent e) {
    int k = e.getKeyCode();
    if (k == KeyEvent.KEYCODE_BACK || k == KeyEvent.KEYCODE_ESCAPE) {
      if (e.getAction() == KeyEvent.ACTION_UP) {
        web.evaluateJavascript("window.__tvBack?window.__tvBack():'0'", new ValueCallback<String>() {
          @Override public void onReceiveValue(String v) { if (v == null || !v.contains("1")) finish(); }
        });
      }
      return true;
    }
    if (k == KeyEvent.KEYCODE_MENU) {
      if (e.getAction() == KeyEvent.ACTION_UP) web.evaluateJavascript("window.__tvMenu&&window.__tvMenu()", null);
      return true;
    }
    return super.dispatchKeyEvent(e);
  }

  @Override protected void onSaveInstanceState(Bundle o) { super.onSaveInstanceState(o); web.saveState(o); }
  @Override protected void onPause() { super.onPause(); web.evaluateJavascript("var a=document.getElementById('bgm');if(a){window.__bgmWas=!a.paused;a.pause();}", null); web.onPause(); }
  @Override protected void onResume() { super.onResume(); web.onResume(); hideBars(); web.evaluateJavascript("var a=document.getElementById('bgm');if(a&&window.__bgmWas)a.play().catch(function(){});", null); }
  @Override protected void onDestroy() { if (web != null) web.destroy(); super.onDestroy(); }
}
