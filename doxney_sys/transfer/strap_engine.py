# doxney_sys/transfer/strap_engine.py
"""
Motor STRAP (Streaming, Assíncrono com Pitstop) de Transferência de Arquivos.
Responsável pelo fatiamento, hashing progressivo e garantia da quota <= 100MB.
"""
import asyncio
import hashlib
from pathlib import Path
from typing import AsyncGenerator
from doxney_sys.config import MAX_FILE_SIZE_BYTES, CHUNK_SIZE_BYTES

class QuotaExceededError(ValueError):
    """Lançado se o arquivo exceder o teto estrito de 100 MB."""
    pass

class IntegrityError(RuntimeError):
    """Lançado quando o SHA-256 verificado diverge do esperado."""
    pass

class StrapEngine:
    @staticmethod
    def inspect_file(filepath: Path) -> dict:
        """Coleta metadados com verificação antecipada de cota."""
        if not filepath.exists():
            raise FileNotFoundError(f"Arquivo não localizado: {filepath}")
        
        size = filepath.stat().st_size
        if size > MAX_FILE_SIZE_BYTES:
            raise QuotaExceededError(
                f"Tamanho {size} bytes excede o limite estrito de 100 MB ({MAX_FILE_SIZE_BYTES} bytes)"
            )
        
        hasher = hashlib.sha256()
        with open(filepath, "rb") as f:
            while chunk := f.read(CHUNK_SIZE_BYTES):
                hasher.update(chunk)
                
        return {
            "name": filepath.name,
            "size": size,
            "sha256": hasher.hexdigest()
        }

    @staticmethod
    async def stream_reader(filepath: Path) -> AsyncGenerator[bytes, None]:
        """Lê blocos do arquivo de forma cooperativa sem saturar o event loop."""
        with open(filepath, "rb") as f:
            while True:
                chunk = await asyncio.to_thread(f.read, CHUNK_SIZE_BYTES)
                if not chunk:
                    break
                yield chunk

if __name__ == "__main__":
    print("[TESTE] Verificando StrapEngine...")
    import tempfile
    
    with tempfile.NamedTemporaryFile(delete=False) as tmp:
        tmp.write(b"0" * (1024 * 1024)) # 1 MB
        tmp_path = Path(tmp.name)
        
    try:
        meta = StrapEngine.inspect_file(tmp_path)
        assert meta["size"] == 1024 * 1024
        print(f"[OK] Metadados extraídos com sucesso: {meta['sha256'][:16]}...")
    finally:
        tmp_path.unlink()
