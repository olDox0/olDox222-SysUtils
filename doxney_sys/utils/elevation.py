# doxney_sys/utils/elevation.py
"""
Utilitário de Elevação e Verificação de Privilégios Multiplataforma.
Compatível com Windows UAC e Termux/Linux.
"""
import os
import sys

IS_WINDOWS = sys.platform == "win32"

def is_admin() -> bool:
    """Verifica se o processo possui privilégios de Administrador/Root."""
    if IS_WINDOWS:
        try:
            import ctypes
            return ctypes.windll.shell32.IsUserAnAdmin() != 0
        except Exception:
            return False
    else:
        # Termux / Linux
        return hasattr(os, "geteuid") and os.geteuid() == 0

def elevate(args: list[str] | None = None, wait: bool = True) -> int:
    """Dispara elevação UAC no Windows. No Termux/Linux é no-op."""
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
