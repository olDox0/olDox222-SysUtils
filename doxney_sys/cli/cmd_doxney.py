# doxney_sys/cli/cmd_doxney.py
"""
Interface CLI Click para o subsistema Doxney.
Suporte Multiplataforma, Auto-Resolve de Node ID e Streaming STRAP.
"""
import asyncio
import ipaddress
import os
import sys
import click
from pathlib import Path
from doxney_sys.config import MAX_FILE_SIZE_BYTES, RECEIVED_DIR
from doxney_sys.utils.net_tools import get_local_ip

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

async def _resolve_target(target: str, timeout: float = 3.0) -> tuple[str, int]:
    """Resolve IP direto ou busca o IP do nó via Node ID na rede local."""
    if _is_ip(target):
        from doxney_sys.config import DEFAULT_DATA_PORT
        return target, DEFAULT_DATA_PORT

    click.echo(f"🔍 Procurando nó [{target}] na sub-rede via Broadcast UDP...")
    from doxney_sys.discovery.beacon import DiscoveryBeacon
    beacon = DiscoveryBeacon(node_name="TargetResolver")
    await beacon.start()
    try:
        start_time = asyncio.get_event_loop().time()
        while (asyncio.get_event_loop().time() - start_time) < timeout:
            await asyncio.sleep(0.3)
            for peer in beacon.peers.get_active():
                if peer.node_id.lower().startswith(target.lower()):
                    click.secho(f"✔ Nó localizado: [{peer.node_id}] {peer.name} no IP {peer.ip}", fg="green")
                    return peer.ip, peer.tcp_port
    finally:
        await beacon.stop()

    raise ConnectionError(f"Nenhum nó com ID ou prefixo '{target}' respondeu após {timeout}s.")

@click.group("doxnet", help="⚡ Doxney: Comunicação e Compartilhamento de Arquivos Local.")
def cli():
    """Ponto de entrada do subsistema Doxney."""
    pass

@cli.command("status", help="Exibe status da rede e diagnóstico local.")
def cmd_status():
    """Diagnóstico rápido do nó local."""
    from doxney_sys.utils.firewall import FirewallManager
    from doxney_sys.utils.elevation import is_admin, IS_WINDOWS

    fw_ok = FirewallManager.check_rules()
    my_ip = get_local_ip()

    click.secho("\n── [ DOXNEY SYSUTILS NODE ] ──", fg="cyan", bold=True)
    click.echo(f"  ■ Plataforma             : {_get_os_display()}")
    click.echo(f"  ■ Meu IP Local           : {my_ip}")
    click.echo(f"  ■ Limite de Arquivo      : {MAX_FILE_SIZE_BYTES / (1024*1024):.0f} MB")
    click.echo(f"  ■ Privilégios Elevados   : {'SIM' if is_admin() else 'NÃO'}")
    if IS_WINDOWS:
        click.echo(f"  ■ Regras de Firewall     : {'CONFIGURADAS' if fw_ok else 'PENDENTES'}")
    click.echo(f"  ■ Pasta de Recebidos     : {RECEIVED_DIR.resolve()}")
    click.secho("  ■ Status                 : Operacional\n", fg="green")

@cli.command("firewall", help="Configura portas no Firewall do Windows (Elevado).")
def cmd_firewall():
    """Configura regras de tráfego de entrada."""
    from doxney_sys.utils.elevation import is_admin, elevate, IS_WINDOWS
    from doxney_sys.utils.firewall import FirewallManager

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
def cmd_run():
    """Mantém o nó vivo, escuta mensagens e transfere arquivos."""
    from doxney_sys.discovery.beacon import DiscoveryBeacon
    from doxney_sys.transport.server import NodeServer
    from doxney_sys.utils.firewall import FirewallManager
    from doxney_sys.utils.elevation import IS_WINDOWS

    if IS_WINDOWS and not FirewallManager.check_rules():
        click.secho("⚠ [AVISO] Portas do Doxney não estão registradas no Firewall do Windows!", fg="yellow", bold=True)
        if click.confirm("Deseja aplicar as regras de Firewall agora?", default=True):
            from doxney_sys.utils.elevation import elevate, is_admin
            if not is_admin():
                elevate(["doxnet", "firewall"])
                click.echo("Aguarde a conclusão da janela UAC e reinicie o run.")
                return
            FirewallManager.apply_rules()

    node_user = os.environ.get("USER") or os.environ.get("USERNAME") or "Node"
    node_name = f"WinNode-{node_user}" if IS_WINDOWS else f"TermuxNode-{node_user}"
    my_ip = get_local_ip()

    async def _main():
        beacon = DiscoveryBeacon(node_name=node_name)
        server = NodeServer()
        
        await server.start()
        await beacon.start()

        click.secho(f"\n🚀 Nó Doxney ativo: [{beacon.node_id}] '{node_name}'", fg="green", bold=True)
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

@cli.command("peers", help="Escuta a rede local e lista os nós ativos.")
@click.option("--timeout", "-t", default=5, help="Tempo de escuta em segundos (Padrão: 5s).")
def cmd_peers(timeout):
    """Rastreia vizinhos na LAN via UDP Broadcast."""
    from doxney_sys.discovery.beacon import DiscoveryBeacon
    
    async def _run():
        click.secho(f"\n🔍 Escutando anúncios na rede local por {timeout}s...", fg="yellow")
        beacon = DiscoveryBeacon(node_name="Scanner")
        await beacon.start()
        try:
            await asyncio.sleep(timeout)
            active = beacon.peers.get_active()
            if not active:
                click.secho("✖ Nenhum nó localizado na sub-rede.", fg="red")
            else:
                click.secho(f"✔ {len(active)} nó(s) encontrado(s):", fg="green", bold=True)
                for peer in active:
                    click.echo(f"  ■ [{peer.node_id}] {peer.name} -> {peer.ip}:{peer.tcp_port}")
            print()
        finally:
            await beacon.stop()

    asyncio.run(_run())

@cli.command("msg", help="Envia mensagem de texto para outro nó (por IP ou Node ID).")
@click.argument("target")
@click.argument("text")
def cmd_msg(target, text):
    """Envia mensagem direta resolvendo IP ou Node ID."""
    from doxney_sys.transport.client import NodeClient

    async def _send():
        try:
            ip, port = await _resolve_target(target)
            sender = f"Node-{os.environ.get('USERNAME') or os.environ.get('USER') or 'Client'}"
            client = NodeClient(target_ip=ip, port=port)
            await client.send_message(text, sender)
            click.secho(f"✔ Mensagem entregue a [{target}] ({ip})!", fg="green")
        except Exception as e:
            click.secho(f"✖ Falha na comunicação: {e}", fg="red")

    asyncio.run(_send())

@cli.command("send", help="Transmite arquivo (até 100MB) para outro nó (por IP ou Node ID).")
@click.argument("target")
@click.argument("file_path", type=click.Path(exists=True, dir_okay=False))
def cmd_send(target, file_path):
    """Envia arquivo via streaming STRAP com verificação SHA-256."""
    from doxney_sys.transport.client import NodeClient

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
