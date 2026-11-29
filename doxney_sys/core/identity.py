# doxney_sys/core/identity.py
"""
Gerenciamento de Identidade Persistente e Codinomes para Nós Doxney.
Garante que cada máquina mantenha seu codinome e UUID estáveis entre reinicializações.
"""
import json
import random
import uuid
from pathlib import Path
from doxney_sys.config import STORAGE_DIR, ensure_storage

IDENTITY_FILE = STORAGE_DIR / "identity.json"

DEFAULT_CODENAMES = [
    "apricot", "blueberry", "catoupole", "cranberry",
    "damson", "elderberry", "fig", "grape", "hazelnut"
]

class NodeIdentity:
    def __init__(self, node_id: str, codename: str):
        self.node_id = node_id
        self.codename = codename.strip().lower()

    @classmethod
    def load_or_create(cls, custom_name: str | None = None) -> "NodeIdentity":
        """Carrega identidade persistente do disco ou cria uma nova com codinome amigável."""
        ensure_storage()

        if IDENTITY_FILE.exists():
            try:
                data = json.loads(IDENTITY_FILE.read_text(encoding="utf-8"))
                node_id = data.get("node_id", str(uuid.uuid4())[:8])
                codename = custom_name or data.get("codename", random.choice(DEFAULT_CODENAMES))
                ident = cls(node_id, codename)
                if custom_name and custom_name != data.get("codename"):
                    ident.save()
                return ident
            except Exception:
                pass  # Em caso de JSON corrompido, recria abaixo

        # Nova identidade
        node_id = str(uuid.uuid4())[:8]
        codename = custom_name or random.choice(DEFAULT_CODENAMES)
        ident = cls(node_id, codename)
        ident.save()
        return ident

    def save(self):
        """Persiste identidade em dox_storage/identity.json."""
        ensure_storage()
        payload = {
            "node_id": self.node_id,
            "codename": self.codename
        }
        IDENTITY_FILE.write_text(json.dumps(payload, indent=2), encoding="utf-8")

if __name__ == "__main__":
    print("[TESTE] Validando NodeIdentity...")
    ident = NodeIdentity.load_or_create(custom_name="test_node")
    assert ident.codename == "test_node"
    print(f"[OK] Identidade carregada: Codinome={ident.codename} | ID={ident.node_id}")
