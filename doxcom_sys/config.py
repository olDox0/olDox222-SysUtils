# doxney_sys/config.py
"""
Configurações Globais e Constantes do Subsistema Doxney.
Define limites de cota (100MB), portas padrão, buffers e diretórios seguros.
"""
import os
from pathlib import Path

# Limites Operacionais
MAX_FILE_SIZE_BYTES = 100 * 1024 * 1024  # Estritamente 100 MB
CHUNK_SIZE_BYTES = 256 * 1024           # 256 KB por chunk STRAP

# Portas Padrão de Rede
DEFAULT_DISCOVERY_PORT = 47880  # UDP Broadcast
DEFAULT_DATA_PORT = 47881       # TCP Control/Data

# Estrutura de Diretórios
# F0(a): storage home-based (cwd-independent, nunca em git)
BASE_DIR = Path(os.environ.get("DOXCOM_HOME")
                or (Path.home() / ".doxoade" / "doxcom"))
STORAGE_DIR = BASE_DIR
RECEIVED_DIR = STORAGE_DIR / "received"
TEMP_DIR = STORAGE_DIR / "in_flight"

MAGIC_BYTES = b"DOXN"

def ensure_storage():
    """Garante a existência das pastas seguras."""
    RECEIVED_DIR.mkdir(parents=True, exist_ok=True)
    TEMP_DIR.mkdir(parents=True, exist_ok=True)

if __name__ == "__main__":
    ensure_storage()
    assert MAX_FILE_SIZE_BYTES == 104857600
    print(f"[OK] Configurações validadas. Storage preparado em: {STORAGE_DIR}")
