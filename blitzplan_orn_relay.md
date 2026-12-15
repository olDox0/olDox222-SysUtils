\# 📜 BLITZPLAN — ORN\_RELAY: Inferência ORN sobre Doxcom P2P (v1.0)



\*\*Protocolo:\*\* ProDeNov 1.2.1 | PASC-6.1 | W5H

\*\*Subsistema:\*\* orn\_relay | \*\*Transporte:\*\* doxcom\_sys (UDP 47880 + TCP 47881)

\*\*Decisões travadas:\*\* host=Bluebaby · modelo=Qwen2.5-Coder · batch · SHA=git commit ·

relay consultante · peer sumiu=informa-e-para · storage home-based



\---



\## 1. W5H



| Pergunta | Resposta |

|---|---|

| O quê | Canal LAN seguro Amaranth→Bluebaby para o painel ORN do Doxly consumir inferência Qwen sem ORN instalado no Amaranth |

| Quem | Cliente: Doxly (14\_orn\_ai\_panel) + `sysutils doxnet orn-ask` · Host: `orn relay` (Bluebaby) |

| Onde | doxcom\_sys (protocolo) · ORN\_proj/engine/tools/orn\_relay (host) · Sysutils\_proj/cli (cliente) · template 14 (UX) |

| Quando | Sob demanda (Alt+I → Enter); presença contínua via beacon 2.5s |

| Quanto | Batch 1 req→1 resp; prompt ≤ 256KB; timeout default 120s; zero retry automático |

| Como | Frames ORN\_\* sobre framing DOXN existente; handshake SHA-256 do commit; relay consulta orn-server |

| Por quê | Amaranth (Celeron) sem storage para ORN; Bluebaby (i5) é o dono do modelo |



\## 2. Arquitetura



AMARANTH (cliente)                     BLUEBABY (host)

┌───────────────────────────┐          ┌───────────────────────────┐

│ 14\_orn\_ai\_panel.lua       │          │ orn-server TCP 8371       │

│  mode="relay"             │          │  └─ Qwen2.5-Coder (DONO)  │

│  └─ shim .cmd →           │          │ orn\_relay daemon          │

│     sysutils doxnet       │  LAN     │  ├─ DiscoveryBeacon+meta  │

│     orn-ask --target bb   │◄────────►│  ├─ NodeServer 47881      │

│  poll resp file (250ms)   │          │  └─ handler → to\_thread(  │

└───────────────────────────┘          │       server\_client.query)│

&#x20;                                      └───────────────────────────┘

Relay NUNCA carrega modelo e NUNCA starta server: só consulta (decisão de segurança).



\## 3. Protocolo (extensão do framing DOXN)



MsgType novos (sem colidir com 1-7, 99):

&#x20; ORN\_HELLO=10      {sha256, node\_id, codename, ts, model\_wanted}

&#x20; ORN\_HELLO\_ACK=11  {sha\_ok, model\_alias, server\_online}

&#x20; ORN\_INFER\_REQ=12  {req\_id, prompt, max\_tokens, timeout\_s}

&#x20; ORN\_INFER\_RESP=13 {req\_id, text, elapsed\_s}

&#x20; ORN\_INFER\_ERR=14  {req\_id?, code, msg}



Códigos de erro: SHA\_DRIFT · SERVER\_OFFLINE · SERVER\_ERROR · TIMEOUT ·

QUOTA · PROTOCOL



Sequência: HELLO → verifica SHA → ACK → REQ → query(8371) → RESP|ERR → fecha.

SHA = HEAD git do repo de doxcom\_sys, lido em Python puro:

&#x20; .git/HEAD → ref → refs/... (fallback packed-refs); sem binário git.

Beacon meta anuncia {orn\_relay: true, sha256, model\_alias} → pré-check do

cliente antes do TCP (fail fast).



\## 4. Política informa-e-para (D5)



\- Qualquer ERR → bridge escreve `ERROR:<code>: <msg>` no resp file.

\- Painel renderiza ❌ nomeado, seta estado `stopped`, \*\*zero retry\*\*.

\- Rearme somente explícito: comando `doxoade:orn-rearm` ou clique no chip.

\- Relay não starta orn-server; se offline → SERVER\_OFFLINE nomeado.



\## 5. Fases + DoD



\### F0 — Fundação (pré-requisitos)

\- \[ ] T0.1 config.py: STORAGE\_DIR = DOXCOM\_HOME ou \~/.doxoade/doxcom/ (+ self-test)

\- \[ ] T0.2 Firewall rules aplicadas 1x nos dois nós; `doxnet peers` cruzado OK

\- \[ ] T0.3 `doxnet status` exibe sha; sha idêntico nos dois nós após sync

DoD: discovery ≤5s; identidade estável independente de cwd; sha igual.



\### F1 — Protocolo (doxcom\_sys)

\- \[ ] T1.1 MsgType 10-14 em framing.py

\- \[ ] T1.2 NodeServer.register\_handler(MsgType, coro) (server genérico)

\- \[ ] T1.3 doxcom\_sys/transfer/orn\_client.py: orn\_ask() + self-test loopback

&#x20;     (hello ok, SHA\_DRIFT rejeita, req/resp eco)

DoD: loopback verde; `doxnet msg/send` sem regressão.



\### F2 — Relay host (ORN\_proj)

\- \[ ] T2.1 engine/tools/orn\_relay/daemon.py (beacon+meta, server, handler,

&#x20;     to\_thread(query), timeouts, códigos de erro, pid lock)

\- \[ ] T2.2 CLI `orn relay start|stop|status` (status: pid, sha, server online)

\- \[ ] T2.3 Self-test loopback no Bluebaby (target = próprio codename)

DoD: orn-ask local retorna texto Qwen ≤5s (server quente); SERVER\_OFFLINE nomeado.



\### F3 — Cliente + painel

\- \[ ] T3.1 `sysutils doxnet orn-ask --target --req --resp --tokens` (pré-check

&#x20;     sha via beacon meta; exit codes mapeados)

\- \[ ] T3.2 Painel: mode="relay" no contrato orn\_panel.json; spawn sysutils via

&#x20;     shim .cmd; chip host+estado; `doxoade:orn-rearm`

\- \[ ] T3.3 Harness Lua: stubs do modo relay (28+ checks)

DoD: Alt+I no Amaranth → resposta real do Bluebaby; peer morto → 1 ❌ + stopped.



\### F4 — Validação \& endurecimento

\- \[ ] Matriz de falhas: kill relay → PEER\_GONE; kill server → SERVER\_OFFLINE;

&#x20;     commit divergente → SHA\_DRIFT; firewall off → TIMEOUT; AP-isolation →

&#x20;     pino host\_ip no contrato (fallback discovery)

\- \[ ] Atualizar blitz\_integracao\_IDE\_ORN.md + registro de debts

DoD: todos os erros nomeados; nenhum loop; nenhum spawn de janela.



\## 6. Matriz Typhon (riscos)



| Risco | P | I | Mitigação |

|---|---|---|---|

| SHA drift falso (repo não syncado) | Média | Médio | ERR nomeado com instrução "git pull"; status exibe sha |

| Relay duplicado (2 daemons) | Baixa | Alto | pid file + lock; start idempotente |

| Celeron: spawn python \~1s/req | Alta | Baixo | aceitável em batch; chip mostra latência |

| Prompt gigante satura LAN | Baixa | Médio | QUOTA ≤256KB no HELLO/REQ |

| git ausente no Amaranth | Média | Médio | leitura pura de .git (sem binário) |

| query() bloqueia event loop | Alta | Alto | asyncio.to\_thread obrigatório |



\## 7. Fronteiras (NÃO faz)



Streaming · auth além do SHA · retry/auto-start · transferência de arquivos ·

multi-host/balanceamento · ORN instalado no Amaranth.


---

# 📜 BLITZPLAN — ORN_RELAY v2 (Replan pós-diagnóstico)
**Data:** 2026-12-15 | **Protocolo:** ProDeNov 1.2.1 | **Status:** REPLAN APROVADO-PENDENTE

---

## 0. ESTADO ATUAL (evidência, não memória)

### [ORN] Bluebaby — dono da inferência
| Item | Estado | Evidência |
|---|---|---|
| `orn.dll` | ✅ restaurado | patch_orn_relay_direct [1] |
| Bridge `scripts/orn_panel_bridge.py` | ✅ commitado (Alfa 614) + funcional | `r.txt` = texto real Qwen via `--direct` |
| Modelo ativo | ✅ `qwen2.5-coder-q2k` | `orn models use` |
| Telemetry stubs (forensic/profiler) | ✅ restaurados na numpyless (Alfa 614) | `forensic OK` |
| **orn-server (8371)** | 🔴 **INSTÁVEL** — morre na 1ª inferência (native AV / llama-cpp silent death) | `WinError 10054` + `SERVER_OFFLINE` |
| Caminho estável de inferência | ✅ **bridge `--direct`** (NativeLLMBridge in-process, subprocess isolado) | r.txt com texto |

### [SYSUTILS] doxcom/relay — transporte
| Item | Estado | Evidência |
|---|---|---|
| F0 discovery/firewall/SHA | ✅ verde | handshake SHA OK cruzado; loopback PING→PONG |
| MsgTypes ORN 10-14 (doxcom + doxney framing) | ✅ | test_orn_protocol 4/4 |
| Handler `ORN_INFER_REQ` | 🔴 **ainda TCP 8371** (patch relay-direct abortou antes: bridge ausente na época) | log `[SERVER_OFFLINE] orn-server (8371)` |
| `doxcom_sys/config.py` storage home-based | 🟡 **NÃO aplicado** (F0(a) pendente) | foundation check: `BASE_DIR = os.getcwd()` |
| Cliente `OrnClient` + `test_orn_communication.py` | ✅ commitados e puxados no Amaranth | handshake OK nas duas pontas |

### Conclusão de arquitetura (mantida e reforçada)
**O relay NUNCA consulta o orn-server.** Consulta `bridge --direct` via subprocess
(crash-isolado). orn-server vira debt D11 (blitz separado, core ORN).

---

## 1. REGRAS DE SESSÃO (anti-confusão de cwd — causa de 80% dos erros até aqui)
1. Todo bloco de comandos começa com `cd /d` explícito do repo dono.
2. Scripts de patch vivem e rodam **no repo que eles operam** (SYS→SYS, ORN→ORN).
3. Nenhum comando ORN roda no terminal SYSUTILS e vice-versa.
4. Antes de rodar patch: `git status --short` + `git branch --show-current` no repo alvo.

---

## 2. TRILHA [SYSUTILS] — S1→S4 (caminho crítico)

### S1 — F0(a) storage home-based (hardening, independente)
- Patch `doxcom_sys/config.py`: `BASE_DIR = DOXCOM_HOME ou ~/.doxoade/doxcom`
- `.gitignore`: `+ dox_storage/`; `git rm -r --cached dox_storage` (se tracked)
- Pin de codinomes: `sysutils doxnet name bluebaby` (Bluebaby) / `name amaranth` (Amaranth)
- **DoD:** `doxnet status` mostra `Pasta de Recebidos: C:\Users\<u>\.doxoade\doxcom\received`;
  identity idêntica rodando de 2 cwds diferentes.

### S2 — Handler relay-direct (O BLOQUEIO ATUAL)
- Re-rodar `patch_orn_relay_direct.py` **agora válido**: precheck [2] passa
  (bridge existe + orn.dll restaurado) → reescreve `handle_orn_infer_req`
  para spawn `bridge --direct` (CREATE_NO_WINDOW, to_thread-free, asyncio subprocess)
- **DoD:** `[2] bridge --direct em ~1-3s` com texto real; `[3] handler reescrito`; py_compile OK.

### S3 — Loopback Bluebaby→Bluebaby
- `start sysutils doxnet run --name bluebaby` + `python test_orn_communication.py bluebaby`
- **DoD:** 5/5 `✓ Resposta recebida`, log do nó com `[ORN] RESP ... chars em ~1-3s`,
  **orn-server desligado** (prova de independência).

### S4 — LAN Amaranth→Bluebaby
- Amaranth: `git pull` (cliente já está lá; handler é host-side, mas puxa S1/S2 p/ histórico)
- **DoD:** 5/5 no Amaranth; latência ≤ 5s; SHA_OK; zero janelas console.

### S5 — Commit SYS
- `doxoade save --alfa --apply` no Sysutils_proj após S3 verde.

---

## 3. TRILHA [ORN] — O1→O3 (paralela, não bloqueia S)

### O1 — Debt D11 formalizada
- `orn-server` instável (native AV + llama-cpp silent death) → blitz separado futuro.
- Relay e painel NÃO dependem dele. Documentar em `blitzplan_orn_relay.md` §5.

### O2 — Contrato de host (já existe, só validar)
- `~/.doxoade/orn_panel.json` com `python/bridge/workdir/direct=true` no Bluebaby.
- **DoD:** `type %USERPROFILE%\.doxoade\orn_panel.json` mostra os 4 campos.

### O3 — Qualidade de resposta (blitz separado, pós-relay)
- Repetição degenerada do Qwen 0.5B cru → repeat_penalty/ChatML tuning.
- Fora do escopo orn_relay; registrado como D13.

---

## 4. TRILHA [DOXLY/painel] — D1→D2 (só após S4 verde = F3)

### D1 — CLI cliente `sysutils doxnet orn-ask`  [SYSUTILS]
- Subcomando em `cmd_doxney.py`: `--target --req --resp --tokens`
  (pré-check SHA via beacon meta; exit codes mapeados; resp file = contrato do painel)
- **DoD:** `sysutils doxnet orn-ask bluebaby --req r.txt --resp o.txt --tokens 32` → texto real.

### D2 — Painel `14_orn_ai_panel.lua` modo relay  [DOXOADE]
- Contrato ganha `"mode": "relay"`, `"host_codename": "bluebaby"`
- OrnTransport relay: shim .cmd → `sysutils doxnet orn-ask` → poll resp
- Chip de estado (host + 🟢/🔴) + comando `doxoade:orn-rearm` (política informa-e-para)
- Harness Lua: stubs relay (28+ checks)
- **DoD:** Alt+I no Amaranth → resposta real do Bluebaby; peer morto → 1 ❌ nomeado + stopped.

---

## 5. DÍVIDAS REGISTRADAS
| ID | Descrição | Bloqueia relay? |
|---|---|---|
| D11 | orn-server morre na 1ª inferência (native AV / llama-cpp) | ❌ (relay usa bridge) |
| D12 | orn.dll renomeado .disabled em algum momento — restaurado | ✅ resolvido |
| D13 | Qualidade Qwen 0.5B cru (repetição degenerada) | ❌ |
| D7  | Fallback PTY auto-spawn (UX guard V3 pendente no 19b) | ❌ |

## 6. ORDEM DE EXECUÇÃO
S1 → S2 → S3 → S5 → S4 → D1 → D2   (O1/O2/O3 correm em paralelo)

## 7. PRÓXIMO PASSO IMEDIATO
Executar **S1** (patch config.py + pins de codinome). Um bloco de comandos,
um repo, um DoD verificável.