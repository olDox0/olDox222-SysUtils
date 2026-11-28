# doxney_sys/cli/cmd_doxney.py
"""
Interface CLI Click para o subsistema Doxney.
Integrado ao orquestrador Zeus do SysUtils.
"""
import asyncio
import os
import click
from pathlib import Path
from doxney_sys.config import MAX_FILE_SIZE_BYTES, RECEIVED_DIR

@click.group("doxnet", help="⚡ Doxney: Comunicação e Compartilhamento de Arquivos Local.")
def cli():
    """Ponto de entrada do subsistema Doxney."""
    pass

@cli.command("status", help="Exibe status da rede e diretórios locais.")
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
    click.echo(f"  ■ Pasta de Recebidos     : {RECEIVED_DIR.resolve()}")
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

@cli.command("msg", help="Envia mensagem de texto para outro nó.")
@click.argument("target_ip")
@click.argument("text")
def cmd_msg(target_ip, text):
    """Envia mensagem direta."""
    from doxney_sys.transport.client import NodeClient

    async def _send():
        sender = f"WinNode-{os.getlogin()}"
        client = NodeClient(target_ip=target_ip)
        try:
            await client.send_message(text, sender)
            click.secho(f"✔ Mensagem entregue a {target_ip}!", fg="green")
        except Exception as e:
            click.secho(f"✖ Falha ao conectar em {target_ip}: {e}", fg="red")

    asyncio.run(_send())

@cli.command("send", help="Transmite um arquivo (até 100MB) para outro nó.")
@click.argument("target_ip")
@click.argument("file_path", type=click.Path(exists=True, dir_okay=False))
def cmd_send(target_ip, file_path):
    """Envia arquivo via streaming STRAP com verificação SHA-256."""
    from doxney_sys.transport.client import NodeClient

    path = Path(file_path)

    def _progress(sent, total):
        pct = (sent / total) * 100
        click.echo(f"\r  Progresso: {pct:.1f}% ({sent/(1024*1024):.2f}/{total/(1024*1024):.2f} MB)", nl=False)

    async def _send():
        client = NodeClient(target_ip=target_ip)
        click.secho(f"\n📤 Enviando '{path.name}' para {target_ip}...", fg="yellow")
        try:
            success = await client.send_file(path, progress_callback=_progress)
            print()
            if success:
                click.secho(f"✔ Arquivo '{path.name}' enviado e validado com sucesso!", fg="green", bold=True)
            else:
                click.secho("✖ Falha na validação final do arquivo no destino.", fg="red")
        except Exception as e:
            print()
            click.secho(f"✖ Falha na transmissão: {e}", fg="red")

    asyncio.run(_send())

if __name__ == "__main__":
    cli()
