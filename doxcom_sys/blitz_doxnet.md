Com base nas diretrizes do **ProDeNov** (Protocolo de Desenvolvimento Novíssimo) e na integração com o orquestrador Zeus do `main.py` (do ecossistema *SysUtils/Doxoade*), apresento o **Blitzplan / Blueprint Oficial** para o subsistema `doxcom_sys`.

---

# 📋 BLITZPLAN: DOXCOM_SYS (v1.0)
> **Padrão:** ProDeNov | **Alvo:** Windows (IOCP / Python 3.12) | **Limite:** 100 MB | **Arquitetura:** STRAP + Mesh P2P

---

## 1. Requisição & Contexto (W5H2)

* **O que (What):** Sistema de comunicação e distribuição de arquivos (*peer-to-peer*) em rede local (LAN), com limite estrito de 100 MB por carga e protocolo de sinalização assíncrono.
* **Quem (Who):** Ferramentas da suíte *SysUtils* operadas localmente por administradores ou nós autônomos.
* **Onde (Where):** Ambiente Windows (10/11 x64), integrado ao Zeus Lazy Group do `main.py` sob o namespace `doxcom_sys/`.
* **Quando (When):** Comunicação sob demanda e presença contínua em segundo plano (*daemon/worker* leve).
* **Quanto (How Much):** Arquivos $\le 100\text{ MB}$ ($104.857.600$ bytes); memória máxima de buffer por transferência $\le 2\text{ MB}$; arquivos de código $\le 50\text{ KB}$.
* **Por que (Why):** Compartilhamento rápido sem dependência de nuvem, sem saturação de RAM, resiliente contra falhas de rede e com auditoria de integridade nativa.
* **Como (How):** Arquitetura **STRAP** (Streaming, Assíncrono com Pitstop), transporte `asyncio` e descoberta UDP.
* **Origem & Consequências:** Evita a necessidade de SMB/Samba instável ou pendrives; o vazamento de recursos ou transferências corrompidas é mitigado por quarentena e hashing contínuo.

---

## 2. Boundaries & Concerns (Separação de Responsabilidades)

```
               [ CLI: cmd_doxcom.py (Zeus Lazy Map) ]
                                |
                  [ Core: Node Lifecycle & Bus ]
                   /                          \
     [ Discovery: UDP Beacon ]     [ Transport: TCP Router & Framing ]
                                              |
                                   [ Transfer: STRAP Engine ]
                                   (Chunking | Chksum | Quotas)
                                              |
                                    [ Storage / Sandbox ]
```

1. **Source-Level:** Cada arquivo tem responsabilidade única; classes nunca misturam I/O de rede com gravação em disco crua.
2. **Domain-Level:**
   * `discovery`: Trata apenas de anúncios e estado da vizinhança (*Peers*).
   * `transport`: Cuida do empacotamento, envio e recebimento de frames de controle.
   * `transfer`: Lida com o fluxo contínuo dos 100 MB (leitura, envio, escrita, verificação).
   * `storage`: Validação de paths no Windows, bloqueio (*file locks*) e quarentena.
3. **Deploy & Runner:** Executado via `sysutils doxnet` acionado pelo orquestrador Zeus (`SysUtilsLazyGroup`).

---

## 3. Matriz Typhon: Tabela de Riscos e Diagnóstico Forense

| Código | Onde? | Problema / Risco | Consequência | Mitigação / Solução (Plano A / B) |
| :--- | :--- | :--- | :--- | :--- |
| **ERR_WIN_FW** | Discovery / Sockets | Windows Firewall bloqueia porta UDP/TCP sem aviso. | Nó fica invisível; timeout silencioso. | **A:** Notificação forense imediata com comando netsh sugerido. <br>**B:** Fallback para handshake manual via IP direto. |
| **ERR_QUOTA_EXCEEDED** | Transfer / Receiver | Envio de carga > 100 MB. | Esgotamento de disco / saturação de rede. | **A:** Rejeição no handshake inicial (cabeçalho). <br>**B:** Corte abrupto do stream caso exceda $104.857.600$ bytes em trânsito. |
| **ERR_WIN_LOCK** | Storage / Sender | Arquivo aberto com lock exclusivo no Windows. | `PermissionError: [WinError 32]`. | **A:** Abertura com flags de compartilhamento (`FILE_SHARE_READ`). <br>**B:** Snapshot rápido para pasta temporária antes da transmissão. |
| **ERR_CORRUPT_CHUNK** | Transfer / Receiver | Queda de pacote ou perda de integridade. | Arquivo montado inutilizável. | **A:** Comparação de SHA-256 final com `.doxpart`. Se falhar, purga. <br>**B:** Retransmissão seletiva de chunk (*Pitstop retry*). |
| **ERR_PATH_TRAVERSAL**| Storage / Receiver | Nome malicioso (ex: `..\..\Windows\cmd.exe`). | Sobrescrita de arquivos do sistema. | **A:** Sanitização estrita com `pathlib.Path(name).name`. <br>**B:** Gravação estrita e confinada ao diretório `/received_files`. |

---

## 4. Roteiro de Implementação em Fases (com Planos A e B)

### 📌 FASE 1: Fundação & Discovery (Descoberta Local)
* **Objetivo:** Fazer os nós se encontrarem na rede local sem configuração manual.
* **Plano A (Principal):** Emissor de *UDP Broadcast* periódico na sub-rede com heartbeat JSON contendo `(node_id, host, port, ttl)`.
* **Plano B (Contingência):** Se o roteador bloquear broadcast UDP, alternar para varredura dirigida ou tabela de nós conhecidos (`nodes.json`) com checagem TCP Ping direta.
* **Checklist:**
  - [ ] Implementar `doxcom_sys/discovery/beacon.py`
  - [ ] Implementar `doxcom_sys/discovery/peers.py`
  - [ ] Auto-teste com `__main__` simulando dois nós na mesma máquina.

---

### 📌 FASE 2: Protocolo de Transporte & Framing
* **Objetivo:** Estabelecer canal TCP robusto e imune a fragmentações.
* **Plano A (Principal):** Framing binário com prefixo fixo: `MAGIC(4B) + MSG_TYPE(2B) + LENGTH(4B) + PAYLOAD(NB)`.
* **Plano B (Contingência):** Se o parser binário apresentar complexidade de manutenção, adotar `asyncio.StreamReader.readuntil(b"\n")` com payloads base64/JSON delimitados por nova linha.
* **Checklist:**
  - [ ] Implementar `doxcom_sys/transport/framing.py`
  - [ ] Implementar `doxcom_sys/transport/connection.py`
  - [ ] Teste de estresse com envio contínuo de mensagens curtas.

---

### 📌 FASE 3: Motor STRAP de Transferência (Até 100 MB)
* **Objetivo:** Transferir arquivos respeitando a cota, sem carregar tudo em RAM.
* **Plano A (Principal):** *Async Chunk Streaming* com blocos de 256 KB. Emissão de metadados prévios com validação rígida de tamanho $\le 100\text{ MB}$. Escrita em `.doxpart`, cálculo incremental de SHA-256 e renomeação atômica.
* **Plano B (Contingência):** Se houver lentidão de I/O no Windows Proactor, elevar o chunk para 1 MB e delegar a leitura/escrita para `asyncio.to_thread` com buffer de disco nativo.
* **Checklist:**
  - [ ] Implementar `doxcom_sys/transfer/strap_engine.py`
  - [ ] Validação dura do limite de 100 MB antes e durante o recebimento.
  - [ ] Mecanismo de descarte automático de arquivos que falharem no SHA-256.

---

### 📌 FASE 4: Interface CLI & Integração ao Zeus
* **Objetivo:** Expor os comandos na CLI do `main.py` de forma lazy, sem penalizar o boot do *SysUtils*.
* **Plano A (Principal):** Registrar no `_lazy_map` do `SysUtilsLazyGroup`:
  `'doxnet': 'doxcom_sys.cli.cmd_doxcom:cli'`
* **Plano B (Contingência):** Agrupar dentro de `'share'`, caso queira centralizar transferências sob um comando já existente na lista do Zeus.
* **Checklist:**
  - [ ] Criar `doxcom_sys/cli/cmd_doxcom.py` com subcomandos: `node start`, `peers`, `send`, `status`.
  - [ ] Atualizar `cli/main.py` com a chave do lazy map.
  - [ ] Teste com `python main.py dox --help`.

---

## 5. Esboço dos Placeholders Iniciais (Padrão ProDeNov)

Abaixo estão os arquivos-base estruturados de acordo com o protocolo: comentários de caminho relativo, limites $\le 50\text{ KB}$, docstrings explicativos e auto-testes encapsulados.

### 5.1. `doxcom_sys/config.py`

### 5.2. `doxcom_sys/transfer/strap_engine.py`

### 5.3. `doxcom_sys/cli/cmd_doxcom.py`

## 6. Próximo Passo do Roteiro

Com o **Blitzplan** traçado e validado pelas diretrizes do **ProDeNov**, o próximo passo é implementar a **Fase 1 (Discovery & Heartbeat UDP)** e registrar a rota `'doxnet': 'doxcom_sys.cli.cmd_doxcom:cli'` no dicionário `_lazy_map` do `cli/main.py`.

