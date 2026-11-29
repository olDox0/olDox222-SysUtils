# doxney_sys/utils/firewall.py
"""
Gerenciador de Firewall Multiplataforma para Doxney.
No Windows adiciona regras de entrada; no Linux/Termux aprova automaticamente.
"""
import subprocess
import sys
from doxney_sys.config import DEFAULT_DISCOVERY_PORT, DEFAULT_DATA_PORT
from doxney_sys.utils.elevation import is_admin, IS_WINDOWS

RULE_PREFIX = "DoxneyNet"

class FirewallManager:
    @staticmethod
    def check_rules() -> bool:
        """Verifica se as regras estão ativas. Termux sempre retorna True."""
        if not IS_WINDOWS:
            return True
        cmd = f'netsh advfirewall firewall show rule name="{RULE_PREFIX}_TCP_IN"'
        res = subprocess.run(cmd, capture_output=True, text=True, shell=True)
        return res.returncode == 0

    @staticmethod
    def apply_rules() -> tuple[bool, str]:
        """Aplica regras de firewall no Windows se necessário."""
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
