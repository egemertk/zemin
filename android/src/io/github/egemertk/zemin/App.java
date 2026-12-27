package io.github.egemertk.zemin;

import android.app.Activity;
import android.content.ComponentName;
import android.content.Intent;
import android.content.pm.PackageManager;
import android.net.Uri;
import android.os.Bundle;
import android.webkit.JavascriptInterface;
import android.webkit.WebResourceError;
import android.webkit.WebResourceRequest;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;

/** Siteyi tam ekran acar. Oyun guncellemeleri siteden gelir, APK'yi yenilemek gerekmez. */
public class App extends Activity {
  static final String HOST = "egemertk.github.io", URL = "https://" + HOST + "/zemin/";
  WebView w;

  @Override protected void onCreate(Bundle b) {
    super.onCreate(b);
    w = new WebView(this);
    w.setBackgroundColor(0xff1b1c1f);
    w.setVerticalScrollBarEnabled(false);
    w.setHorizontalScrollBarEnabled(false);
    WebSettings s = w.getSettings();
    s.setJavaScriptEnabled(true);
    s.setDomStorageEnabled(true);
    s.setTextZoom(100);
    s.setMediaPlaybackRequiresUserGesture(false);
    s.setAllowFileAccess(false);
    s.setUserAgentString(s.getUserAgentString() + " ZeminApp/1");
    w.addJavascriptInterface(new Bridge(), "ZeminApp");
    w.setWebViewClient(new WebViewClient() {
      @Override public boolean shouldOverrideUrlLoading(WebView v, WebResourceRequest r) {
        Uri u = r.getUrl();
        if (HOST.equals(u.getHost()) && "https".equals(u.getScheme()) && !String.valueOf(u.getPath()).endsWith(".apk")) return false;
        try { startActivity(new Intent(Intent.ACTION_VIEW, u)); } catch (Exception e) { }
        return true;
      }
      @Override public void onReceivedError(WebView v, WebResourceRequest r, WebResourceError e) {
        if (r.isForMainFrame()) v.loadDataWithBaseURL(null, "<meta name=viewport content='width=device-width'><body style='background:#1b1c1f;color:#f1ebde;font:18px sans-serif;display:grid;place-items:center;height:90vh;text-align:center'><div>Zemin'in ilk a&ccedil;&#305;l&#305;&#351;&#305; i&ccedil;in internet gerekiyor.<br><br><a style='color:#f1ebde' href='" + URL + "'>Tekrar dene</a></div>", "text/html", "utf-8", null);
      }
    });
    w.setDownloadListener(new android.webkit.DownloadListener() {
      public void onDownloadStart(String u, String a, String d, String m, long l) { try { startActivity(new Intent(Intent.ACTION_VIEW, Uri.parse(u))); } catch (Exception e) { } }
    });
    setContentView(w);
    if (b == null || w.restoreState(b) == null) w.loadUrl(URL);
  }

  class Bridge {
    @JavascriptInterface public int version() {
      try { return getPackageManager().getPackageInfo(getPackageName(), 0).versionCode; } catch (Exception e) { return 0; }
    }
    /** Ana ekran simgesi: .Main varsayilan, .K1-.K3 digerleri. Once yenisi acilir, sonra digerleri kapanir. */
    @JavascriptInterface public void setIcon(final int n) {
      if (n < 0 || n > 3) return;
      runOnUiThread(new Runnable() { public void run() {
        String[] a = {".Main", ".K1", ".K2", ".K3"};
        PackageManager p = getPackageManager(); String k = getPackageName();
        try {
          p.setComponentEnabledSetting(new ComponentName(k, k + a[n]), PackageManager.COMPONENT_ENABLED_STATE_ENABLED, PackageManager.DONT_KILL_APP);
          for (int i = 0; i < a.length; i++) if (i != n) p.setComponentEnabledSetting(new ComponentName(k, k + a[i]), PackageManager.COMPONENT_ENABLED_STATE_DISABLED, PackageManager.DONT_KILL_APP);
        } catch (Exception e) { }
      } });
    }
    @JavascriptInterface public void share(final String t) {
      runOnUiThread(new Runnable() { public void run() {
        startActivity(Intent.createChooser(new Intent(Intent.ACTION_SEND).setType("text/plain").putExtra(Intent.EXTRA_TEXT, t), "Davet linki"));
      } });
    }
  }

  @Override public void onBackPressed() {
    w.evaluateJavascript("!!(window.zeminBack&&zeminBack())", new android.webkit.ValueCallback<String>() {
      public void onReceiveValue(String v) { if (!"true".equals(v)) moveTaskToBack(true); }
    });
  }
  @Override protected void onSaveInstanceState(Bundle b) { super.onSaveInstanceState(b); w.saveState(b); }
  @Override protected void onPause() { super.onPause(); w.onPause(); }
  @Override protected void onResume() { super.onResume(); w.onResume(); }
}
