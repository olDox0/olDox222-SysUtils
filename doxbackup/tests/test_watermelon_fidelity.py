# doxbackup/tests/test_watermelon_fidelity.py
# -*- coding: utf-8 -*-
doxbackup/core/watermelon_fidelity.py
"""
DCT1 Watermelon Fidelity

Sistema de auditoria de fidelidade para backups DCT1 Watermelon.

Princípios:
- não sobrescreve source;
- restaura apenas em diretório temporário/isolado;
- valida tamanho, hash, caminho e política quando disponível;
- gera relatório JSON.
"""

from __future__ import annotations

import hashlib
import os
import tempfile
import time
from dataclasses import dataclass, field, asdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional

try:
    from .watermelon_ext import (
        classify_extension,
        is_ignored_dir,
        normalize_ext,
    )
except Exception:
    classify_extension = None
    is_ignored_dir = None
    normalize_ext = None


WATERMELON_FIDELITY_VERSION = "DCT1W-FID-0.1"
CHUNK_SIZE = 1024 * 1024


@dataclass
class FidelityResult:
    ok: bool = True
    version: str = WATERMELON_FIDELITY_VERSION
    mode: str = "full"
    backup_file: str = ""
    source_dir: str = ""
    started_at: str = ""
    duration_sec: float = 0.0

    total_source_files: int = 0
    total_archive_files: int = 0
    verified_files: int = 0

    missing_in_archive: List[str] = field(default_factory=list)
    extra_in_archive: List[str] = field(default_factory=list)

    size_mismatch: List[Dict[str, Any]] = field(default_factory=list)
    hash_mismatch: List[str] = field(default_factory=list)

    unreadable_source: List[str] = field(default_factory=list)
    path_safety_violations: List[str] = field(default_factory=list)
    policy_violations: List[Dict[str, Any]] = field(default_factory=list)

    warnings: List[str] = field(default_factory=list)
    messages: List[str] = field(default_factory=list)

    def fail(self, message: str) -> None:
        self.ok = False
        self.messages.append(message)

    def warn(self, message: str) -> None:
        self.warnings.append(message)

    def to_dict(self):
        return asdict(self)


def normalize_rel(name: str) -> str:
    """
    Normaliza caminhos para comparação.

    Ex.:
      pasta\\arquivo.txt -> pasta/arquivo.txt
      ./pasta/arquivo.txt -> pasta/arquivo.txt
    """
    txt = str(name).replace("\\", "/").strip()

    while txt.startswith("./"):
        txt = txt[2:]

    while txt.startswith("/"):
        txt = txt[1:]

    p = Path(txt)

    # Remove raiz/anchor se aparecer caminho absoluto indevido.
    if p.is_absolute():
        parts = p.parts[1:]
        txt = "/".join(parts) if parts else p.name

    return txt or Path(name).name


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()

    with open(path, "rb") as f:
        while True:
            chunk = f.read(CHUNK_SIZE)
            if not chunk:
                break
            h.update(chunk)

    return h.hexdigest()


def safe_join(base_dir: Path, rel_path: str) -> Path:
    """
    Impede path traversal.

    O arquivo restaurado deve ficar sempre dentro de base_dir.
    """
    base = Path(base_dir).resolve()
    target = (base / rel_path).resolve()

    try:
        target.relative_to(base)
    except ValueError:
        raise ValueError(f"Path traversal detected: {rel_path}")

    return target


def _relative_safe(path: Path, source: Path) -> str:
    path = path.resolve()
    source = source.resolve()

    try:
        return path.relative_to(source).as_posix()
    except ValueError:
        # Se estiver fora da source, usa apenas o nome.
        # Em modo estrito futuro isso pode virar erro.
        return path.name


def _scan_files(source: Path) -> Iterable[Path]:
    """
    Varredura simples e segura da source.

    Se o backup já tiver uma lista explícita de arquivos,
    prefira passar essa lista para o Fidelity.
    """
    for root, dirs, files in os.walk(source):
        if is_ignored_dir is not None:
            dirs[:] = [d for d in dirs if not is_ignored_dir(d)]
        else:
            dirs[:] = [d for d in dirs if not d.startswith(".")]

        for name in files:
            if normalize_ext is not None and classify_extension is not None:
                ext = normalize_ext(name)
                if classify_extension(ext) == "ignore":
                    continue

            yield Path(root) / name


def build_source_manifest(
    source_dir,
    files: Optional[List[str]] = None,
    include_hashes: bool = True,
) -> Dict[str, Dict[str, Any]]:
    """
    Constrói manifesto da origem.

    Se `files` for fornecido, usa exatamente essa lista.
    Isso é importante para o Fidelity validar o mesmo conjunto
    que o backup decidiu incluir.
    """
    source = Path(source_dir).resolve()
    manifest: Dict[str, Dict[str, Any]] = {}

    if files is None:
        file_iter = list(_scan_files(source))
    else:
        file_iter = [Path(f) for f in files]

    for file_path in file_iter:
        p = Path(file_path).resolve()
        rel = _relative_safe(p, source)

        entry: Dict[str, Any] = {
            "path": rel,
            "size": None,
            "mtime": None,
            "sha256": None,
            "error": None,
        }

        try:
            st = p.stat()
            entry["size"] = st.st_size
            entry["mtime"] = int(st.st_mtime)

            if include_hashes:
                entry["sha256"] = sha256_file(p)

        except OSError as e:
            entry["error"] = f"{type(e).__name__}: {e}"

        manifest[rel] = entry

    return manifest


def normalize_archive_entries(entries) -> Dict[str, Dict[str, Any]]:
    """
    Aceita entradas simples ou ricas.

    Formatos suportados:
    - ("pasta/arquivo.txt", 1234)
    - {"path": "...", "size": ..., "sha256": ..., "codec": ...}
    """
    normalized: Dict[str, Dict[str, Any]] = {}

    for entry in entries:
        if isinstance(entry, tuple):
            path, size = entry
            meta = {
                "path": path,
                "size": size,
            }
        elif isinstance(entry, dict):
            meta = dict(entry)
            path = meta.get("path") or meta.get("name")
            size = meta.get("size")
        else:
            continue

        if not path:
            continue

        rel = normalize_rel(path)

        try:
            meta["size"] = int(size) if size is not None else None
        except Exception:
            meta["size"] = None

        normalized[rel] = meta

    return normalized


def compare_source_to_archive(
    source_manifest: Dict[str, Dict[str, Any]],
    archive_entries: Dict[str, Dict[str, Any]],
    result: FidelityResult,
    require_hashes: bool = False,
) -> None:
    result.total_source_files = len(
        [e for e in source_manifest.values() if not e.get("error")]
    )
    result.total_archive_files = len(archive_entries)

    for rel, entry in source_manifest.items():
        if entry.get("error"):
            result.unreadable_source.append(rel)
            continue

        arch = archive_entries.get(rel)

        if arch is None:
            result.missing_in_archive.append(rel)
            result.ok = False
            continue

        source_size = entry.get("size")
        archive_size = arch.get("size")

        if source_size is not None and archive_size is not None:
            if source_size != archive_size:
                result.size_mismatch.append(
                    {
                        "path": rel,
                        "expected_size": source_size,
                        "archived_size": archive_size,
                    }
                )
                result.ok = False
                continue

        source_sha = entry.get("sha256")
        archive_sha = arch.get("sha256")

        if source_sha and archive_sha:
            if source_sha != archive_sha:
                result.hash_mismatch.append(rel)
                result.ok = False
            else:
                result.verified_files += 1
        elif require_hashes:
            result.warn(f"archive lacks sha256 for: {rel}")

    # Arquivos extras no archive podem ser metadados legítimos.
    # Por padrão, não falhamos; apenas registramos.
    for rel in archive_entries.keys():
        if rel not in source_manifest:
            if rel.startswith("__watermelon/") or rel.startswith("__doxoade/"):
                result.warn(f"metadata entry in archive: {rel}")
            else:
                result.extra_in_archive.append(rel)


def verify_restored_manifest(
    source_manifest: Dict[str, Dict[str, Any]],
    restore_dir,
    result: FidelityResult,
) -> None:
    base = Path(restore_dir).resolve()
    verified = 0

    for rel, entry in source_manifest.items():
        if entry.get("error"):
            continue

        try:
            target = safe_join(base, rel)
        except ValueError:
            result.path_safety_violations.append(rel)
            result.ok = False
            continue

        if not target.exists() or not target.is_file():
            result.missing_in_archive.append(rel)
            result.ok = False
            continue

        try:
            st = target.stat()

            if entry.get("size") is not None and st.st_size != entry["size"]:
                result.size_mismatch.append(
                    {
                        "path": rel,
                        "expected_size": entry["size"],
                        "restored_size": st.st_size,
                    }
                )
                result.ok = False
                continue

            if entry.get("sha256"):
                restored_sha = sha256_file(target)

                if restored_sha != entry["sha256"]:
                    result.hash_mismatch.append(rel)
                    result.ok = False
                    continue

            verified += 1

        except OSError as e:
            result.fail(f"unreadable restored file: {rel} ({type(e).__name__}: {e})")

    result.verified_files = max(result.verified_files, verified)


def verify_policy(
    expected_ext_report,
    archive_entries: Dict[str, Dict[str, Any]],
    result: FidelityResult,
) -> None:
    """
    Verifica se o modo de compressão usado parece compatível
    com a política do Extension Auditor.

    Isso depende de o archive salvar metadados como:
    - codec
    - mode
    - dict_sha256
    """
    if expected_ext_report is None:
        return

    for rel, meta in archive_entries.items():
        ext = Path(rel).suffix.lower() or ".noext"
        stats = expected_ext_report.extensions.get(ext)

        if not stats:
            continue

        expected_mode = stats.recommended_mode
        codec = meta.get("codec") or meta.get("mode")

        if codec is None:
            result.warn(f"no codec metadata for: {rel}")
            continue

        codec = str(codec).lower()

        if expected_mode == "store":
            if codec not in {"store", "copy", "none"}:
                result.policy_violations.append(
                    {
                        "path": rel,
                        "expected_mode": expected_mode,
                        "actual_codec": codec,
                    }
                )
                result.ok = False

        elif expected_mode == "zstd+dict":
            if codec != "zstd+dict":
                result.policy_violations.append(
                    {
                        "path": rel,
                        "expected_mode": expected_mode,
                        "actual_codec": codec,
                    }
                )
                result.ok = False
            elif not meta.get("dict_sha256"):
                result.policy_violations.append(
                    {
                        "path": rel,
                        "expected_mode": expected_mode,
                        "actual_codec": codec,
                        "detail": "missing dict_sha256",
                    }
                )
                result.ok = False

        elif expected_mode == "zstd":
            # zstd puro é o esperado, mas zstd+dict pode ser aceitável
            # se houver decisão explícita de ROI no futuro.
            if codec not in {"zstd", "zstd+dict"}:
                result.policy_violations.append(
                    {
                        "path": rel,
                        "expected_mode": expected_mode,
                        "actual_codec": codec,
                    }
                )
                result.ok = False


def verify_backup_fidelity_watermelon(
    backup_file,
    source_dir,
    files: Optional[List[str]] = None,
    adapter=None,
    mode: str = "full",
    expected_ext_report=None,
    restore_base=None,
) -> FidelityResult:
    """
    Auditoria principal.

    adapter precisa implementar:
      - list_entries()
      - extract_all(dest_dir)
    """
    started = time.perf_counter()

    result = FidelityResult(
        mode=mode,
        backup_file=str(backup_file),
        source_dir=str(source_dir),
        started_at=datetime.now(timezone.utc).isoformat(),
    )

    if adapter is None:
        result.fail("adapter is required")
        result.duration_sec = time.perf_counter() - started
        return result

    include_hashes = mode != "quick"

    source_manifest = build_source_manifest(
        source_dir,
        files=files,
        include_hashes=include_hashes,
    )

    try:
        raw_entries = adapter.list_entries()
    except Exception as e:
        result.fail(f"failed to list archive entries: {type(e).__name__}: {e}")
        result.duration_sec = time.perf_counter() - started
        return result

    archive_entries = normalize_archive_entries(raw_entries)

    compare_source_to_archive(
        source_manifest=source_manifest,
        archive_entries=archive_entries,
        result=result,
        require_hashes=(mode != "quick"),
    )

    if mode == "full":
        try:
            if restore_base:
                base = Path(restore_base)
                base.mkdir(parents=True, exist_ok=True)
                restore_dir = tempfile.mkdtemp(
                    prefix="watermelon_restore_",
                    dir=str(base),
                )
            else:
                restore_dir = tempfile.mkdtemp(prefix="watermelon_restore_")

            adapter.extract_all(restore_dir)

            verify_restored_manifest(
                source_manifest=source_manifest,
                restore_dir=restore_dir,
                result=result,
            )

            result.messages.append(f"restore directory: {restore_dir}")

        except Exception as e:
            result.fail(f"restore failed: {type(e).__name__}: {e}")

    if expected_ext_report is not None:
        verify_policy(
            expected_ext_report=expected_ext_report,
            archive_entries=archive_entries,
            result=result,
        )

    if result.unreadable_source:
        result.warn("unreadable source files present; fidelity may be incomplete")

    result.duration_sec = time.perf_counter() - started
    return result