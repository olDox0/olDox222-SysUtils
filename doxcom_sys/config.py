# doxcom_sys/config.py
"""Configurações globais — delega para utils.paths (fonte única, F0-FORMAL T1)."""
import os
from pathlib import Path

from doxcom_sys.utils.paths import (
    storage_dir, received_dir, temp_dir, data_port, discovery_port,
)

MAX_FILE_SIZE_BYTES = 100 * 1024 * 1024
CHUNK_SIZE_BYTES = 256 * 1024

DEFAULT_DISCOVERY_PORT = discovery_port()
DEFAULT_DATA_PORT = data_port()

BASE_DIR = storage_dir()
STORAGE_DIR = BASE_DIR
RECEIVED_DIR = received_dir()
TEMP_DIR = temp_dir()

MAGIC_BYTES = b"DOXN"


def ensure_storage():
    """Garante a existência das pastas seguras."""
    RECEIVED_DIR.mkdir(parents=True, exist_ok=True)
    TEMP_DIR.mkdir(parents=True, exist_ok=True)


if __name__ == "__main__":
    ensure_storage()
    assert MAX_FILE_SIZE_BYTES == 104857600
    print(f"[OK] Configurações validadas. Storage preparado em: {STORAGE_DIR}")
