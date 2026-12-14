# 🧠 Doxoade Intelligence Report

**Target:** `Sysutils_proj`
**Generated:** 2026-12-13T05:58:47.310645+00:00
**Focus:** NONE

## 📊 Project Summary

- **Files Scanned:** 13
- **Files in Report:** 13
- **Avg Complexity:** 5.23
- **Debt Tags:** 0
- **Graph Edges:** 0 (Depth: 1)

## 🏛️ God Glossary

- **Zeus**: ⚡ Kernel / Orquestrador / Root. Controla permissões e roteamento (CLI, __main__).
- **Hera**: 🦚 Consistência / Contratos / Estado. Mantém a integridade de dados inter-sistemas.
- **Poseidon**: 🌊 Streams / I/O / Caos controlável. Lida com I/O de arquivos e redes.
- **Hades**: 💀 Persistência / Arquivamento. Armazena histórico e logs profundos (banco de dados, cache).
- **Atena**: 🦉 Estratégia / Arquitetura. Define design patterns e lógica de análise profunda.
- **Ares**: ⚔️ Força Bruta / Hack. Ofensiva, scripts rígidos e de execução agressiva (segurança, check).
- **Apolo**: ☀️ Ordem / Código Limpo. Responsável por UI/UX clara no terminal (display, telemetry).
- **Ártemis**: 🏹 Ferramentas Autônomas. Espírito original do Doxoade, independência e precisão.
- **Hefesto**: 🔨 Construção / Engenharia. Build systems, compilação C/Cython (Vulcan).
- **Hermes**: 🪽 Comunicação. APIs, bridges inter-sistemas (integração, middlewares).
- **Dionísio**: 🍷 Caos Criativo. Prototipagem, laboratórios de experimentação, documentação.
- **Rá**: ☀️ Loop Principal. Fonte de energia, clock do sistema.
- **Osíris**: 🌱 Persistência e Renascimento. Snapshots e recovery.
- **Ísis**: ✨ Integração. Magia de juntar partes quebradas (Middlewares).
- **Hórus**: 🦅 Observabilidade. O olho que tudo vê (Telemetria, Chronos).
- **Ma'at**: ⚖️ Ordem e Invariantes. O que nunca pode quebrar (Asserções, auditoria).
- **Anúbis**: 🐺 Validação e Auditoria. O juiz que decide o que passa ou morre (check, security).
- **Thoth**: 📖 Linguagem e Lógica. AST Parsers, Inteligência Simbólica.
- **Set**: 🏜️ Entropia. Falhas esperadas, inputs maliciosos. O sistema maduro espera por Set.
- **Vulcan**: 🔥 Metalurgia Nativa. Compilação C/Cython de alta performance.

## 🗺️ Codebase Map

### ⚡ [Dionísio] `doxcom_sys/blitz_doxnet.md`
- **Complexity:** 15 | **Status:** stable_md
- **Functions:** 📋 BLITZPLAN: DOXNEY_SYS (v1.0), 1. Requisição & Contexto (W5H2), 2. Boundaries & Concerns (Separação de Responsabilidades), 3. Matriz Typhon: Tabela de Riscos e Diagnóstico Forense, 4. Roteiro de Implementação em Fases (com Planos A e B), 📌 FASE 1: Fundação & Discovery (Descoberta Local), 📌 FASE 2: Protocolo de Transporte & Framing, 📌 FASE 3: Motor STRAP de Transferência (Até 100 MB), 📌 FASE 4: Interface CLI & Integração ao Zeus, 5. Esboço dos Placeholders Iniciais (Padrão ProDeNov), 5.1. `doxney_sys/config.py`, 5.2. `doxney_sys/transfer/strap_engine.py`, 5.3. `doxney_sys/cli/cmd_doxney.py`, 6. Próximo Passo do Roteiro

````markdown
Com base nas diretrizes do **ProDeNov** (Protocolo de Desenvolvimento Novíssimo) e na integração com o orquestrador Zeus do `main.py` (do ecossistema *SysUtils/Doxoade*), apresento o **Blitzplan / Blueprint Oficial** para o subsistema `doxney_sys`.
---
# 📋 BLITZPLAN: DOXNEY_SYS (v1.0)
> **Padrão:** ProDeNov | **Alvo:** Windows (IOCP / Python 3.12) | **Limite:** 100 MB | **Arquitetura:** STRAP + Mesh P2P
---
## 1. Requisição & Contexto (W5H2)
* **O que (What):** Sistema de comunicação e distribuição de arquivos (*peer-to-peer*) em rede local (LAN), com limite estrito de 100 MB por carga e protocolo de sinalização assíncrono.
* **Quem (Who):** Ferramentas da suíte *SysUtils* operadas localmente por administradores ou nós autônomos.
* **Onde (Where):** Ambiente Windows (10/11 x64), integrado ao Zeus Lazy Group do `main.py` sob o namespace `doxney_sys/`.
* **Quando (When):** Comunicação sob demanda e presença contínua em segundo plano (*daemon/worker* leve).
* **Quanto (How Much):** Arquivos $\le 100\text{ MB}$ ($104.857.600$ bytes); memória máxima de buffer por transferência $\le 2\text{ MB}$; arquivos de código $\le 50\text{ KB}$.
* **Por que (Why):** Compartilhamento rápido sem dependência de nuvem, sem saturação de RAM, resiliente contra falhas de rede e com auditoria de integridade nativa.
* **Como (How):** Arquitetura **STRAP** (Streaming, Assíncrono com Pitstop), transporte `asyncio` e descoberta UDP.
* **Origem & Consequências:** Evita a necessidade de SMB/Samba instável ou pendrives; o vazamento de recursos ou transferências corrompidas é mitigado por quarentena e hashing contínuo.
---
## 2. Boundaries & Concerns (Separação de Responsabilidades)
```
               [ CLI: cmd_doxney.py (Zeus Lazy Map) ]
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
3. **Deploy & Runner:** Executado via `sysutils doxney` acionado pelo orquestrador Zeus (`SysUtilsLazyGroup`).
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
  - [ ] Implementar `doxney_sys/discovery/beacon.py`
  - [ ] Implementar `doxney_sys/discovery/peers.py`
  - [ ] Auto-teste com `__main__` simulando dois nós na mesma máquina.
---
### 📌 FASE 2: Protocolo de Transporte & Framing
* **Objetivo:** Estabelecer canal TCP robusto e imune a fragmentações.
* **Plano A (Principal):** Framing binário com prefixo fixo: `MAGIC(4B) + MSG_TYPE(2B) + LENGTH(4B) + PAYLOAD(NB)`.
* **Plano B (Contingência):** Se o parser binário apresentar complexidade de manutenção, adotar `asyncio.StreamReader.readuntil(b"\n")` com payloads base64/JSON delimitados por nova linha.
* **Checklist:**
  - [ ] Implementar `doxney_sys/transport/framing.py`
  - [ ] Implementar `doxney_sys/transport/connection.py`
  - [ ] Teste de estresse com envio contínuo de mensagens curtas.
---
### 📌 FASE 3: Motor STRAP de Transferência (Até 100 MB)
* **Objetivo:** Transferir arquivos respeitando a cota, sem carregar tudo em RAM.
* **Plano A (Principal):** *Async Chunk Streaming* com blocos de 256 KB. Emissão de metadados prévios com validação rígida de tamanho $\le 100\text{ MB}$. Escrita em `.doxpart`, cálculo incremental de SHA-256 e renomeação atômica.
* **Plano B (Contingência):** Se houver lentidão de I/O no Windows Proactor, elevar o chunk para 1 MB e delegar a leitura/escrita para `asyncio.to_thread` com buffer de disco nativo.
* **Checklist:**
  - [ ] Implementar `doxney_sys/transfer/strap_engine.py`
  - [ ] Validação dura do limite de 100 MB antes e durante o recebimento.
  - [ ] Mecanismo de descarte automático de arquivos que falharem no SHA-256.
---
### 📌 FASE 4: Interface CLI & Integração ao Zeus
* **Objetivo:** Expor os comandos na CLI do `main.py` de forma lazy, sem penalizar o boot do *SysUtils*.
* **Plano A (Principal):** Registrar no `_lazy_map` do `SysUtilsLazyGroup`:
  `'dox': 'doxney_sys.cli.cmd_doxney:cli'`
* **Plano B (Contingência):** Agrupar dentro de `'share'`, caso queira centralizar transferências sob um comando já existente na lista do Zeus.
* **Checklist:**
  - [ ] Criar `doxney_sys/cli/cmd_doxney.py` com subcomandos: `node start`, `peers`, `send`, `status`.
  - [ ] Atualizar `cli/main.py` com a chave do lazy map.
  - [ ] Teste com `python main.py dox --help`.
---
## 5. Esboço dos Placeholders Iniciais (Padrão ProDeNov)
Abaixo estão os arquivos-base estruturados de acordo com o protocolo: comentários de caminho relativo, limites $\le 50\text{ KB}$, docstrings explicativos e auto-testes encapsulados.
### 5.1. `doxney_sys/config.py`
### 5.2. `doxney_sys/transfer/strap_engine.py`
### 5.3. `doxney_sys/cli/cmd_doxney.py`
## 6. Próximo Passo do Roteiro
Com o **Blitzplan** traçado e validado pelas diretrizes do **ProDeNov**, o próximo passo é implementar a **Fase 1 (Discovery & Heartbeat UDP)** e registrar a rota `'dox': 'doxney_sys.cli.cmd_doxney:cli'` no dicionário `_lazy_map` do `cli/main.py`.
````

### ⚡ [Anúbis] `doxcom_sys/cli/cmd_doxney.py`
- **Complexity:** 0 | **Status:** corrupt

```python
import asyncio
import ipaddress
import os
import sys
import click
from pathlib import Path
from doxcom_sys.config import MAX_FILE_SIZE_BYTES, RECEIVED_DIR
from doxcom_sys.core.identity import NodeIdentity
from doxcom_sys.utils.net_tools import get_local_ip
def _get_os_display() -> str:
    if sys.platform == "win32":
        return "Windows (IOCP / Proactor)"
    if "com.termux" in os.environ.get("PREFIX", ""):
        return "Android Termux (Linux Epoll)"
    return f"Linux / POSIX ({sys.platform})"
def _is_ip(target: str) -> bool:
    try:
        ipaddress.ip_address(target)
        return True
    except ValueError:
        return False
async def _resolve_target(target: str, timeout: float = 3.5) -> tuple[str, int]:
from doxcom_sys.config import DEFAULT_DATA_PORT
    if _is_ip(target):
        return target, DEFAULT_DATA_PORT
    ident = NodeIdentity.load_or_create()
    if target.strip().lower() in [ident.codename, ident.node_id.lower()]:
        return "127.0.0.1", DEFAULT_DATA_PORT
    click.echo(f"🔍 Procurando nó '{target}' na sub-rede via Broadcast UDP...")
from doxcom_sys.discovery.beacon import DiscoveryBeacon
    beacon = DiscoveryBeacon()
    await beacon.start()
    try:
        start_time = asyncio.get_event_loop().time()
        while (asyncio.get_event_loop().time() - start_time) < timeout:
            await asyncio.sleep(0.3)
            peer = beacon.peers.find_peer(target)
            if peer:
                click.secho(f"✔ Nó localizado: [{peer.codename.upper()}] no IP {peer.ip}", fg="green")
                return peer.ip, peer.tcp_port
    finally:
        await beacon.stop()
    raise ConnectionError(f"Nenhum nó ativo com codinome ou ID '{target}' respondeu após {timeout}s.")
@click.group("doxnet", help="⚡ Doxney: Comunicação e Compartilhamento de Arquivos Local.")
def cli():
    pass
@cli.command("name", help="Exibe ou define o codinome permanente deste nó.")
@click.argument("new_name", required=False)
def cmd_name(new_name):
    if new_name:
        ident = NodeIdentity.load_or_create(custom_name=new_name)
        click.secho(f"✔ Codinome deste nó definido como: '{ident.codename}'", fg="green", bold=True)
    else:
        ident = NodeIdentity.load_or_create()
        click.secho(f"\n  ■ Codinome Atual : {ident.codename}", fg="cyan", bold=True)
        click.echo(f"  ■ Node ID Fixo   : {ident.node_id}")
        click.echo("  💡 Para alterar: sysutils doxnet name <novo_codinome>\n")
@cli.command("status", help="Exibe status da rede e diagnóstico local.")
def cmd_status():
from doxcom_sys.utils.firewall import FirewallManager
from doxcom_sys.utils.elevation import is_admin, IS_WINDOWS
    ident = NodeIdentity.load_or_create()
    fw_ok = FirewallManager.check_rules()
    my_ip = get_local_ip()
    click.secho("\n── [ DOXNEY SYSUTILS NODE ] ──", fg="cyan", bold=True)
    click.echo(f"  ■ Codinome Local         : {ident.codename.upper()}")
    click.echo(f"  ■ Node ID                : {ident.node_id}")
    click.echo(f"  ■ Meu IP Local           : {my_ip}")
    click.echo(f"  ■ Plataforma             : {_get_os_display()}")
    click.echo(f"  ■ Limite de Arquivo      : {MAX_FILE_SIZE_BYTES / (1024*1024):.0f} MB")
    click.echo(f"  ■ Privilégios Elevados   : {'SIM' if is_admin() else 'NÃO'}")
    if IS_WINDOWS:
        click.echo(f"  ■ Regras de Firewall     : {'CONFIGURADAS' if fw_ok else 'PENDENTES'}")
    click.echo(f"  ■ Pasta de Recebidos     : {RECEIVED_DIR.resolve()}")
    click.secho("  ■ Status                 : Operacional\n", fg="green")
@cli.command("firewall", help="Configura portas no Firewall do Windows (Elevado).")
def cmd_firewall():
from doxcom_sys.utils.elevation import is_admin, elevate, IS_WINDOWS
from doxcom_sys.utils.firewall import FirewallManager
    if not IS_WINDOWS:
        click.secho("Termux/Linux: Portas locais não necessitam de configuração no Firewall.", fg="green")
        return
    if not is_admin():
        click.secho("[!] Solicitando permissão de Administrador (UAC)...", fg="yellow")
        try:
            elevate(["doxnet", "firewall"])
            click.echo("Processo de elevação concluído.")
            return
        except Exception as e:
            click.secho(f"✖ Erro na elevação: {e}", fg="red")
            return
    ok, msg = FirewallManager.apply_rules()
    if ok:
        click.secho(f"✔ {msg}", fg="green", bold=True)
    else:
        click.secho(f"✖ {msg}", fg="red")
@cli.command("run", help="Inicia o nó Doxney em primeiro plano (Beacon + TCP Server).")
@click.option("--name", "-n", "custom_name", help="Substitui o codinome temporariamente nesta execução.")
def cmd_run(custom_name):
from doxcom_sys.discovery.beacon import DiscoveryBeacon
from doxcom_sys.transport.server import NodeServer
from doxcom_sys.utils.firewall import FirewallManager
from doxcom_sys.utils.elevation import IS_WINDOWS
    if IS_WINDOWS and not FirewallManager.check_rules():
        click.secho("⚠ [AVISO] Portas do Doxney não estão registradas no Firewall do Windows!", fg="yellow", bold=True)
        if click.confirm("Deseja aplicar as regras de Firewall agora?", default=True):
from doxcom_sys.utils.elevation import elevate, is_admin
            if not is_admin():
                elevate(["doxnet", "firewall"])
                click.echo("Aguarde a conclusão da janela UAC e reinicie o run.")
                return
            FirewallManager.apply_rules()
    ident = NodeIdentity.load_or_create(custom_name=custom_name)
    user = os.environ.get("USER") or os.environ.get("USERNAME") or "User"
    display_name = f"{ident.codename} ({user})"
    my_ip = get_local_ip()
    async def _main():
        beacon = DiscoveryBeacon(identity=ident, node_name=display_name)
        server = NodeServer()
        await server.start()
        await beacon.start()
        click.secho(f"\n🚀 Nó Doxney ativo: [{ident.codename.upper()}] ({ident.node_id})", fg="green", bold=True)
        click.secho(f"  ■ Meu IP de Conexão : {my_ip}", fg="cyan", bold=True)
        click.echo("  ■ UDP Discovery     : Porta 47880")
        click.echo("  ■ TCP Server        : Porta 47881")
        click.secho("Pressione Ctrl+C para encerrar...\n", fg="white")
        try:
            while True:
                await asyncio.sleep(1)
        except asyncio.CancelledError:
            pass
        finally:
            await beacon.stop()
            await server.stop()
            click.echo("\n[OK] Nó encerrado com sucesso.")
    try:
        asyncio.run(_main())
    except KeyboardInterrupt:
        pass
@cli.command("peers", help="Escuta a rede local e lista os nós ativos com seus codinomes.")
@click.option("--timeout", "-t", default=5, help="Tempo de escuta em segundos (Padrão: 5s).")
def cmd_peers(timeout):
from doxcom_sys.discovery.beacon import DiscoveryBeacon
    async def _run():
        click.secho(f"\n🔍 Escutando anúncios na rede local por {timeout}s...", fg="yellow")
        beacon = DiscoveryBeacon()
        await beacon.start()
        try:
            await asyncio.sleep(timeout)
            active = beacon.peers.get_active()
            if not active:
                click.secho("✖ Nenhum nó localizado na sub-rede.", fg="red")
            else:
                click.secho(f"✔ {len(active)} nó(s) encontrado(s):", fg="green", bold=True)
                for peer in active:
                    click.echo(f"  ■ [{peer.codename.upper()}] ({peer.node_id}) -> {peer.ip}:{peer.tcp_port} ({peer.name})")
            print()
        finally:
            await beacon.stop()
    asyncio.run(_run())
@cli.command("msg", help="Envia mensagem de texto para outro nó por Codinome ou IP.")
@click.argument("target")
@click.argument("text")
def cmd_msg(target, text):
from doxcom_sys.transport.client import NodeClient
    async def _send():
        try:
            ip, port = await _resolve_target(target)
            ident = NodeIdentity.load_or_create()
            sender = ident.codename
            client = NodeClient(target_ip=ip, port=port)
            await client.send_message(text, sender)
            click.secho(f"✔ Mensagem entregue a [{target}] ({ip})!", fg="green")
        except Exception as e:
            click.secho(f"✖ Falha na comunicação: {e}", fg="red")
    asyncio.run(_send())
@cli.command("send", help="Transmite arquivo (até 100MB) para outro nó por Codinome ou IP.")
@click.argument("target")
@click.argument("file_path", type=click.Path(exists=True, dir_okay=False))
def cmd_send(target, file_path):
from doxcom_sys.transport.client import NodeClient
    path = Path(file_path)
    def _progress(sent, total):
        pct = (sent / total) * 100
        click.echo(f"\r  Progresso: {pct:.1f}% ({sent/(1024*1024):.2f}/{total/(1024*1024):.2f} MB)", nl=False)
    async def _send():
        try:
            ip, port = await _resolve_target(target)
            client = NodeClient(target_ip=ip, port=port)
            click.secho(f"\n📤 Enviando '{path.name}' para [{target}] ({ip})...", fg="yellow")
            success = await client.send_file(path, progress_callback=_progress)
            print()
            if success:
                click.secho(f"✔ Arquivo '{path.name}' entregue e verificado com sucesso!", fg="green", bold=True)
            else:
                click.secho("✖ Falha na validação final do arquivo no destino.", fg="red")
        except Exception as e:
            print()
            click.secho(f"✖ Falha na transmissão: {e}", fg="red")
    asyncio.run(_send())
if __name__ == "__main__":
    cli()
```

### ⚡ [Dionísio] `doxcom_sys/config.py`
- **Complexity:** 1 | **Status:** stable
- **Functions:** ensure_storage

```python
import os
from pathlib import Path
MAX_FILE_SIZE_BYTES = 100 * 1024 * 1024  
CHUNK_SIZE_BYTES = 256 * 1024           
DEFAULT_DISCOVERY_PORT = 47880  
DEFAULT_DATA_PORT = 47881       
BASE_DIR = Path(os.getcwd())
STORAGE_DIR = BASE_DIR / "dox_storage"
RECEIVED_DIR = STORAGE_DIR / "received"
TEMP_DIR = STORAGE_DIR / "in_flight"
MAGIC_BYTES = b"DOXN"
def ensure_storage():
    RECEIVED_DIR.mkdir(parents=True, exist_ok=True)
    TEMP_DIR.mkdir(parents=True, exist_ok=True)
if __name__ == "__main__":
    ensure_storage()
    assert MAX_FILE_SIZE_BYTES == 104857600
    print(f"[OK] Configurações validadas. Storage preparado em: {STORAGE_DIR}")
```

### ⚡ [Hades] `doxcom_sys/core/identity.py`
- **Complexity:** 3 | **Status:** stable
- **Functions:** __init__, load_or_create, persist

```python
import json
import random
import uuid
from pathlib import Path
from doxcom_sys.config import STORAGE_DIR, ensure_storage
IDENTITY_FILE = STORAGE_DIR / "identity.json"
DEFAULT_CODENAMES = [
    "apricot", "blueberry", "catoupole", "cranberry",
    "damson", "elderberry", "fig", "grape", "hazelnut"
]
class NodeIdentity:
    def __init__(self, node_id: str, codename: str):
        self.node_id = node_id
        self.codename = codename.strip().lower()
    @classmethod
    def load_or_create(cls, custom_name: str | None = None) -> "NodeIdentity":
        ensure_storage()
        if IDENTITY_FILE.exists():
            try:
                data = json.loads(IDENTITY_FILE.read_text(encoding="utf-8"))
                node_id = data.get("node_id", str(uuid.uuid4())[:8])
                codename = custom_name or data.get("codename", random.choice(DEFAULT_CODENAMES))
                ident = cls(node_id, codename)
                if custom_name and custom_name != data.get("codename"):
                    ident.persist()
                return ident
            except Exception:
                pass
        node_id = str(uuid.uuid4())[:8]
        codename = custom_name or random.choice(DEFAULT_CODENAMES)
        ident = cls(node_id, codename)
        ident.persist()
        return ident
    def persist(self):
        ensure_storage()
        payload = {
            "node_id": self.node_id,
            "codename": self.codename
        }
        IDENTITY_FILE.write_text(json.dumps(payload, indent=2), encoding="utf-8")
if __name__ == "__main__":
    print("[TESTE] Validando NodeIdentity...")
    ident = NodeIdentity.load_or_create(custom_name="test_node")
    assert ident.codename == "test_node"
    print(f"[OK] Identidade carregada: {ident.codename} ({ident.node_id})")
```

### ⚡ [Poseidon] `doxcom_sys/discovery/beacon.py`
- **Complexity:** 6 | **Status:** stable
- **Functions:** __init__, connection_made, datagram_received, __init__, _handle_packet, _create_bound_socket, _broadcast_loop, start, stop, _test

```python
import asyncio
import json
import socket
from typing import Callable, Optional
from doxcom_sys.config import DEFAULT_DISCOVERY_PORT, DEFAULT_DATA_PORT
from doxcom_sys.discovery.peers import PeerTable
from doxcom_sys.core.identity import NodeIdentity
class BeaconProtocol(asyncio.DatagramProtocol):
    def __init__(self, on_message: Callable[[dict, tuple], None]):
        self.on_message = on_message
        self.transport = None
    def connection_made(self, transport):
        self.transport = transport
    def datagram_received(self, data: bytes, addr: tuple):
        try:
            payload = json.loads(data.decode("utf-8"))
            if payload.get("magic") == "DOXN":
                self.on_message(payload, addr)
        except Exception:
            pass
class DiscoveryBeacon:
    def __init__(
        self,
        identity: Optional[NodeIdentity] = None,
        node_name: Optional[str] = None,
        tcp_port: int = DEFAULT_DATA_PORT,
        udp_port: int = DEFAULT_DISCOVERY_PORT,
        peer_table: Optional[PeerTable] = None
    ):
        self.identity = identity or NodeIdentity.load_or_create()
        self.node_id = self.identity.node_id
        self.codename = self.identity.codename
        self.node_name = node_name or self.codename
        self.tcp_port = tcp_port
        self.udp_port = udp_port
        self.peers = peer_table or PeerTable()
        self._running = False
        self._broadcast_task: Optional[asyncio.Task] = None
        self._transport = None
    def _handle_packet(self, payload: dict, addr: tuple):
        sender_id = payload.get("node_id")
        if sender_id == self.node_id:
            return
        self.peers.register_peer(
            node_id=sender_id,
            codename=payload.get("codename", "unknown"),
            name=payload.get("name", "Unknown"),
            ip=addr[0],
            tcp_port=payload.get("tcp_port", self.tcp_port),
            meta=payload.get("meta", {})
        )
    def _create_bound_socket(self) -> socket.socket:
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)
        sock.setblocking(False)
        try:
            sock.bind(("0.0.0.0", self.udp_port))
        except Exception:
            pass
        return sock
    async def _broadcast_loop(self):
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)
        sock.setblocking(False)
        loop = asyncio.get_running_loop()
        while self._running:
            packet = json.dumps({
                "magic": "DOXN",
                "version": 1,
                "node_id": self.node_id,
                "codename": self.codename,
                "name": self.node_name,
                "tcp_port": self.tcp_port
            }).encode("utf-8")
            try:
                await loop.sock_sendto(sock, packet, ("255.255.255.255", self.udp_port))
            except Exception:
                pass
            await asyncio.sleep(2.5)
    async def start(self):
        self._running = True
        loop = asyncio.get_running_loop()
        sock = self._create_bound_socket()
        self._transport, _ = await loop.create_datagram_endpoint(
            lambda: BeaconProtocol(self._handle_packet),
            sock=sock
        )
        self._broadcast_task = asyncio.create_task(self._broadcast_loop())
    async def stop(self):
        self._running = False
        if self._broadcast_task:
            self._broadcast_task.cancel()
        if self._transport:
            self._transport.close()
if __name__ == "__main__":
    async def _test():
        b = DiscoveryBeacon()
        print(f"[TESTE] Beacon pronto: {b.codename}")
    asyncio.run(_test())
```

### ⚡ [Dionísio] `doxcom_sys/discovery/peers.py`
- **Complexity:** 6 | **Status:** stable
- **Functions:** is_alive, __init__, register_peer, purge_expired, get_active, find_peer

```python
import time
from dataclasses import dataclass, field
from typing import Dict, List, Optional
@dataclass
class Peer:
    node_id: str
    codename: str
    name: str
    ip: str
    tcp_port: int
    last_seen: float = field(default_factory=time.time)
    meta: dict = field(default_factory=dict)
    @property
    def is_alive(self) -> bool:
        return (time.time() - self.last_seen) < 15.0
class PeerTable:
    def __init__(self, ttl_seconds: float = 15.0):
        self._peers: Dict[str, Peer] = {}
        self.ttl = ttl_seconds
    def register_peer(
        self,
        node_id: str,
        codename: str,
        name: str,
        ip: str,
        tcp_port: int,
        meta: Optional[dict] = None
    ) -> Peer:
        now = time.time()
        if node_id in self._peers:
            peer = self._peers[node_id]
            peer.last_seen = now
            peer.codename = codename.lower()
            peer.ip = ip
            peer.tcp_port = tcp_port
            if meta:
                peer.meta.update(meta)
        else:
            peer = Peer(
                node_id=node_id,
                codename=codename.lower(),
                name=name,
                ip=ip,
                tcp_port=tcp_port,
                last_seen=now,
                meta=meta or {}
            )
            self._peers[node_id] = peer
        return peer
    def purge_expired(self) -> List[str]:
        now = time.time()
        expired = [nid for nid, p in self._peers.items() if (now - p.last_seen) >= self.ttl]
        for nid in expired:
            del self._peers[nid]
        return expired
    def get_active(self) -> List[Peer]:
        self.purge_expired()
        return list(self._peers.values())
    def find_peer(self, target: str) -> Optional[Peer]:
        query = target.strip().lower()
        self.purge_expired()
        for p in self._peers.values():
            if p.codename == query or p.node_id.lower().startswith(query) or p.ip == query:
                return p
        return None
if __name__ == "__main__":
    print("[TESTE] Validando PeerTable com Codinomes...")
    table = PeerTable()
    table.register_peer("a1b2c3d4", "apricot", "WinNode-olDox", "192.168.18.52", 47881)
    assert table.find_peer("apricot") is not None
    assert table.find_peer("a1b2") is not None
    assert table.find_peer("192.168.18.52") is not None
    print("[OK] Resolução por codinome, ID e IP validada com sucesso!")
```

### ⚡ [Poseidon] `doxcom_sys/transfer/strap_engine.py`
- **Complexity:** 6 | **Status:** stable
- **Functions:** inspect_file, stream_reader

```python
import asyncio
import hashlib
from pathlib import Path
from typing import AsyncGenerator
from doxcom_sys.config import MAX_FILE_SIZE_BYTES, CHUNK_SIZE_BYTES
class QuotaExceededError(ValueError):
    pass
class IntegrityError(RuntimeError):
    pass
class StrapEngine:
    @staticmethod
    def inspect_file(filepath: Path) -> dict:
        if not filepath.exists():
            raise FileNotFoundError(f"Arquivo não localizado: {filepath}")
        size = filepath.stat().st_size
        if size > MAX_FILE_SIZE_BYTES:
            raise QuotaExceededError(
                f"Tamanho {size} bytes excede o limite estrito de 100 MB ({MAX_FILE_SIZE_BYTES} bytes)"
            )
        hasher = hashlib.sha256()
        with open(filepath, "rb") as f:
            while chunk := f.read(CHUNK_SIZE_BYTES):
                hasher.update(chunk)
        return {
            "name": filepath.name,
            "size": size,
            "sha256": hasher.hexdigest()
        }
    @staticmethod
    async def stream_reader(filepath: Path) -> AsyncGenerator[bytes, None]:
        with open(filepath, "rb") as f:
            while True:
                chunk = await asyncio.to_thread(f.read, CHUNK_SIZE_BYTES)
                if not chunk:
                    break
                yield chunk
if __name__ == "__main__":
    print("[TESTE] Verificando StrapEngine...")
    import tempfile
    with tempfile.NamedTemporaryFile(delete=False) as tmp:
        tmp.write(b"0" * (1024 * 1024)) 
        tmp_path = Path(tmp.name)
    try:
        meta = StrapEngine.inspect_file(tmp_path)
        assert meta["size"] == 1024 * 1024
        print(f"[OK] Metadados extraídos com sucesso: {meta['sha256'][:16]}...")
    finally:
        tmp_path.unlink()
```

### ⚡ [Zeus] `doxcom_sys/transport/client.py`
- **Complexity:** 4 | **Status:** stable
- **Functions:** __init__, send_message, send_file

```python
import asyncio
import uuid
from pathlib import Path
from doxcom_sys.config import DEFAULT_DATA_PORT, CHUNK_SIZE_BYTES
from doxcom_sys.transfer.strap_engine import StrapEngine
from doxcom_sys.transport.framing import FramingProtocol, MsgType
class NodeClient:
    def __init__(self, target_ip: str, port: int = DEFAULT_DATA_PORT):
        self.target_ip = target_ip
        self.port = port
    async def send_message(self, text: str, sender_name: str) -> bool:
        reader, writer = await asyncio.open_connection(self.target_ip, self.port)
        try:
            packet = FramingProtocol.encode_frame(
                MsgType.TEXT_MSG,
                {"from": sender_name, "text": text}
            )
            writer.write(packet)
            await writer.drain()
            return True
        finally:
            writer.close()
            await writer.wait_closed()
    async def send_file(self, file_path: Path, progress_callback=None) -> bool:
        meta = StrapEngine.inspect_file(file_path)
        file_id = str(uuid.uuid4())[:8]
        reader, writer = await asyncio.open_connection(self.target_ip, self.port)
        try:
            offer = FramingProtocol.encode_frame(MsgType.FILE_OFFER, {
                "file_id": file_id,
                "name": meta["name"],
                "size": meta["size"],
                "sha256": meta["sha256"]
            })
            writer.write(offer)
            await writer.drain()
            m_type, resp_meta, _ = await FramingProtocol.decode_frame(reader)
            if m_type == MsgType.ERROR or not resp_meta.get("ready"):
                raise RuntimeError(resp_meta.get("error", "Rejeitado pelo receptor"))
            sent_bytes = 0
            with open(file_path, "rb") as f:
                while chunk := f.read(CHUNK_SIZE_BYTES):
                    frame = FramingProtocol.encode_frame(
                        MsgType.FILE_CHUNK,
                        {"file_id": file_id, "offset": sent_bytes},
                        chunk
                    )
                    writer.write(frame)
                    await writer.drain()
                    sent_bytes += len(chunk)
                    if progress_callback:
                        progress_callback(sent_bytes, meta["size"])
            end_frame = FramingProtocol.encode_frame(MsgType.FILE_END, {"file_id": file_id})
            writer.write(end_frame)
            await writer.drain()
            final_type, final_meta, _ = await FramingProtocol.decode_frame(reader)
            return final_type == MsgType.FILE_ACK and final_meta.get("success", False)
        finally:
            writer.close()
            await writer.wait_closed()
if __name__ == "__main__":
    print("[TESTE] NodeClient compilado com sucesso.")
```

### ⚡ [Poseidon] `doxcom_sys/transport/framing.py`
- **Complexity:** 3 | **Status:** stable
- **Functions:** encode_frame, decode_frame, _test

```python
import asyncio
import json
import struct
from enum import IntEnum
from doxcom_sys.config import MAGIC_BYTES
class MsgType(IntEnum):
    PING = 1
    PONG = 2
    TEXT_MSG = 3
    FILE_OFFER = 4
    FILE_ACK = 5
    FILE_CHUNK = 6
    FILE_END = 7
    ERROR = 99
HEADER_STRUCT = "!4sHII"
HEADER_SIZE = struct.calcsize(HEADER_STRUCT)
class FramingProtocol:
    @staticmethod
    def encode_frame(msg_type: MsgType, meta: dict, binary_payload: bytes = b"") -> bytes:
        meta_bytes = json.dumps(meta).encode("utf-8")
        header = struct.pack(
            HEADER_STRUCT,
            MAGIC_BYTES,
            int(msg_type),
            len(meta_bytes),
            len(binary_payload)
        )
        return header + meta_bytes + binary_payload
    @staticmethod
    async def decode_frame(reader: asyncio.StreamReader) -> tuple[MsgType, dict, bytes]:
        header_data = await reader.readexactly(HEADER_SIZE)
        magic, type_int, meta_len, bin_len = struct.unpack(HEADER_STRUCT, header_data)
        if magic != MAGIC_BYTES:
            raise ValueError(f"[ERR_MAGIC_MISMATCH] Header inválido recebido: {magic}")
        meta_bytes = await reader.readexactly(meta_len)
        meta = json.loads(meta_bytes.decode("utf-8"))
        binary_payload = b""
        if bin_len > 0:
            binary_payload = await reader.readexactly(bin_len)
        return MsgType(type_int), meta, binary_payload
    pack = encode_frame
    read_frame = decode_frame
if __name__ == "__main__":
    async def _test():
        print("[TESTE] Validando Framing Binário...")
        data = b"\xde\xad\xbe\xef" * 512
        packet = FramingProtocol.encode_frame(MsgType.FILE_CHUNK, {"offset": 0}, data)
        assert packet.startswith(MAGIC_BYTES)
        reader = asyncio.StreamReader()
        reader.feed_data(packet)
        reader.feed_eof()
        m_type, meta, bin_out = await FramingProtocol.decode_frame(reader)
        assert m_type == MsgType.FILE_CHUNK
        assert bin_out == data
        print("[OK] Framing binário e aliases validados!")
    asyncio.run(_test())
```

### ⚡ [Poseidon] `doxcom_sys/transport/server.py`
- **Complexity:** 13 | **Status:** stable
- **Functions:** __init__, handle_client, start, stop
- **⚠️ Technical Debt:** 0 tags, 1 ProDeNov violations

```python
import asyncio
import hashlib
from pathlib import Path
from doxcom_sys.config import DEFAULT_DATA_PORT, MAX_FILE_SIZE_BYTES, RECEIVED_DIR, TEMP_DIR, ensure_storage
from doxcom_sys.transport.framing import FramingProtocol, MsgType
class NodeServer:
    def __init__(self, host: str = "0.0.0.0", port: int = DEFAULT_DATA_PORT):
        self.host = host
        self.port = port
        self.server = None
        self._transfers = {}  
        ensure_storage()
    async def handle_client(self, reader: asyncio.StreamReader, writer: asyncio.StreamWriter):
        addr = writer.get_extra_info("peername")
        try:
            while not reader.at_eof():
                msg_type, meta, payload = await FramingProtocol.decode_frame(reader)
                if msg_type == MsgType.PING:
                    writer.write(FramingProtocol.encode_frame(MsgType.PONG, {"ack": True}))
                    await writer.drain()
                elif msg_type == MsgType.TEXT_MSG:
                    sender = meta.get("from", addr[0])
                    print(f"\n💬 [{sender}] {meta.get('text')}")
                elif msg_type == MsgType.FILE_OFFER:
                    file_id = meta["file_id"]
                    filename = Path(meta["name"]).name  
                    size = meta["size"]
                    sha256 = meta["sha256"]
                    if size > MAX_FILE_SIZE_BYTES:
                        resp = FramingProtocol.encode_frame(
                            MsgType.ERROR,
                            {"error": f"Arquivo excede o teto estrito de 100MB ({size} bytes)"}
                        )
                        writer.write(resp)
                        await writer.drain()
                        continue
                    part_file = TEMP_DIR / f"{file_id}.doxpart"
                    self._transfers[file_id] = {
                        "final_name": filename,
                        "path": part_file,
                        "hasher": hashlib.sha256(),
                        "expected_size": size,
                        "expected_hash": sha256,
                        "received": 0,
                        "file_obj": open(part_file, "wb")
                    }
                    writer.write(FramingProtocol.encode_frame(MsgType.FILE_ACK, {"file_id": file_id, "ready": True}))
                    await writer.drain()
                    print(f"\n📥 [RECEBENDO] {filename} ({size / (1024*1024):.2f} MB)...")
                elif msg_type == MsgType.FILE_CHUNK:
                    file_id = meta["file_id"]
                    t = self._transfers.get(file_id)
                    if t:
                        t["file_obj"].write(payload)
                        t["hasher"].update(payload)
                        t["received"] += len(payload)
                elif msg_type == MsgType.FILE_END:
                    file_id = meta["file_id"]
                    t = self._transfers.pop(file_id, None)
                    if t:
                        t["file_obj"].close()
                        calc_hash = t["hasher"].hexdigest()
                        if calc_hash.lower() == t["expected_hash"].lower():
                            dest = RECEIVED_DIR / t["final_name"]
                            if dest.exists():
                                dest = RECEIVED_DIR / f"{dest.stem}_{file_id[:4]}{dest.suffix}"
                            t["path"].rename(dest)
                            print(f"\n✔ [CONCLUÍDO] Arquivo salvo em: {dest.name}")
                            writer.write(FramingProtocol.encode_frame(MsgType.FILE_ACK, {"file_id": file_id, "success": True}))
                        else:
                            t["path"].unlink(missing_ok=True)
                            print(f"\n✖ [CORROMPIDO] Falha de SHA-256 no arquivo {t['final_name']}!")
                            writer.write(FramingProtocol.encode_frame(MsgType.ERROR, {"error": "Falha na verificação de integridade"}))
                        await writer.drain()
        except (asyncio.IncompleteReadError, ConnectionResetError):
            pass
        finally:
            writer.close()
            await writer.wait_closed()
    async def start(self):
        self.server = await asyncio.start_server(self.handle_client, self.host, self.port)
    async def stop(self):
        if self.server:
            self.server.close()
            await self.server.wait_closed()
if __name__ == "__main__":
    print("[TESTE] NodeServer compilado e estruturado.")
```

### ⚡ [Poseidon] `doxcom_sys/utils/elevation.py`
- **Complexity:** 4 | **Status:** stable
- **Functions:** is_admin, elevate

```python
import os
import sys
IS_WINDOWS = sys.platform == "win32"
def is_admin() -> bool:
    if IS_WINDOWS:
        try:
            import ctypes
            return ctypes.windll.shell32.IsUserAnAdmin() != 0
        except Exception:
            return False
    else:
        return hasattr(os, "geteuid") and os.geteuid() == 0
def elevate(args: list[str] | None = None, wait: bool = True) -> int:
    if not IS_WINDOWS or is_admin():
        return 0
    import ctypes
    target_exe = sys.executable
    cmd_args = args if args is not None else sys.argv[1:]
    params = " ".join(f'"{arg}"' if " " in arg else arg for arg in [sys.argv[0]] + cmd_args)
    ret = ctypes.windll.shell32.ShellExecuteW(
        None, "runas", target_exe, params, os.getcwd(), 1
    )
    if ret > 32:
        return 0
    raise PermissionError(f"[ERR_WIN_UAC] Falha na elevação UAC. Win32 Error Code: {ret}")
if __name__ == "__main__":
    print(f"[TESTE] Plataforma: {sys.platform} | Admin: {is_admin()}")
```

### ⚡ [Dionísio] `doxcom_sys/utils/firewall.py`
- **Complexity:** 6 | **Status:** stable
- **Functions:** check_rules, apply_rules

```python
import subprocess
import sys
from doxcom_sys.config import DEFAULT_DISCOVERY_PORT, DEFAULT_DATA_PORT
from doxcom_sys.utils.elevation import is_admin, IS_WINDOWS
RULE_PREFIX = "DoxneyNet"
class FirewallManager:
    @staticmethod
    def check_rules() -> bool:
        if not IS_WINDOWS:
            return True
        cmd = f'netsh advfirewall firewall show rule name="{RULE_PREFIX}_TCP_IN"'
        res = subprocess.run(cmd, capture_output=True, text=True, shell=True)
        return res.returncode == 0
    @staticmethod
    def apply_rules() -> tuple[bool, str]:
        if not IS_WINDOWS:
            return True, "Termux/Linux: Nenhuma configuração de firewall necessária."
        if not is_admin():
            return False, "Operação exige privilégios de Administrador."
        commands = [
            f'netsh advfirewall firewall add rule name="{RULE_PREFIX}_TCP_IN" dir=in action=allow protocol=TCP localport={DEFAULT_DATA_PORT} profile=any',
            f'netsh advfirewall firewall add rule name="{RULE_PREFIX}_UDP_IN" dir=in action=allow protocol=UDP localport={DEFAULT_DISCOVERY_PORT} profile=any',
        ]
        for cmd in commands:
            res = subprocess.run(cmd, capture_output=True, text=True, shell=True)
            if res.returncode != 0:
                return False, f"Falha ao aplicar regra: {res.stderr.strip()}"
        return True, "Regras de Firewall adicionadas com sucesso!"
if __name__ == "__main__":
    print(f"[TESTE] Status Firewall: {FirewallManager.check_rules()}")
```

### ⚡ [Poseidon] `doxcom_sys/utils/net_tools.py`
- **Complexity:** 1 | **Status:** stable
- **Functions:** get_local_ip

```python
import socket
def get_local_ip() -> str:
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("10.255.255.255", 1))
        ip = s.getsockname()[0]
    except Exception:
        try:
            ip = socket.gethostbyname(socket.gethostname())
        except Exception:
            ip = "127.0.0.1"
    finally:
        s.close()
    return ip
if __name__ == "__main__":
    print(f"[TESTE] IP Local detectado: {get_local_ip()}")
```
