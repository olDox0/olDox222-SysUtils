# doxcom_sys/core/sha_handshake.py
"""Handshake SHA-256 do commit git (Python puro, sem binário git)."""
import hashlib
from pathlib import Path

def compute_repo_sha(repo_root: Path) -> str:
    """Calcula SHA-256 do HEAD do repo (Python puro, lê .git/HEAD)."""
    gitdir = repo_root / ".git"
    if gitdir.is_file():
        # Submódulo: .git é um arquivo com "gitdir: ..."
        content = gitdir.read_text().strip()
        if content.startswith("gitdir:"):
            gitdir = Path(content.split(":", 1)[1].strip())
            if not gitdir.is_absolute():
                gitdir = repo_root / gitdir
    
    head_file = gitdir / "HEAD"
    if not head_file.exists():
        raise FileNotFoundError(f"HEAD não encontrado em {gitdir}")
    
    head_content = head_file.read_text().strip()
    
    # Se HEAD aponta para uma ref (ex: "ref: refs/heads/main")
    if head_content.startswith("ref:"):
        ref_path = head_content.split(":", 1)[1].strip()
        ref_file = gitdir / ref_path
        if ref_file.exists():
            sha = ref_file.read_text().strip()
            return sha
        # Fallback: packed-refs
        packed = gitdir / "packed-refs"
        if packed.exists():
            for line in packed.read_text().splitlines():
                if line.strip().endswith(ref_path):
                    return line.split()[0]
        raise FileNotFoundError(f"Ref {ref_path} não encontrada")
    
    # HEAD é um SHA direto (detached HEAD)
    return head_content

def verify_sha_match(local_sha: str, remote_sha: str) -> bool:
    """Verifica se os SHAs coincidem (tolerância a maiúsculas/minúsculas)."""
    return local_sha.lower() == remote_sha.lower()

if __name__ == "__main__":
    import sys
    repo = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.cwd()
    try:
        sha = compute_repo_sha(repo)
        print(f"SHA do HEAD: {sha}")
    except Exception as e:
        print(f"Erro: {e}", file=sys.stderr)
        sys.exit(1)