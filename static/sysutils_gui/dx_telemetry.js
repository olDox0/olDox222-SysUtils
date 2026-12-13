/**
 * dx_telemetry.js — métricas de integração (latência, throughput, heartbeat)
 * Funciona em PC (Benzaiten) e Android (WebView) via __dx__.call
 */
(function () {
  'use strict';
  var T = {
    samples: [],          // round-trips
    max: 200,
    bytes_in: 0,
    bytes_out: 0,
    errors: 0,
    heartbeat: { last_ok: 0, fail: 0, state: 'unknown' },
    started: performance.now()
  };

  function rec(kind, data) {
    // Envia para o backend via Hermes (aparece no logcat/telemetria)
    try {
      if (window.__dx__ && window.__dx__.call) {
        window.__dx__.call('telemetry:report', { kind: kind, data: data });
      }
    } catch (e) {}
  }

  // Wrap do __dx__.call para medir round-trip + throughput reais
  var _origCall = window.__dx__ && window.__dx__.call;
  if (_origCall) {
    window.__dx__.call = function (action, payload) {
      var t0 = performance.now();
      var out = JSON.stringify(payload || {}).length;
      T.bytes_out += out;
      return _origCall.call(window.__dx__, action, payload).then(function (res) {
        var rt = Math.round(performance.now() - t0);
        var sz = JSON.stringify(res || {}).length;
        T.bytes_in += sz;
        T.samples.push(rt);
        if (T.samples.length > T.max) T.samples.shift();
        rec('roundtrip', { action: action, rt_ms: rt, bytes_in: sz, bytes_out: out });
        return res;
      }).catch(function (e) {
        T.errors++;
        rec('roundtrip_error', { action: action, err: String(e) });
        throw e;
      });
    };
  }

  // Percentis
  function pct(arr, p) {
    if (!arr.length) return 0;
    var s = arr.slice().sort(function (a, b) { return a - b; });
    return s[Math.floor((s.length - 1) * p)] || 0;
  }

  // Heartbeat ativo — a cada 5s, com watchdog
  function heartbeat() {
    var t0 = performance.now();
    window.__dx__.call('sysutils:heartbeat', { t: Date.now() })
      .then(function (res) {
        var rt = Math.round(performance.now() - t0);
        T.heartbeat.last_ok = Date.now();
        T.heartbeat.fail = 0;
        T.heartbeat.state = rt > 1500 ? 'degraded' : 'ok';
        rec('heartbeat', { rt_ms: rt, state: T.heartbeat.state,
                           uptime_ms: res && res.uptime_ms });
      })
      .catch(function () {
        T.heartbeat.fail++;
        if (T.heartbeat.fail >= 2) T.heartbeat.state = 'dead';
        rec('heartbeat_fail', { fail: T.heartbeat.fail, state: T.heartbeat.state });
      });
  }

  // Snapshot de telemetria (para UI / coleta)
  window.__dx_telemetry__ = {
    snapshot: function () {
      var up = Math.round(performance.now() - T.started);
      var el = up / 1000 || 1;
      return {
        p50_ms: pct(T.samples, 0.5),
        p95_ms: pct(T.samples, 0.95),
        max_ms: T.samples.length ? Math.max.apply(null, T.samples) : 0,
        calls: T.samples.length,
        errors: T.errors,
        bytes_in: T.bytes_in,
        bytes_out: T.bytes_out,
        throughput_kbps: ((T.bytes_in + T.bytes_out) * 8 / 1000 / el).toFixed(2),
        heartbeat: T.heartbeat,
        uptime_s: Math.round(el)
      };
    },
    heartbeat: heartbeat
  };

  // Loop de heartbeat
  setInterval(heartbeat, 5000);
  heartbeat(); // imediato

  // Reporta resumo periódico (a cada 10s)
  setInterval(function () {
    rec('summary', window.__dx_telemetry__.snapshot());
  }, 10000);

  console.info('[dx_telemetry] ativo — heartbeat + roundtrip + throughput');
})();
