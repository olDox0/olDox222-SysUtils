# doxney_sys/utils/elevation.py
"""
Utilitário de Diagnóstico de Privilégios e Elevação UAC para Windows.
Garante execução com privilégios administrativos para operações de rede e firewall.
"""
import ctypes
import os
import sys
import subprocess

def is_admin() -> bool:
    """Verifica se o processo atual possui privilégios de Administrador."""
    try:
        return ctypes.windll.shell32.IsUserAnAdmin() != 0
    except Exception:
        return False

def elevate(args: list[str] | None = None, wait: bool = True) -> int:
    """
    Relança o processo atual com prompt UAC (Administrador).
    
    Plano A: ShellExecuteW com verbo 'runas'.
    Plano B: Retorna erro informando a necessidade de console elevado manual.
    """
    if is_admin():
        return 0

    target_exe = sys.executable
    cmd_args = args if args is not None else sys.argv[1:]
    # Escapa argumentos para passagem segura na API Win32
    params = " ".join(f'"{arg}"' if " " in arg else arg for arg in [sys.argv[0]] + cmd_args)

    ret = ctypes.windll.shell32.ShellExecuteW(
        None,
        "runas",
        target_exe,
        params,
        os.getcwd(),
        1  # SW_SHOWNORMAL
    )

    if ret > 32:
        return 0  # Elevação disparada com sucesso
    else:
        raise PermissionError(f"[ERR_WIN_UAC] Falha na elevação UAC. Win32 Error Code: {ret}")

if __name__ == "__main__":
    print("[TESTE] Verificando Elevação...")
    admin = is_admin()
    print(f"  ■ Privilégios Administrativos: {'SIM' if admin else 'NÃO'}")
