# diskdiag/analysis/concentration.py
# -*- coding: utf-8 -*-
"""
Scanner de Concentrações de Arquivos (DiskDiag).
Detecta hotspots de arquivos pesados (>100MB) e enxames de arquivos médios (1-99MB)
em projetos Python identificados via venv_scanner.
"""
import os
import sys
import time
from pathlib import Path
from collections import defaultdict

# --- INJEÇÃO DE PATH ---
prj_rt = str(Path(__file__).resolve().parents[2])
if prj_rt not in sys.path:
    sys.path.insert(0, prj_rt)

from diskdiag.analysis.disk_analysis import _format_size

# --- THRESHOLDS (definidos pelo usuário) ---
HEAVY_FILE_THRESHOLD = 100 * 1024 * 1024      # >100MB = arquivo pesado
MEDIUM_FILE_MIN = 1 * 1024 * 1024             # 1MB
MEDIUM_FILE_MAX = 99 * 1024 * 1024            # 99MB
SWARM_MIN_FILES = 10                          # ≥10 arquivos médios na pasta = enxame

# Pastas a ignorar durante varredura
SKIP_DIRS = {
    "venv", ".venv", "env", ".env", "node_modules", ".git", "__pycache__",
    ".doxoade", ".vscode", ".idea", ".pytest_cache", "build", "dist",
    "$recycle.bin", "system volume information",
}


def find_project_roots(max_depth=6):
    """
    Reutiliza venv_scanner para descobrir project_roots automaticamente.
    Retorna lista de Path únicos (dedup por project_root).
    """
    from diskdiag.analysis.venv_scanner import find_venvs, DEFAULT_SCAN_ROOT
    
    venvs = find_venvs(DEFAULT_SCAN_ROOT, max_depth=max_depth)
    seen = set()
    roots = []
    for v in venvs:
        pr = v["project_root"]
        if pr not in seen:
            seen.add(pr)
            roots.append(pr)
    return roots


def scan_project(project_root):
    """
    Varre um projeto e retorna lista de hotspots detectados.
    Cada hotspot é um dict:
      {type, path, size, count, files_sample, category}
    """
    project_root = Path(project_root).resolve()
    if not project_root.exists():
        return []
    
    # Estruturas de acumulação
    folder_medium_files = defaultdict(list)   # pasta → [(path, size), ...]
    heavy_files = []                          # [(path, size), ...]
    
    stack = [project_root]
    while stack:
        curr = stack.pop()
        try:
            with os.scandir(curr) as it:
                for ent in it:
                    try:
                        if ent.is_dir(follow_symlinks=False):
                            if ent.name.lower() not in SKIP_DIRS:
                                stack.append(Path(ent.path))
                        elif ent.is_file(follow_symlinks=False):
                            sz = ent.stat().st_size
                            pth = ent.path
                            
                            if sz >= HEAVY_FILE_THRESHOLD:
                                heavy_files.append((pth, sz))
                            elif MEDIUM_FILE_MIN <= sz < MEDIUM_FILE_MAX:
                                folder_medium_files[str(curr)].append((pth, sz))
                    except (OSError, PermissionError):
                        continue
        except (OSError, PermissionError):
            continue
    
    # Monta lista de hotspots
    hotspots = []
    
    # 1. Arquivos pesados isolados
    for pth, sz in heavy_files:
        hotspots.append({
            "type": "heavy",
            "path": pth,
            "size": sz,
            "count": 1,
            "files_sample": [Path(pth).name],
            "category": "pesado-isolado",
            "project": project_root.name,
        })
    
    # 2. Enxames de arquivos médios (≥10 arquivos 1-99MB na mesma pasta)
    for folder, files in folder_medium_files.items():
        if len(files) >= SWARM_MIN_FILES:
            total_sz = sum(sz for _, sz in files)
            sample = [Path(p).name for p, _ in files[:5]]
            hotspots.append({
                "type": "swarm",
                "path": folder,
                "size": total_sz,
                "count": len(files),
                "files_sample": sample,
                "category": "enxame-medio",
                "project": project_root.name,
            })
    
    return hotspots


def run_concentration_analysis(max_depth=6, show_progress=True):
    """
    Orquestrador principal: descobre projetos, varre, ranqueia hotspots.
    Retorna lista de hotspots ordenados por tamanho (maior primeiro).
    """
    if show_progress:
        print("[CONCENTRATION] Descobrindo projetos via venv_scanner...")
    
    t0 = time.perf_counter()
    roots = find_project_roots(max_depth=max_depth)
    
    if not roots:
        if show_progress:
            print("[INFO] Nenhum projeto encontrado.")
        return []
    
    if show_progress:
        print(f"[CONCENTRATION] {len(roots)} projeto(s) encontrado(s). Escaneando...")
    
    all_hotspots = []
    total = len(roots)
    
    for idx, root in enumerate(roots, 1):
        if show_progress:
            elapsed = time.perf_counter() - t0
            pct = int((idx / total) * 100)
            bar_w = 25
            filled = int((bar_w * idx) // total)
            bar = "█" * filled + "░" * (bar_w - filled)
            sys.stdout.write(
                f"\r[SCAN] [{bar}] {pct:3d}% ({idx}/{total}) "
                f"| {root.name:<30} | {elapsed:5.1f}s"
            )
            sys.stdout.flush()
        
        try:
            hotspots = scan_project(root)
            all_hotspots.extend(hotspots)
        except Exception as e:
            if show_progress:
                sys.stdout.write(f"\n[WARN] Falha em {root.name}: {e}\n")
    
    if show_progress:
        sys.stdout.write("\r" + " " * 120 + "\r")
        print(f"[OK] Análise concluída: {len(all_hotspots)} hotspot(s) em {time.perf_counter() - t0:.1f}s.")
    
    # Ordena por tamanho (maior primeiro)
    all_hotspots.sort(key=lambda x: x["size"], reverse=True)
    return all_hotspots


def render_report(hotspots, limit=20):
    """
    Renderiza relatório colorido no terminal.
    """
    from utils.doxcolors import Fore, Style
    
    if not hotspots:
        print(f"\n{Fore.GREEN}✔ Nenhuma concentração crítica encontrada.{Style.RESET_ALL}")
        return
    
    # Sumário
    total_size = sum(h["size"] for h in hotspots)
    heavy_count = sum(1 for h in hotspots if h["type"] == "heavy")
    swarm_count = sum(1 for h in hotspots if h["type"] == "swarm")
    
    print("\n" + "=" * 90)
    print(f"{Fore.CYAN}{Style.BRIGHT}{'RELATÓRIO DE CONCENTRAÇÕES DE ARQUIVOS':^90}{Style.RESET_ALL}")
    print("=" * 90)
    print(f"  {Fore.WHITE}Total de hotspots : {Style.RESET_ALL}{len(hotspots)}")
    print(f"  {Fore.WHITE}Arquivos pesados  : {Style.RESET_ALL}{heavy_count} (>{HEAVY_FILE_THRESHOLD // (1024*1024)}MB)")
    print(f"  {Fore.WHITE}Enxames médios    : {Style.RESET_ALL}{swarm_count} (≥{SWARM_MIN_FILES} arquivos 1-99MB)")
    print(f"  {Fore.WHITE}Espaço total      : {Style.RESET_ALL}{Fore.YELLOW}{_format_size(total_size)}{Style.RESET_ALL}")
    print("=" * 90)
    
    # Top N
    shown = hotspots[:limit]
    print(f"\n{Fore.CYAN}{Style.BRIGHT}  TOP {len(shown)} HOTSPOTS (ranqueados por impacto){Style.RESET_ALL}")
    print(f"  {'#':<3} | {'TIPO':<14} | {'TAMANHO':>10} | {'QTD':>4} | {'PROJETO':<20} | {'LOCAL'}")
    print("  " + "-" * 86)
    
    for i, h in enumerate(shown, 1):
        if h["type"] == "heavy":
            tipo = f"{Fore.RED}PESADO{Style.RESET_ALL}"
            loc = Path(h["path"]).name
        else:
            tipo = f"{Fore.YELLOW}ENXAME{Style.RESET_ALL}"
            loc = Path(h["path"]).name + f" ({h['count']} arquivos)"
        
        proj = h["project"][:20]
        print(f"  {i:<3} | {tipo:<23} | {_format_size(h['size']):>10} | {h['count']:>4} | {proj:<20} | {loc}")
    
    # Amostra de arquivos do enxame (primeiros 3 enxames)
    swarm_shown = [h for h in shown if h["type"] == "swarm"][:3]
    if swarm_shown:
        print(f"\n{Fore.CYAN}{Style.BRIGHT}  AMOSTRA DE ENXAMES (primeiros arquivos de cada){Style.RESET_ALL}")
        for h in swarm_shown:
            print(f"\n  {Fore.YELLOW}▶ {Path(h['path']).name}{Style.RESET_ALL} ({h['count']} arquivos, {_format_size(h['size'])})")
            for f in h["files_sample"]:
                print(f"      • {f}")
    
    print("\n" + "=" * 90)
    print(f"{Fore.DIM}  DICA: Arquivos pesados são candidatos a compressão/arquivamento.")
    print(f"  DICA: Enxames médios geralmente são relatórios acumulados - considere rotação.{Style.RESET_ALL}")
    print("=" * 90)


# ==============================================================================
# AUTO-TESTE / VERIFICAÇÃO DIRETA (ProDeNov 3.1.9)
# ==============================================================================
if __name__ == "__main__":
    import tempfile
    import shutil
    
    print("=" * 70)
    print("[TESTE] Iniciando Auto-Teste do Concentration Scanner...")
    print("=" * 70)
    
    # 1. Teste de Detecção de Arquivo Pesado
    print("\n[TESTE 1] Detecção de Arquivo Pesado (>100MB)...")
    try:
        with tempfile.TemporaryDirectory() as tmpdir:
            proj = Path(tmpdir) / "proj"
            proj.mkdir()
            
            # Cria arquivo pesado (101MB)
            heavy_file = proj / "big_data.bin"
            with open(heavy_file, "wb") as f:
                f.write(b"\x00" * (101 * 1024 * 1024))
            
            hotspots = scan_project(proj)
            assert len(hotspots) == 1, f"[ER] Esperava 1 hotspot, encontrados {len(hotspots)}"
            assert hotspots[0]["type"] == "heavy", f"[ER] Tipo deveria ser 'heavy': {hotspots[0]['type']}"
            assert hotspots[0]["size"] >= HEAVY_FILE_THRESHOLD, "[ER] Tamanho abaixo do threshold"
            
            print(f"[OK] Teste 1 passou: Arquivo pesado detectado ({_format_size(hotspots[0]['size'])}).")
    except Exception as e:
        print(f"[FALHA] Teste 1 falhou: {e}")
    
    # 2. Teste de Detecção de Enxame
    print("\n[TESTE 2] Detecção de Enxame de Arquivos Médios...")
    try:
        with tempfile.TemporaryDirectory() as tmpdir:
            proj = Path(tmpdir) / "proj"
            reports_dir = proj / "reports"
            reports_dir.mkdir(parents=True)
            
            # Cria 12 arquivos de 5MB cada (enxame)
            for i in range(12):
                f = reports_dir / f"report_{i:03d}.dat"
                with open(f, "wb") as fp:
                    fp.write(b"\x00" * (5 * 1024 * 1024))
            
            hotspots = scan_project(proj)
            assert len(hotspots) == 1, f"[ER] Esperava 1 hotspot, encontrados {len(hotspots)}"
            assert hotspots[0]["type"] == "swarm", f"[ER] Tipo deveria ser 'swarm': {hotspots[0]['type']}"
            assert hotspots[0]["count"] == 12, f"[ER] Count deveria ser 12: {hotspots[0]['count']}"
            
            print(f"[OK] Teste 2 passou: Enxame detectado ({hotspots[0]['count']} arquivos, {_format_size(hotspots[0]['size'])}).")
    except Exception as e:
        print(f"[FALHA] Teste 2 falhou: {e}")
    
    # 3. Teste de Ignorar Diretórios
    print("\n[TESTE 3] Ignorar Diretórios (venv, .git, __pycache__)...")
    try:
        with tempfile.TemporaryDirectory() as tmpdir:
            proj = Path(tmpdir) / "proj"
            proj.mkdir()
            
            # Cria venv com arquivo pesado (deveria ser ignorado)
            venv_dir = proj / "venv" / "Lib"
            venv_dir.mkdir(parents=True)
            with open(venv_dir / "big.bin", "wb") as f:
                f.write(b"\x00" * (150 * 1024 * 1024))
            
            # Cria .git com arquivo pesado (deveria ser ignorado)
            git_dir = proj / ".git" / "objects"
            git_dir.mkdir(parents=True)
            with open(git_dir / "pack.bin", "wb") as f:
                f.write(b"\x00" * (200 * 1024 * 1024))
            
            hotspots = scan_project(proj)
            assert len(hotspots) == 0, f"[ER] Deveria ignorar venv/.git, encontrados {len(hotspots)} hotspots"
            
            print(f"[OK] Teste 3 passou: Diretórios ignorados corretamente.")
    except Exception as e:
        print(f"[FALHA] Teste 3 falhou: {e}")
    
    # 4. Teste de Não-Detecção (abaixo do threshold)
    print("\n[TESTE 4] Não-Detecção (arquivos abaixo do threshold)...")
    try:
        with tempfile.TemporaryDirectory() as tmpdir:
            proj = Path(tmpdir) / "proj"
            proj.mkdir()
            
            # 5 arquivos de 50MB cada (abaixo do SWARM_MIN_FILES=10)
            for i in range(5):
                f = proj / f"medium_{i}.dat"
                with open(f, "wb") as fp:
                    fp.write(b"\x00" * (50 * 1024 * 1024))
            
            hotspots = scan_project(proj)
            assert len(hotspots) == 0, f"[ER] 5 arquivos não deveriam formar enxame, encontrados {len(hotspots)}"
            
            print(f"[OK] Teste 4 passou: Abaixo do threshold não dispara alerta.")
    except Exception as e:
        print(f"[FALHA] Teste 4 falhou: {e}")
    
    # 5. Teste de Misto (pesado + enxame no mesmo projeto)
    print("\n[TESTE 5] Projeto Misto (pesado + enxame)...")
    try:
        with tempfile.TemporaryDirectory() as tmpdir:
            proj = Path(tmpdir) / "proj"
            reports = proj / "reports"
            reports.mkdir(parents=True)
            
            # 1 arquivo pesado
            with open(proj / "database.dump", "wb") as f:
                f.write(b"\x00" * (150 * 1024 * 1024))
            
            # 15 arquivos médios (enxame)
            for i in range(15):
                with open(reports / f"report_{i:03d}.dat", "wb") as f:
                    f.write(b"\x00" * (10 * 1024 * 1024))
            
            hotspots = scan_project(proj)
            assert len(hotspots) == 2, f"[ER] Esperava 2 hotspots, encontrados {len(hotspots)}"
            
            types = {h["type"] for h in hotspots}
            assert types == {"heavy", "swarm"}, f"[ER] Tipos esperados {{heavy, swarm}}, obtido {types}"
            
            print(f"[OK] Teste 5 passou: Projeto misto detectado ({len(hotspots)} hotspots).")
    except Exception as e:
        print(f"[FALHA] Teste 5 falhou: {e}")
    
    # 6. Teste de Renderização de Relatório
    print("\n[TESTE 6] Renderização de Relatório...")
    try:
        hotspots = [
            {"type": "heavy", "path": "/fake/big.bin", "size": 150 * 1024 * 1024,
             "count": 1, "files_sample": ["big.bin"], "category": "pesado-isolado", "project": "ProjA"},
            {"type": "swarm", "path": "/fake/reports", "size": 50 * 1024 * 1024,
             "count": 12, "files_sample": ["r1.dat", "r2.dat"], "category": "enxame-medio", "project": "ProjA"},
        ]
        render_report(hotspots, limit=5)
        print(f"[OK] Teste 6 passou: Relatório renderizado sem erros.")
    except Exception as e:
        print(f"[FALHA] Teste 6 falhou: {e}")
    
    # 7. Teste Real (Documents)
    print("\n[TESTE 7] Scan Real em Documents (pode demorar)...")
    try:
        hotspots = run_concentration_analysis(max_depth=6, show_progress=True)
        print(f"\n[INFO] {len(hotspots)} hotspot(s) encontrado(s) em Documents.")
        if hotspots:
            render_report(hotspots, limit=10)
        print(f"[OK] Teste 7 passou: Scan real executado.")
    except Exception as e:
        print(f"[FALHA] Teste 7 falhou: {e}")
    
    print("\n" + "=" * 70)
    print("[TESTE] Auto-Teste do Concentration Scanner concluído.")
    print("=" * 70)
