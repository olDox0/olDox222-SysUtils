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

