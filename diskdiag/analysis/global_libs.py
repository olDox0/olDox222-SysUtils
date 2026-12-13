# diskdiag/analysis/global_libs.py
# -*- coding: utf-8 -*-
"""
Analisador de Libs Globais Python (DiskDiag).
Inventaria site-packages global, identifica libs pesadas, duplicatas e
faz cross-analysis com projetos para avaliar viabilidade de libs compartilhadas.
"""
import os
import sys
import re
import time
from pathlib import Path
from collections import defaultdict

# --- INJEÇÃO DE PATH ---
prj_rt = str(Path(__file__).resolve().parents[2])
if prj_rt not in sys.path:
    sys.path.insert(0, prj_rt)

from diskdiag.analysis.disk_analysis import _format_size

# --- CONSTANTES ---
DIST_INFO_SUFFIX = ".dist-info"
EGG_INFO_SUFFIX = ".egg-info"
HEAVY_LIB_THRESHOLD = 10 * 1024 * 1024  # >10MB = lib pesada


def get_global_site_packages():
    """
    Retorna path do site-packages global (sys.base_prefix).
    """
    if os.name == "nt":
        return Path(sys.base_prefix) / "Lib" / "site-packages"
    else:
        lib_dir = Path(sys.base_prefix) / "lib"
        py_dirs = list(lib_dir.glob("python*"))
        if py_dirs:
            return py_dirs[0] / "site-packages"
    return None


def scan_global_libs():
    """
    Escaneia site-packages global e retorna lista de libs com tamanho.
    Retorna: [(nome, versao, tamanho_bytes, path_abs), ...]
    """
    sp = get_global_site_packages()
    if not sp or not sp.exists():
        return []
    
    libs = []
    try:
        for ent in sp.iterdir():
            if not ent.is_dir():
                continue
            nm = ent.name
            if nm.endswith(DIST_INFO_SUFFIX) or nm.endswith(EGG_INFO_SUFFIX):
                # Parse nome-versão
                base_name = nm.replace(DIST_INFO_SUFFIX, "").replace(EGG_INFO_SUFFIX, "")
                match = re.match(r'^([a-zA-Z0-9_-]+)-(\d+\..*)$', base_name)
                if match:
                    lib_name = match.group(1)
                    lib_ver = match.group(2)
                else:
                    parts = base_name.rsplit("-", 1)
                    if len(parts) == 2 and parts[1][0].isdigit():
                        lib_name = parts[0]
                        lib_ver = parts[1]
                    else:
                        lib_name = base_name
                        lib_ver = "?"
                
                # Calcula tamanho
                total_size = 0
                try:
                    for f in ent.rglob("*"):
                        try:
                            if f.is_file():
                                total_size += f.stat().st_size
                        except Exception:
                            pass
                except Exception:
                    pass
                
                # Soma pasta da lib (se existir)
                for candidate in [lib_name, lib_name.replace("-", "_")]:
                    lib_dir = sp / candidate
                    if lib_dir.exists() and lib_dir.is_dir():
                        try:
                            for f in lib_dir.rglob("*"):
                                try:
                                    if f.is_file():
                                        total_size += f.stat().st_size
                                except Exception:
                                    pass
                        except Exception:
                            pass
                        break
                
                libs.append((lib_name, lib_ver, total_size, str(ent)))
    except Exception:
        pass
    
    # Ordena por tamanho (maior primeiro)
    libs.sort(key=lambda x: x[2], reverse=True)
    return libs


def find_duplicate_libs(venv_results):
    """
    Identifica libs instaladas em múltiplos venvs (duplicatas).
    Retorna: {lib_name: [(project_name, version, size), ...]}
    """
    lib_usage = defaultdict(list)
    
    for venv in venv_results:
        proj_name = venv["project_name"]
        for lib_name, (ver, size, _) in venv["libs"].items():
            lib_usage[lib_name].append((proj_name, ver, size))
    
    # Filtra apenas libs presentes em >1 projeto
    duplicates = {k: v for k, v in lib_usage.items() if len(v) > 1}
    return duplicates


def cross_analyze_global_vs_projects(global_libs, venv_results):
    """
    Cruza libs globais com libs dos projetos para identificar:
    - Libs globais que poderiam ser compartilhadas (usadas em >2 projetos)
    - Libs globais que não são usadas em nenhum projeto (candidatas a remoção)
    Retorna dict com análise.
    """
    # Coleta todas as libs dos projetos
    project_libs = defaultdict(set)
    for venv in venv_results:
        proj_name = venv["project_name"]
        for lib_name in venv["libs"].keys():
            project_libs[lib_name].add(proj_name)
    
    # Classifica libs globais
    shared_candidates = []  # Libs globais usadas em >2 projetos
    unused_globals = []     # Libs globais não usadas em nenhum projeto
    used_globals = []       # Libs globais usadas em 1-2 projetos
    
    for lib_name, ver, size, path in global_libs:
        projects_using = project_libs.get(lib_name, set())
        
        if len(projects_using) == 0:
            unused_globals.append((lib_name, ver, size, path))
        elif len(projects_using) >= 3:
            shared_candidates.append((lib_name, ver, size, path, list(projects_using)))
        else:
            used_globals.append((lib_name, ver, size, path, list(projects_using)))
    
    return {
        "shared_candidates": shared_candidates,
        "unused_globals": unused_globals,
        "used_globals": used_globals,
    }


def render_global_report(global_libs, duplicates, cross_analysis, limit=20):
    """
    Renderiza relatório colorido no terminal.
    """
    from utils.doxcolors import Fore, Style
    
    print("\n" + "=" * 90)
    print(f"{Fore.CYAN}{Style.BRIGHT}{'ANÁLISE DE LIBS GLOBAIS PYTHON':^90}{Style.RESET_ALL}")
    print("=" * 90)
    
    # 1. Top libs globais por tamanho
    total_size = sum(lib[2] for lib in global_libs)
    heavy_count = sum(1 for lib in global_libs if lib[2] >= HEAVY_LIB_THRESHOLD)
    
    print(f"\n{Fore.CYAN}{Style.BRIGHT}  INVENTÁRIO GLOBAL{Style.RESET_ALL}")
    print(f"  {Fore.WHITE}Total de libs     : {Style.RESET_ALL}{len(global_libs)}")
    print(f"  {Fore.WHITE}Libs pesadas      : {Style.RESET_ALL}{heavy_count} (>{HEAVY_LIB_THRESHOLD // (1024*1024)}MB)")
    print(f"  {Fore.WHITE}Espaço total      : {Style.RESET_ALL}{Fore.YELLOW}{_format_size(total_size)}{Style.RESET_ALL}")
    
    print(f"\n{Fore.CYAN}{Style.BRIGHT}  TOP {min(limit, len(global_libs))} LIBS GLOBAIS (por tamanho){Style.RESET_ALL}")
    print(f"  {'#':<3} | {'LIB':<30} | {'VERSÃO':<15} | {'TAMANHO':>10}")
    print("  " + "-" * 65)
    
    for i, (name, ver, size, _) in enumerate(global_libs[:limit], 1):
        size_str = _format_size(size)
        color = Fore.RED if size >= HEAVY_LIB_THRESHOLD else Fore.WHITE
        print(f"  {i:<3} | {name:<30} | {ver:<15} | {color}{size_str:>10}{Style.RESET_ALL}")
    
    # 2. Duplicatas entre projetos
    if duplicates:
        print(f"\n{Fore.CYAN}{Style.BRIGHT}  DUPLICATAS ENTRE PROJETOS ({len(duplicates)} libs){Style.RESET_ALL}")
        print(f"  {Fore.DIM}Libs instaladas em múltiplos venvs - candidatas a globalização{Style.RESET_ALL}")
        print(f"  {'LIB':<30} | {'PROJETOS':>8} | {'EXEMPLOS'}")
        print("  " + "-" * 85)
        
        for lib_name, usages in sorted(duplicates.items(), key=lambda x: len(x[1]), reverse=True)[:10]:
            proj_count = len(usages)
            proj_examples = ", ".join([u[0] for u in usages[:3]])
            if len(usages) > 3:
                proj_examples += f" (+{len(usages)-3})"
            print(f"  {lib_name:<30} | {proj_count:>8} | {proj_examples}")
    
    # 3. Cross-analysis
    shared = cross_analysis["shared_candidates"]
    unused = cross_analysis["unused_globals"]
    
    if shared:
        print(f"\n{Fore.GREEN}{Style.BRIGHT}  CANDIDATAS A GLOBALIZAÇÃO ({len(shared)} libs){Style.RESET_ALL}")
        print(f"  {Fore.DIM}Libs globais usadas em ≥3 projetos - vale manter global{Style.RESET_ALL}")
        print(f"  {'LIB':<30} | {'PROJETOS':>8} | {'TAMANHO':>10}")
        print("  " + "-" * 55)
        
        for name, ver, size, _, projects in shared[:10]:
            proj_str = ", ".join(projects[:3])
            if len(projects) > 3:
                proj_str += f" (+{len(projects)-3})"
            print(f"  {name:<30} | {len(projects):>8} | {_format_size(size):>10}")
            print(f"  {Fore.DIM}    └─ {proj_str}{Style.RESET_ALL}")
    
    if unused:
        print(f"\n{Fore.YELLOW}{Style.BRIGHT}  LIBS GLOBAIS ÓRFÃS ({len(unused)} libs){Style.RESET_ALL}")
        print(f"  {Fore.DIM}Libs globais não usadas em nenhum projeto - candidatas a remoção{Style.RESET_ALL}")
        print(f"  {'LIB':<30} | {'TAMANHO':>10}")
        print("  " + "-" * 45)
        
        for name, ver, size, _ in unused[:10]:
            print(f"  {name:<30} | {_format_size(size):>10}")
    
    print("\n" + "=" * 90)
    print(f"{Fore.DIM}  DICA: Libs duplicadas em >3 projetos → considere manter apenas no global.")
    print(f"  DICA: Libs globais órfãs → avalie desinstalar com 'pip uninstall'.{Style.RESET_ALL}")
    print("=" * 90)


def run_global_analysis(venv_results=None, show_progress=True):
    """
    Orquestrador principal: escaneia global, cruza com projetos, renderiza relatório.
    """
    if show_progress:
        print("[GLOBAL] Escaneando libs globais Python...")
    
    t0 = time.perf_counter()
    global_libs = scan_global_libs()
    
    if not global_libs:
        if show_progress:
            print("[INFO] Nenhuma lib global encontrada.")
        return
    
    if show_progress:
        print(f"[GLOBAL] {len(global_libs)} lib(s) global(is) encontrada(s).")
    
    # Se não passou venv_results, pula cross-analysis
    if venv_results is None:
        duplicates = {}
        cross_analysis = {
            "shared_candidates": [],
            "unused_globals": global_libs,
            "used_globals": [],
        }
    else:
        if show_progress:
            print("[GLOBAL] Analisando duplicatas entre projetos...")
        duplicates = find_duplicate_libs(venv_results)
        
        if show_progress:
            print("[GLOBAL] Fazendo cross-analysis global vs projetos...")
        cross_analysis = cross_analyze_global_vs_projects(global_libs, venv_results)
    
    if show_progress:
        print(f"[OK] Análise concluída em {time.perf_counter() - t0:.1f}s.")
    
    render_global_report(global_libs, duplicates, cross_analysis)


# ==============================================================================
# AUTO-TESTE / VERIFICAÇÃO DIRETA (ProDeNov 3.1.9)
# ==============================================================================
if __name__ == "__main__":
    print("=" * 70)
    print("[TESTE] Iniciando Auto-Teste do Global Libs Analyzer...")
    print("=" * 70)
    
    # 1. Teste de Detecção de Site-Packages Global
    print("\n[TESTE 1] Detecção de Site-Packages Global...")
    try:
        sp = get_global_site_packages()
        assert sp is not None, "[ER] Site-packages global não encontrado."
        assert sp.exists(), f"[ER] Site-packages não existe: {sp}"
        print(f"[OK] Teste 1 passou: Site-packages global em {sp}.")
    except Exception as e:
        print(f"[FALHA] Teste 1 falhou: {e}")
    
    # 2. Teste de Scan de Libs Globais
    print("\n[TESTE 2] Scan de Libs Globais...")
    try:
        libs = scan_global_libs()
        assert len(libs) > 0, "[ER] Nenhuma lib global encontrada."
        
        # Verifica estrutura
        name, ver, size, path = libs[0]
        assert isinstance(name, str), "[ER] Nome deveria ser string."
        assert isinstance(ver, str), "[ER] Versão deveria ser string."
        assert isinstance(size, int), "[ER] Tamanho deveria ser int."
        
        print(f"[OK] Teste 2 passou: {len(libs)} libs globais detectadas.")
        print(f"     Top 3: {', '.join([f'{l[0]} ({_format_size(l[2])})' for l in libs[:3]])}")
    except Exception as e:
        print(f"[FALHA] Teste 2 falhou: {e}")
    
    # 3. Teste de Identificação de Libs Pesadas
    print("\n[TESTE 3] Identificação de Libs Pesadas (>10MB)...")
    try:
        libs = scan_global_libs()
        heavy = [l for l in libs if l[2] >= HEAVY_LIB_THRESHOLD]
        
        print(f"[INFO] {len(heavy)} lib(s) pesada(s) encontrada(s):")
        for name, ver, size, _ in heavy[:5]:
            print(f"  {_format_size(size):>10} | {name} {ver}")
        
        print(f"[OK] Teste 3 passou: {len(heavy)} libs pesadas identificadas.")
    except Exception as e:
        print(f"[FALHA] Teste 3 falhou: {e}")
    
    # 4. Teste de Detecção de Duplicatas (mock)
    print("\n[TESTE 4] Detecção de Duplicatas entre Projetos...")
    try:
        # Mock de venv_results
        mock_venvs = [
            {
                "project_name": "ProjA",
                "libs": {
                    "click": ("8.0.0", 1024, "/fake"),
                    "numpy": ("1.24.0", 50 * 1024 * 1024, "/fake"),
                }
            },
            {
                "project_name": "ProjB",
                "libs": {
                    "click": ("8.1.0", 1024, "/fake"),
                    "requests": ("2.28.0", 2048, "/fake"),
                }
            },
            {
                "project_name": "ProjC",
                "libs": {
                    "click": ("8.2.0", 1024, "/fake"),
                    "flask": ("2.3.0", 4096, "/fake"),
                }
            },
        ]
        
        duplicates = find_duplicate_libs(mock_venvs)
        assert "click" in duplicates, "[ER] click deveria estar em duplicatas."
        assert len(duplicates["click"]) == 3, f"[ER] click deveria estar em 3 projetos, encontrado em {len(duplicates['click'])}."
        
        print(f"[OK] Teste 4 passou: {len(duplicates)} lib(s) duplicada(s) detectada(s).")
    except Exception as e:
        print(f"[FALHA] Teste 4 falhou: {e}")
    
    # 5. Teste de Cross-Analysis
    print("\n[TESTE 5] Cross-Analysis Global vs Projetos...")
    try:
        # Mock de global_libs
        mock_global = [
            ("click", "8.3.0", 1024, "/fake"),
            ("numpy", "1.25.0", 60 * 1024 * 1024, "/fake"),
            ("orphan_lib", "1.0.0", 2048, "/fake"),
        ]
        
        mock_venvs = [
            {
                "project_name": "ProjA",
                "libs": {"click": ("8.0.0", 1024, "/fake"), "numpy": ("1.24.0", 50 * 1024 * 1024, "/fake")}
            },
            {
                "project_name": "ProjB",
                "libs": {"click": ("8.1.0", 1024, "/fake")}
            },
            {
                "project_name": "ProjC",
                "libs": {"click": ("8.2.0", 1024, "/fake")}
            },
        ]
        
        cross = cross_analyze_global_vs_projects(mock_global, mock_venvs)
        
        # click é usada em 3 projetos → shared_candidate
        shared_names = [lib[0] for lib in cross["shared_candidates"]]
        assert "click" in shared_names, f"[ER] click deveria ser shared_candidate. Found: {shared_names}"
        
        # orphan_lib não é usada em nenhum projeto → unused_global
        unused_names = [lib[0] for lib in cross["unused_globals"]]
        assert "orphan_lib" in unused_names, f"[ER] orphan_lib deveria ser unused_global. Found: {unused_names}"
        
        print(f"[OK] Teste 5 passou: Cross-analysis funcional.")
        print(f"     Shared: {len(cross['shared_candidates'])}, Unused: {len(cross['unused_globals'])}")
    except Exception as e:
        print(f"[FALHA] Teste 5 falhou: {e}")
    
    # 6. Teste de Renderização de Relatório
    print("\n[TESTE 6] Renderização de Relatório...")
    try:
        mock_global = [
            ("numpy", "1.25.0", 60 * 1024 * 1024, "/fake"),
            ("click", "8.3.0", 1024, "/fake"),
            ("requests", "2.31.0", 2048, "/fake"),
        ]
        mock_duplicates = {"click": [("ProjA", "8.0", 1024), ("ProjB", "8.1", 1024)]}
        mock_cross = {
            "shared_candidates": [("click", "8.3.0", 1024, "/fake", ["ProjA", "ProjB", "ProjC"])],
            "unused_globals": [("orphan", "1.0", 512, "/fake")],
            "used_globals": [],
        }
        
        render_global_report(mock_global, mock_duplicates, mock_cross, limit=5)
        print(f"[OK] Teste 6 passou: Relatório renderizado sem erros.")
    except Exception as e:
        print(f"[FALHA] Teste 6 falhou: {e}")
    
    # 7. Teste Real (Ambiente Atual)
    print("\n[TESTE 7] Análise Real do Ambiente Atual...")
    try:
        run_global_analysis(venv_results=None, show_progress=True)
        print(f"[OK] Teste 7 passou: Análise real executada.")
    except Exception as e:
        print(f"[FALHA] Teste 7 falhou: {e}")
    
    print("\n" + "=" * 70)
    print("[TESTE] Auto-Teste do Global Libs Analyzer concluído.")
    print("=" * 70)
