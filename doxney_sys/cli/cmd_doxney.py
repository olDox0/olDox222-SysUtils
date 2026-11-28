# doxney_sys/cli/cmd_doxney.py
"""
Interface CLI Click para o subsistema Doxney.
Integrado ao orquestrador Zeus do SysUtils.
"""
import asyncio
import os
import click
from pathlib import Path
from doxney_sys.config import MAX_FILE_SIZE_BYTES

@click.group("doxnet", help="⚡ Doxney: Comunicação e Compartilhamento de Arquivos Local.")
def cli():
    """Ponto de entrada do subsistema Doxney."""
    pass

@cli.command("status", help="Exibe status da rede e configurações locais.")
def cmd_status():
    """Diagnóstico rápido do nó local."""
    from doxney_sys.utils.firewall import FirewallManager
    from doxney_sys.utils.elevation import is_admin

    fw_ok = FirewallManager.check_rules()
    admin_ok = is_admin()

    click.secho("\n── [ DOXNEY SYSUTILS NODE ] ──", fg="cyan", bold=True)
    click.echo(f"  ■ Limite de Arquivo      : {MAX_FILE_SIZE_BYTES / (1024*1024):.0f} MB")
    click.echo(f"  ■ Administrador (Elevado): {'SIM' if admin_ok else 'NÃO'}")
    click.echo(f"  ■ Regras no Firewall     : {'CONFIGURADAS' if fw_ok else 'NÃO DETECTADAS'}")
    if not fw_ok:
        click.secho("  💡 Execute 'sysutils doxnet firewall' para liberar portas.", fg="yellow")
    click.secho("  ■ Status                 : Operacional\n", fg="green")

@cli.command("firewall", help="Configura portas UDP e TCP no Firewall do Windows (Elevado).")
def cmd_firewall():
    """Configura regras de tráfego de entrada no Windows."""
    from doxney_sys.utils.elevation import is_admin, elevate
    from doxney_sys.utils.firewall import FirewallManager

    if not is_admin():
        click.secho("[!] Solicitando permissão de Administrador (UAC)...", fg="yellow")
        try:
            elevate(["doxnet", "firewall"])
            click.echo("Processo de elevação concluído.")
            return
        except Exception as e:
            click.secho(f"✖ Erro ao solicitar elevação: {e}", fg="red")
            return

    ok, msg = FirewallManager.apply_rules()
    if ok:
        click.secho(f"✔ {msg}", fg="green", bold=True)
    else:
        click.secho(f"✖ {msg}", fg="red")

@cli.command("peers", help="Escuta a rede local e lista os nós ativos.")
@click.option("--timeout", "-t", default=5, help="Tempo de escuta em segundos (Padrão: 5s).")
def cmd_peers(timeout):
    """Rastreia vizinhos na LAN via UDP Broadcast."""
    from doxney_sys.discovery.beacon import DiscoveryBeacon
    
    async def _run():
        click.secho(f"\n🔍 Escutando anúncios na rede local por {timeout}s...", fg="yellow")
        beacon = DiscoveryBeacon(node_name=f"Host-{os.getlogin()}")
        await beacon.start()
        try:
            await asyncio.sleep(timeout)
            active = beacon.peers.get_active()
            if not active:
                click.secho("✖ Nenhum nó localizado na sub-rede.", fg="red")
                click.echo("  💡 Dica: Rode 'sysutils doxnet run' em outro terminal/máquina.")
            else:
                click.secho(f"✔ {len(active)} nó(s) encontrado(s):", fg="green", bold=True)
                for peer in active:
                    click.echo(f"  ■ [{peer.node_id}] {peer.name} -> {peer.ip}:{peer.tcp_port}")
            print()
        finally:
            await beacon.stop()

    asyncio.run(_run())

@cli.command("run", help="Inicia o nó Doxney em primeiro plano (Beacon + TCP Server).")
def cmd_run():
    """Mantém o nó vivo e visível na sub-rede."""
    from doxney_sys.discovery.beacon import DiscoveryBeacon
    from doxney_sys.transport.server import NodeServer

    node_name = f"WinNode-{os.getlogin()}"

    async def _main():
        beacon = DiscoveryBeacon(node_name=node_name)
        server = NodeServer()
        
        await server.start()
        await beacon.start()

        click.secho(f"\n🚀 Nó Doxney ativo: [{beacon.node_id}] '{node_name}'", fg="green", bold=True)
        click.echo("  ■ UDP Discovery: Porta 47880")
        click.echo("  ■ TCP Server   : Porta 47881")
        click.secho("Pressione Ctrl+C para encerrar...\n", fg="cyan")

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

if __name__ == "__main__":
    cli()
