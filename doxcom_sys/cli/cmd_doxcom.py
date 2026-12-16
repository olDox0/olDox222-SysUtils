# doxcom_sys/cli/cmd_doxcom.py
"""
Interface CLI Click para o subsistema Doxcom.
Resolução Soberana por Codinomes (apricot, blueberry, catoupole, etc.).
"""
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
    """Resolve IP direto, Loopback ou busca na sub-rede por Codinome / Node ID."""
    from doxcom_sys.config import DEFAULT_DATA_PORT
    
    if _is_ip(target):
        return target, DEFAULT_DATA_PORT

    # Auto-envio / Loopback: se mandar para o próprio codinome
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

@click.group("doxnet", help="⚡ Doxcom: Comunicação e Compartilhamento de Arquivos Local.")
def cli():
    """Ponto de entrada do subsistema Doxcom."""
    pass

@cli.command("name", help="Exibe ou define o codinome permanente deste nó.")
@click.argument("new_name", required=False)
def cmd_name(new_name):
    """Consulta ou altera o codinome persistente."""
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
    """Diagnóstico rápido do nó local."""
    from doxcom_sys.utils.firewall import FirewallManager
    from doxcom_sys.utils.elevation import is_admin, IS_WINDOWS

    ident = NodeIdentity.load_or_create()
    fw_ok = FirewallManager.check_rules()
    my_ip = get_local_ip()

    click.secho("\n── [ DOXCOM SYSUTILS NODE ] ──", fg="cyan", bold=True)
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
@click.option("--migrate", is_flag=True,
              help="Migra regras antigas DoxneyNet_* para DoxcomNet_* (mostra o plano; DRY-RUN por padrão).")
@click.option("--apply", "do_apply", is_flag=True,
              help="Com --migrate: executa de fato (exige Administrador).")
def cmd_firewall(migrate, do_apply):
    """Configura regras de tráfego de entrada."""
    from doxcom_sys.utils.elevation import is_admin, elevate, IS_WINDOWS
    from doxcom_sys.utils.firewall import FirewallManager, rollback_plan

    if not IS_WINDOWS:
        click.secho("Termux/Linux: Portas locais não necessitam de configuração no Firewall.", fg="green")
        return

    if migrate:
        if do_apply and not is_admin():
            click.secho("[!] Solicitando permissão de Administrador (UAC)...", fg="yellow")
            try:
                elevate(["doxnet", "firewall", "--migrate", "--apply"])
            except Exception as e:
                click.secho(f"✖ Erro na elevação: {e}", fg="red")
            return
        ok, msg, plan = FirewallManager.migrate_legacy(dry_run=not do_apply)
        click.secho(f"{'✔' if ok else '✖'} {msg}", fg="green" if ok else "red", bold=True)
        for cmd in plan:
            click.echo(f"  $ {cmd}")
        if plan:
            click.echo("  Rollback (se precisar voltar):")
            for cmd in rollback_plan():
                click.echo(f"  $ {cmd}")
            if not do_apply:
                click.echo("  Para executar: sysutils doxnet firewall --migrate --apply")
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

@cli.command("run", help="Inicia o nó Doxcom em primeiro plano (Beacon + TCP Server).")
@click.option("--name", "-n", "custom_name", help="Substitui o codinome temporariamente nesta execução.")
def cmd_run(custom_name):
    """Mantém o nó vivo com seu codinome na sub-rede."""
    from doxcom_sys.discovery.beacon import DiscoveryBeacon
    from doxcom_sys.transport.server import NodeServer
    from doxcom_sys.utils.firewall import FirewallManager
    from doxcom_sys.utils.elevation import IS_WINDOWS

    if IS_WINDOWS and not FirewallManager.check_rules():
        click.secho("⚠ [AVISO] Portas do Doxcom não estão registradas no Firewall do Windows!", fg="yellow", bold=True)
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

        click.secho(f"\n🚀 Nó Doxcom ativo: [{ident.codename.upper()}] ({ident.node_id})", fg="green", bold=True)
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
    """Rastreia vizinhos na LAN via UDP Broadcast."""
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
    """Envia mensagem direta."""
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
    """Envia arquivo via streaming STRAP com verificação SHA-256."""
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

# F0-FORMAL T2/T3: doctor + provision (falha nunca derruba a CLI base)
try:
    from doxcom_sys.cli.cmd_ops import register_ops
    register_ops(cli)
except Exception as _ops_err:
    print(f"[warn] ops indisponíveis: {_ops_err}", file=sys.stderr)


# D1: orn-ask (cliente do relay ORN usado pelo painel Doxly)
try:
    from doxcom_sys.cli.cmd_orn import register_orn
    register_orn(cli)
except Exception as _orn_err:
    print(f"[warn] orn-ask indisponível: {_orn_err}", file=sys.stderr)


if __name__ == "__main__":
    cli()
