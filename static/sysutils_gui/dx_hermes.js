(function () {
  'use strict';
  var PENDING = {};
  var COUNTER = 0;
  var TIMEOUT_MS = 5000;
  var MAX_RETRIES = 2;

  // Logger visual no console Hermes da UI
  function uiLog(type, msg) {
    var el = document.getElementById('log-output');
    if (!el) return;
    var line = document.createElement('div');
    line.className = 'log-line ' + type;
    var time = new Date().toLocaleTimeString('pt-BR');
    line.textContent = '[' + time + '] ' + type.toUpperCase() + ' ' + msg;
    el.appendChild(line);
    el.scrollTop = el.scrollHeight;
  }

  // Define __dx_receive__ (resposta do backend)
  if (!window.__dx_receive__) {
    window.__dx_receive__ = function (raw) {
      try {
        var res = (typeof raw === 'string') ? JSON.parse(raw) : raw;
        var cb = PENDING[res.id];
        if (!cb) {
          uiLog('err', 'RECEBIDO sem callback: id=' + res.id);
          return;
        }
        if (res.status === 'success') {
          uiLog('in', '✓ ' + res.action + ' → ok (' + Object.keys(res.payload || {}).length + ' campos)');
          cb.resolve(res.payload || {});
        } else {
          uiLog('err', '✗ ' + res.action + ' → erro: ' + (res.payload && res.payload.message || 'desconhecido'));
          cb.reject(new Error((res.payload && res.payload.message) || 'Erro Hermes'));
        }
        clearTimeout(cb.timer);
        delete PENDING[res.id];
      } catch (e) {
        uiLog('err', 'FALHA ao parsear resposta: ' + e.message);
      }
    };
  }

  // Detecta host
  var isPC = (typeof window.__dx_send__ === 'function');
  var isAndroid = !!(window.__dx_native__ && typeof window.__dx_native__.send === 'function');

  uiLog('info', 'Hermes inicializado (host=' + (isPC ? 'benzaiten' : (isAndroid ? 'android' : 'mock')) + ')');

  window.__dx__ = {
    host: isPC ? 'benzaiten' : (isAndroid ? 'android' : 'mock'),

    call: function (action, payload, retryCount) {
      retryCount = retryCount || 0;
      return new Promise(function (resolve, reject) {
        var id = 'dx_' + (++COUNTER) + '_' + Math.random().toString(36).substr(2, 6);
        var entry = { resolve: resolve, reject: reject, action: action, retry: retryCount };

        var msg = JSON.stringify({ id: id, action: action, payload: payload || {} });

        if (isPC) {
          try {
            window.__dx_send__(msg);
            uiLog('out', '→ ' + action + ' (id=' + id.substr(-8) + ')');
          } catch (e) {
            uiLog('err', 'FALHA ao enviar: ' + e.message);
            reject(e);
            return;
          }
        } else if (isAndroid) {
          try {
            window.__dx_native__.send(msg);
            uiLog('out', '→ ' + action + ' (android)');
          } catch (e) {
            uiLog('err', 'FALHA android: ' + e.message);
            reject(e);
            return;
          }
        } else {
          uiLog('warn', 'MOCK: ' + action);
          setTimeout(function () { resolve({ status: 'mock' }); }, 100);
          return;
        }

        // Timeout
        entry.timer = setTimeout(function () {
          if (PENDING[id]) {
            delete PENDING[id];
            if (retryCount < MAX_RETRIES) {
              uiLog('warn', '⏱ timeout, retry ' + (retryCount + 1) + '/' + MAX_RETRIES);
              window.__dx__.call(action, payload, retryCount + 1).then(resolve, reject);
            } else {
              uiLog('err', '✗ TIMEOUT após ' + MAX_RETRIES + ' retries: ' + action);
              reject(new Error('Timeout: ' + action));
            }
          }
        }, TIMEOUT_MS);

        PENDING[id] = entry;
      });
    },

    send: function (action, payload) {
      return window.__dx__.call(action, payload);
    }
  };
})();
