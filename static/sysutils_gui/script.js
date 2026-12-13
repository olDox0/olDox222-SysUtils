'use strict';

function log(type, action, data) {
  var el = document.getElementById('log-output');
  if (!el) return;
  var line = document.createElement('div');
  line.className = 'log-line ' + type;
  var time = new Date().toLocaleTimeString('pt-BR');
  var dataStr = (typeof data === 'object') ? JSON.stringify(data) : String(data);
  line.textContent = '[' + time + '] ' + type.toUpperCase() + ' ' + action + ': ' + dataStr;
  el.appendChild(line);
  el.scrollTop = el.scrollHeight;
}

async function sendAction(action, payload) {
  log('out', action, payload);
  try {
    var res = await window.__dx__.call(action, payload);
    var st = document.getElementById('backend-status');
    st.textContent = 'Conectado ✔'; st.style.color = '#4caf50';
    log('in', action + ' → ok', res);
  } catch (e) {
    var st = document.getElementById('backend-status');
    st.textContent = 'Falha ✖'; st.style.color = '#f44336';
    log('err', action + ' → ' + e.message);
  }
}

// Expõe globalmente para onclick inline
window.sendAction = sendAction;
window.toggleTheme = function() {
  var body = document.body;
  var isNight = body.classList.contains('night');
  body.classList.toggle('night', !isNight);
  body.classList.toggle('day', isNight);
  var btn = document.getElementById('themeToggle');
  if (btn) btn.textContent = isNight ? '☾' : '☀';
  log('info', 'THEME_TOGGLE', { theme: isNight ? 'day' : 'night' });
};

document.addEventListener('DOMContentLoaded', function () {
  log('info', 'DOM_READY', {});

  var host = (window.__dx__ && window.__dx__.host) || 'unknown';
  document.getElementById('platform-status').textContent =
    (host === 'benzaiten') ? 'Desktop (Benzaiten)' :
    (host === 'android') ? 'Android (WebView)' : 'Browser (mock)';

  // Listener direto (não depende de onclick inline)
  var themeBtn = document.getElementById('themeToggle');
  if (themeBtn) {
    themeBtn.addEventListener('click', window.toggleTheme);
  }

  document.getElementById('btn-ping').addEventListener('click', function () {
    sendAction('sysutils:ping', { msg: 'click' });
  });
  document.getElementById('btn-android').addEventListener('click', function () {
    sendAction('sysutils:android_status', {});
  });
  document.getElementById('btn-echo').addEventListener('click', function () {
    sendAction('sysutils:echo', { text: 'teste' });
  });

  log('info', 'HEARTBEAT: testando ponte...');
  sendAction('sysutils:ping', { msg: 'init' });
});
