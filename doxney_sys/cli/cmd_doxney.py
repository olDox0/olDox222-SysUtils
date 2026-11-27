# doxney_sys/cli/cmd_doxney.py
"""
Interface CLI Click para o subsistema Doxney.
Integrado ao orquestrador Zeus do SysUtils.
"""
import asyncio
import click
from pathlib import Path
from doxney_sys.config import MAX_FILE_SIZE_BYTES

@click.group("dox", help="⚡ Doxney: Comunicação e Compartilhamento de Arquivos Local.")
def cli():
    """Ponto de entrada do subsistema Doxney."""
    pass

@cli.command("status", help="Exibe status da rede e configurações locais.")
def cmd_status():
    """Diagnóstico rápido do nó local."""
    click.secho("\n── [ DOXNEY SYSUTILS NODE ] ──", fg="cyan", bold=True)
    click.echo(f"  ■ Limite Máximo de Envio : {MAX_FILE_SIZE_BYTES / (1024*1024):.0f} MB")
    click.echo(f"  ■ Sistema Operacional    : Windows (AsyncIO IOCP)")
    click.secho("  ■ Status                 : Pronto para operação\n", fg="green")

@cli.command("peers", help="Escuta a rede local e lista os nós ativos.")
@click.option("--timeout", "-t", default=5, help="Tempo de escuta em segundos (Padrão: 5s).")
def cmd_peers(timeout):
    """Rastreia vizinhos na LAN via UDP Broadcast."""
    from doxney_sys.discovery.beacon import DiscoveryBeacon
    
    async def _run():
        click.secho(f"\n🔍 Escutando anúncios na rede local por {timeout}s...", fg="yellow")
        beacon = DiscoveryBeacon(node_name="SysUtils-Inspector")
        await beacon.start()
        try:
            await asyncio.sleep(timeout)
            active = beacon.peers.get_active()
            if not active:
                click.secho("✖ Nenhum nó localizado na sub-rede.", fg="red")
                click.echo("  💡 Dica: Verifique se o Firewall do Windows liberou a porta UDP 47880.")
            else:
                click.secho(f"✔ {len(active)} nó(s) encontrado(s):", fg="green", bold=True)
                for peer in active:
                    click.echo(f"  ■ [{peer.node_id}] {peer.name} -> {peer.ip}:{peer.tcp_port}")
            print()
        finally:
            await beacon.stop()

    asyncio.run(_run())

if __name__ == "__main__":
    cli()
