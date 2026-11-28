# doxney_sys/utils/firewall.py
"""
Gerenciador de Regras de Firewall do Windows para o Doxney.
Garante liberação das portas UDP (Discovery) e TCP (Data) para tráfego local.
"""
import subprocess
from doxney_sys.config import DEFAULT_DISCOVERY_PORT, DEFAULT_DATA_PORT
from doxney_sys.utils.elevation import is_admin, elevate

RULE_PREFIX = "DoxneyNet"

class FirewallManager:
    @staticmethod
    def check_rules() -> bool:
        """Verifica se as regras do Doxney estão cadastradas."""
        cmd = f'netsh advfirewall firewall show rule name="{RULE_PREFIX}_TCP_IN"'
        res = subprocess.run(cmd, capture_output=True, text=True, shell=True)
        return res.returncode == 0

    @staticmethod
    def apply_rules() -> tuple[bool, str]:
        """
        Cadastra regras de entrada no Firewall do Windows.
        Exige elevação de privilégio.
        """
        if not is_admin():
            return False, "Operação exige privilégios de Administrador."

        commands = [
            # TCP Data / Transfer
            f'netsh advfirewall firewall add rule name="{RULE_PREFIX}_TCP_IN" dir=in action=allow protocol=TCP localport={DEFAULT_DATA_PORT} profile=any',
            # UDP Discovery / Beacon
            f'netsh advfirewall firewall add rule name="{RULE_PREFIX}_UDP_IN" dir=in action=allow protocol=UDP localport={DEFAULT_DISCOVERY_PORT} profile=any',
        ]

        for cmd in commands:
            res = subprocess.run(cmd, capture_output=True, text=True, shell=True)
            if res.returncode != 0:
                return False, f"Falha ao aplicar regra: {res.stderr.strip()}"

        return True, "Regras de Firewall adicionadas com sucesso!"

if __name__ == "__main__":
    print("[TESTE] Verificando status de regras do Firewall...")
    status = FirewallManager.check_rules()
    print(f"  ■ Regras ativas: {'SIM' if status else 'NÃO'}")
