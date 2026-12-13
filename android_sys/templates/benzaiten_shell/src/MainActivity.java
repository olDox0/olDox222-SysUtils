package com.doxoade.benzaiten;

import android.app.Activity;
import android.os.Bundle;
import android.os.Handler;
import android.os.Looper;
import android.os.SystemClock;
import android.util.Log;
import android.webkit.JavascriptInterface;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.webkit.WebChromeClient;
import org.json.JSONObject;
import java.util.HashMap;
import java.util.Map;

public class MainActivity extends Activity {
    private WebView webView;
    private Handler ui;
    private static final String TAG = "BenzaitenMobile";
    private final long boot = SystemClock.elapsedRealtime();
    private final Map<String, Action> handlers = new HashMap<>();

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        ui = new Handler(Looper.getMainLooper());

        // Dispatcher real de ações
        handlers.put("sysutils:ping", p -> new JSONObject()
            .put("pong", true).put("uptime_ms", SystemClock.elapsedRealtime() - boot));
        handlers.put("sysutils:echo", p -> new JSONObject()
            .put("echoed", p.optString("text", "")).put("length", p.optString("text", "").length()));
        handlers.put("sysutils:android_status", p -> new JSONObject()
            .put("sdk_ready", true).put("device", "samsung SM-A225M").put("android", "13"));
        handlers.put("sysutils:heartbeat", p -> new JSONObject()
            .put("uptime_ms", SystemClock.elapsedRealtime() - boot).put("alive", true));
        handlers.put("telemetry:report", p -> {
            Log.i(TAG, "[HERMES_TELEMETRY] " + p.toString());
            return new JSONObject().put("acked", true);
        });

        webView = new WebView(this);
        WebSettings s = webView.getSettings();
        s.setJavaScriptEnabled(true);
        s.setDomStorageEnabled(true);
        s.setAllowFileAccess(true);
        s.setAllowContentAccess(true);
        webView.addJavascriptInterface(new HermesBridge(), "__dx_native__");
        webView.setWebViewClient(new WebViewClient());
        webView.setWebChromeClient(new WebChromeClient());
        webView.loadUrl("file:///android_asset/index.html");
        setContentView(webView);
    }

    @Override
    public void onBackPressed() {
        if (webView != null && webView.canGoBack()) webView.goBack();
        else super.onBackPressed();
    }

    public class HermesBridge {
        @JavascriptInterface
        public void send(String payload) {
            try {
                JSONObject req = new JSONObject(payload);
                String id = req.optString("id", "?");
                String action = req.optString("action", "");
                JSONObject body = req.optJSONObject("payload") != null
                    ? req.getJSONObject("payload") : new JSONObject();

                long t0 = SystemClock.elapsedRealtime();
                JSONObject res;
                Action h = handlers.get(action);
                if (h != null) {
                    res = h.handle(body);
                } else {
                    res = new JSONObject().put("message", "ação desconhecida: " + action);
                }

                JSONObject out = new JSONObject()
                    .put("id", id).put("action", action)
                    .put("status", h != null ? "success" : "error")
                    .put("payload", res);

                long rt = SystemClock.elapsedRealtime() - t0;
                Log.i(TAG, "[HERMES_RT] action=" + action + " rt_ms=" + rt);

                String json = out.toString();
                String esc = json.replace("\\", "\\\\").replace("'", "\\'")
                                 .replace("\n", "\\n").replace("\r", "\\r");
                final String js = "window.__dx_receive__('" + esc + "');";
                ui.post(() -> webView.evaluateJavascript(js, null));
            } catch (Exception e) {
                Log.e(TAG, "[HERMES_ERR] " + e.getMessage());
            }
        }
    }

    interface Action { JSONObject handle(JSONObject payload) throws Exception; }
}
