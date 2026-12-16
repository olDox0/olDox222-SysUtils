# doxcom_sys/utils/firewall.py
"""
Gerenciador de Firewall Multiplataforma para Doxcom.
No Windows adiciona regras de entrada; no Linux/Termux aprova automaticamente.

Migração DoxneyNet_* -> DoxcomNet_* (rename doxney -> doxcom):
  - check_rules() aceita regras novas OU legadas (as portas continuam abertas).
  - migrate_legacy() é DRY-RUN por padrão; só executa com dry_run=False + admin.
  - Ordem segura: adiciona as novas ANTES de remover as antigas.
"""
import subprocess
from doxcom_sys.config import DEFAULT_DISCOVERY_PORT, DEFAULT_DATA_PORT
from doxcom_sys.utils.elevation import is_admin, IS_WINDOWS

RULE_PREFIX = "DoxcomNet"
LEGACY_RULE_PREFIX = "DoxneyNet"

_NETSH = "netsh advfirewall firewall"


def _add_cmds(prefix: str) -> list[str]:
    return [
        f'{_NETSH} add rule name="{prefix}_TCP_IN" dir=in action=allow protocol=TCP localport={DEFAULT_DATA_PORT} profile=any',
        f'{_NETSH} add rule name="{prefix}_UDP_IN" dir=in action=allow protocol=UDP localport={DEFAULT_DISCOVERY_PORT} profile=any',
    ]


def _delete_cmds(prefix: str) -> list[str]:
    return [f'{_NETSH} delete rule name="{prefix}_{s}"' for s in ("TCP_IN", "UDP_IN")]


def build_migration_plan(legacy_present: bool, new_present: bool) -> list[str]:
    """Função pura: comandos netsh na ordem segura (adiciona novas, depois remove antigas)."""
    plan: list[str] = []
    if not new_present:
        plan += _add_cmds(RULE_PREFIX)
    if legacy_present:
        plan += _delete_cmds(LEGACY_RULE_PREFIX)
    return plan


def rollback_plan() -> list[str]:
    """Comandos para voltar às regras antigas (reversibilidade)."""
    return _add_cmds(LEGACY_RULE_PREFIX) + _delete_cmds(RULE_PREFIX)


class FirewallManager:
    @staticmethod
    def _exists(rule_name: str) -> bool:
        cmd = f'{_NETSH} show rule name="{rule_name}"'
        res = subprocess.run(cmd, capture_output=True, text=True, shell=True)
        return res.returncode == 0

    @classmethod
    def new_present(cls) -> bool:
        return cls._exists(f"{RULE_PREFIX}_TCP_IN") and cls._exists(f"{RULE_PREFIX}_UDP_IN")

    @classmethod
    def legacy_present(cls) -> bool:
        return cls._exists(f"{LEGACY_RULE_PREFIX}_TCP_IN") or cls._exists(f"{LEGACY_RULE_PREFIX}_UDP_IN")

    @classmethod
    def check_rules(cls) -> bool:
        """Regras ativas (novas ou legadas). Termux/Linux sempre True."""
        if not IS_WINDOWS:
            return True
        return cls._exists(f"{RULE_PREFIX}_TCP_IN") or cls._exists(f"{LEGACY_RULE_PREFIX}_TCP_IN")

    @classmethod
    def apply_rules(cls) -> tuple[bool, str]:
        """Aplica as regras novas no Windows (idempotente: não duplica)."""
        if not IS_WINDOWS:
            return True, "Termux/Linux: Nenhuma configuração de firewall necessária."
        if not is_admin():
            return False, "Operação exige privilégios de Administrador."
        if cls.new_present():
            return True, "Regras de Firewall já presentes."
        for cmd in _add_cmds(RULE_PREFIX):
            res = subprocess.run(cmd, capture_output=True, text=True, shell=True)
            if res.returncode != 0:
                return False, f"Falha ao aplicar regra: {res.stderr.strip()}"
        return True, "Regras de Firewall adicionadas com sucesso!"

    @classmethod
    def migrate_legacy(cls, dry_run: bool = True) -> tuple[bool, str, list[str]]:
        """Migra DoxneyNet_* -> DoxcomNet_*. Retorna (ok, mensagem, plano)."""
        if not IS_WINDOWS:
            return True, "Termux/Linux: nada a migrar.", []
        plan = build_migration_plan(cls.legacy_present(), cls.new_present())
        if not plan:
            return True, "Nada a migrar: sem regras legadas e as novas já existem.", []
        if dry_run:
            return True, "DRY-RUN: nada foi executado.", plan
        if not is_admin():
            return False, "Operação exige privilégios de Administrador.", plan
        for cmd in plan:
            res = subprocess.run(cmd, capture_output=True, text=True, shell=True)
            if res.returncode != 0:
                return False, f"Falhou em: {cmd} -> {res.stderr.strip() or res.stdout.strip()}", plan
        return True, "Migração concluída.", plan


if __name__ == "__main__":
    print(f"[TESTE] Status Firewall: {FirewallManager.check_rules()}")
    assert build_migration_plan(True, False)[0].startswith(f"{_NETSH} add")
    print("[OK] Plano de migração: add antes de delete")
