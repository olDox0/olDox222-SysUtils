# diskdiag/analysis/venv_scanner.py
# -*- coding: utf-8 -*-
"""
Scanner de Ambientes Virtuais Python (Venvs).
Detecta venvs em árvores de projetos, calcula tamanho, idade e inventário de libs.
Usado pelo 'sysutils disk auto' para identificar venvs órfãos/inchados.
"""
import os
import sys
import time
import re
from pathlib import Path
from datetime import datetime, timedelta

# --- INJEÇÃO DE PATH ---
prj_rt = str(Path(__file__).resolve().parents[2])
if prj_rt not in sys.path:
    sys.path.insert(0, prj_rt)

from diskdiag.analysis.disk_analysis import _format_size

# --- CONSTANTES ---
VENV_DIR_NAMES = {"venv", ".venv", "env", ".env", "virtualenv", "venv3", "venv312"}
VENV_MARKER_FILES = {"pyvenv.cfg", "Scripts/python.exe", "bin/python", "bin/python3"}
SITE_PKG_SUBDIR = "Lib/site-packages" if os.name == "nt" else "lib"
DIST_INFO_SUFFIX = ".dist-info"
EGG_INFO_SUFFIX = ".egg-info"

# Raiz padrão de varredura (Documents do usuário)
DEFAULT_SCAN_ROOT = Path.home() / "Documents"


def find_venvs(root_path, max_depth=8):
    """
    Varre root_path em busca de diretórios que parecem ser venvs Python.
    Retorna lista de dicts: {path, project_root, marker, depth}
    max_depth: limite de profundidade para evitar varredura infinita.
    """
    root_path = Path(root_path).resolve()
    if not root_path.exists():
        return []
    
    results = []
    stack = [(root_path, 0)]
    
    # Pastas a pular (não são projetos)
    skip_dirs = {"$RECYCLE.BIN", "System Volume Information", "node_modules",
                 ".git", "__pycache__", ".doxoade", ".vscode", ".idea"}
    
    while stack:
        curr, depth = stack.pop()
        if depth > max_depth:
            continue
        
        try:
            with os.scandir(curr) as it:
                for ent in it:
                    if not ent.is_dir(follow_symlinks=False):
                        continue
                    
                    nm = ent.name
                    if nm in skip_dirs or nm.startswith("$"):
                        continue
                    
                    # Detecta venv por nome OU por marker
                    if nm in VENV_DIR_NAMES:
                        venv_pth = Path(ent.path)
                        if _is_real_venv(venv_pth):
                            results.append({
                                "path": venv_pth,
                                "project_root": curr,
                                "marker": _detect_venv_type(venv_pth),
                                "depth": depth,
                            })
                            continue  # Não entra dentro do venv
                    
                    stack.append((Path(ent.path), depth + 1))
        except PermissionError:
            continue
    
    return results


def _is_real_venv(venv_path):
    """Verifica se o diretório é realmente um venv (tem pyvenv.cfg ou Scripts/python)."""
    for marker in VENV_MARKER_FILES:
        if (venv_path / marker).exists():
            return True
    return False


def _detect_venv_type(venv_path):
    """Detecta o tipo de venv: venv, virtualenv, conda, etc."""
    cfg = venv_path / "pyvenv.cfg"
    if cfg.exists():
        try:
            txt = cfg.read_text(encoding="utf-8", errors="ignore").lower()
            if "conda" in txt: return "conda"
            if "virtualenv" in txt: return "virtualenv"
            return "venv"
        except Exception:
            return "venv"
    if (venv_path / "conda-meta").exists():
        return "conda"
    return "unknown"


def get_venv_size(venv_path):
    """Calcula tamanho total do venv em bytes (incluindo DLLs soltas)."""
    total = 0
    venv_path = Path(venv_path)
    
    if not venv_path.exists():
        return 0
    
    try:
        # Usa os.walk() em vez de rglob() para melhor performance e confiabilidade
        for root, dirs, files in os.walk(str(venv_path)):
            # Pula diretórios problemáticos
            dirs[:] = [d for d in dirs if d not in {'.git', '__pycache__', '.pytest_cache'}]
            
            for filename in files:
                filepath = os.path.join(root, filename)
                try:
                    if os.path.isfile(filepath) and not os.path.islink(filepath):
                        total += os.path.getsize(filepath)
                except (OSError, PermissionError):
                    continue
    except Exception:
        pass
    
    return total


def get_venv_age(venv_path):
    """Retorna (datetime_criacao, dias_desde_criacao) baseado no pyvenv.cfg ou mtime do dir."""
    cfg = venv_path / "pyvenv.cfg"
    try:
        if cfg.exists():
            mtime = cfg.stat().st_mtime
        else:
            mtime = venv_path.stat().st_mtime
        dt = datetime.fromtimestamp(mtime)
        days = (datetime.now() - dt).days
        return dt, days
    except Exception:
        return None, -1


def parse_requirements(project_root):
    """
    Lê requirements.txt do projeto.
    Retorna dict: {nome_lower: versao} ou None se não existir.
    """
    req_file = Path(project_root) / "requirements.txt"
    if not req_file.exists():
        return None
    
    deps = {}
    try:
        for line in req_file.read_text(encoding="utf-8", errors="ignore").splitlines():
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if "#" in line:
                line = line.split("#")[0].strip()
            for sep in ("==", ">=", "<=", "~=", ">", "<"):
                if sep in line:
                    nm, ver = line.split(sep, 1)
                    deps[nm.strip().lower()] = ver.strip()
                    break
            else:
                deps[line.lower()] = "*"
    except Exception:
        return None
    
    return deps


def parse_pyproject_toml(project_root):
    """
    Lê pyproject.toml do projeto (PEP 621).
    Retorna dict: {nome_lower: versao} ou None se não existir.
    """
    toml_file = Path(project_root) / "pyproject.toml"
    if not toml_file.exists():
        return None
    
    deps = {}
    try:
        import toml
        data = toml.load(toml_file)
        
        proj_deps = data.get("project", {}).get("dependencies", [])
        for dep in proj_deps:
            for sep in (">=", "<=", "==", "~=", ">", "<"):
                if sep in dep:
                    nm, ver = dep.split(sep, 1)
                    if ";" in ver:
                        ver = ver.split(";")[0].strip()
                    deps[nm.strip().lower()] = ver.strip()
                    break
            else:
                if dep.strip():
                    deps[dep.strip().lower()] = "*"
        
        opt_deps = data.get("project", {}).get("optional-dependencies", {})
        for group, group_deps in opt_deps.items():
            for dep in group_deps:
                for sep in (">=", "<=", "==", "~=", ">", "<"):
                    if sep in dep:
                        nm, ver = dep.split(sep, 1)
                        if ";" in ver:
                            ver = ver.split(";")[0].strip()
                        deps[nm.strip().lower()] = ver.strip()
                        break
                else:
                    if dep.strip():
                        deps[dep.strip().lower()] = "*"
        
        return deps if deps else None
    except Exception:
        return None


def detect_main_py(project_root):
    """
    Detecta se o projeto tem main.py ou __main__.py (indicador de projeto ativo).
    Retorna caminho do main ou None.
    """
    candidates = [
        Path(project_root) / "main.py",
        Path(project_root) / "__main__.py",
    ]
    
    for subdir in ["src", "app", "cli"]:
        candidates.append(Path(project_root) / subdir / "main.py")
        candidates.append(Path(project_root) / subdir / "__main__.py")
    
    for c in candidates:
        if c.exists():
            return str(c)
    
    return None


def parse_site_packages(venv_path):
    """
    Lê site-packages do venv via .dist-info / .egg-info.
    Retorna dict: {nome_lower: (versao, tamanho_bytes, path_abs)}
    
    OTIMIZADO: Usa iterdir() em vez de rglob('*') para libs grandes.
    """
    if os.name == "nt":
        sp = Path(venv_path) / "Lib" / "site-packages"
    else:
        lib_dir = Path(venv_path) / "lib"
        if not lib_dir.exists():
            return {}
        py_dirs = list(lib_dir.glob("python*"))
        if not py_dirs:
            return {}
        sp = py_dirs[0] / "site-packages"
    
    if not sp.exists():
        return {}
    
    libs = {}
    try:
        for ent in sp.iterdir():
            if not ent.is_dir():
                continue
            nm = ent.name
            if nm.endswith(DIST_INFO_SUFFIX) or nm.endswith(EGG_INFO_SUFFIX):
                base_name = nm.replace(DIST_INFO_SUFFIX, "").replace(EGG_INFO_SUFFIX, "")
                
                match = re.match(r'^([a-zA-Z0-9_-]+)-(\d+\..*)$', base_name)
                if match:
                    lib_name = match.group(1).lower()
                    lib_ver = match.group(2)
                else:
                    parts = base_name.rsplit("-", 1)
                    if len(parts) == 2 and parts[1][0].isdigit():
                        lib_name = parts[0].lower()
                        lib_ver = parts[1]
                    else:
                        lib_name = base_name.lower()
                        lib_ver = "?"
                
                libs[lib_name] = (lib_ver, 0, str(ent))
    except Exception:
        pass
    
    # Calcula tamanho de cada lib (pasta do módulo + dist-info)
    for lib_name, (ver, _, info_path) in list(libs.items()):
        total_size = 0
        
        for candidate in [lib_name, lib_name.replace("-", "_")]:
            lib_dir = sp / candidate
            if lib_dir.exists() and lib_dir.is_dir():
                try:
                    for f in lib_dir.iterdir():
                        try:
                            if f.is_file():
                                total_size += f.stat().st_size
                            elif f.is_dir():
                                for sub in f.iterdir():
                                    try:
                                        if sub.is_file():
                                            total_size += sub.stat().st_size
                                    except Exception:
                                        pass
                        except Exception:
                            pass
                except Exception:
                    pass
                break
        
        try:
            for f in Path(info_path).iterdir():
                try:
                    if f.is_file():
                        total_size += f.stat().st_size
                except Exception:
                    pass
        except Exception:
            pass
        
        libs[lib_name] = (ver, total_size, info_path)
    
    return libs


def classify_venv(venv_info, libs):
    """
    Classifica o venv em categorias:
    - 'ativo': projeto pai existe e tem código
    - 'orfao': projeto pai não existe ou está vazio
    - 'inchado': tamanho > 500MB
    - 'antigo': > 180 dias sem uso
    """
    tags = []
    project = venv_info["project_root"]
    size = venv_info.get("size", 0)
    days = venv_info.get("days", -1)
    
    py_files = list(Path(project).glob("*.py")) if Path(project).exists() else []
    if not py_files:
        tags.append("orfao")
    else:
        tags.append("ativo")
    
    if size > 500 * 1024 * 1024:
        tags.append("inchado")
    elif size > 100 * 1024 * 1024:
        tags.append("medio")
    
    if days > 180:
        tags.append("antigo")
    elif days > 90:
        tags.append("maduro")
    
    return tags


def scan_all_venvs(root_path=None, max_depth=8, show_progress=True):
    """
    Função principal: varre, mede e classifica todos os venvs.
    Retorna lista de dicts completos prontos para relatório.
    
    show_progress: exibe progress bar durante o scan.
    """
    root_path = root_path or DEFAULT_SCAN_ROOT
    
    if show_progress:
        print(f"[SCAN] Procurando venvs em {root_path}...")
    
    venvs_raw = find_venvs(root_path, max_depth=max_depth)
    
    if not venvs_raw:
        if show_progress:
            print("[INFO] Nenhum venv encontrado.")
        return []
    
    if show_progress:
        print(f"[SCAN] {len(venvs_raw)} venv(s) encontrado(s). Analisando...")
    
    results = []
    total = len(venvs_raw)
    t0 = time.perf_counter()
    
    try:
        for idx, v in enumerate(venvs_raw, 1):
            if show_progress:
                # Progress bar manual (robusto, sem dependência de 'with')
                elapsed = time.perf_counter() - t0
                pct = int((idx / total) * 100)
                bar_w = 25
                filled = int((bar_w * idx) // total)
                bar = "█" * filled + "░" * (bar_w - filled)
                sys.stdout.write(
                    f"\r[SCAN] [{bar}] {pct:3d}% ({idx}/{total}) "
                    f"| {v['project_root'].name:<30} | {elapsed:5.1f}s"
                )
                sys.stdout.flush()
            
            size = get_venv_size(v["path"])
            created_dt, days = get_venv_age(v["path"])
            
            deps = parse_pyproject_toml(v["project_root"])
            if not deps:
                deps = parse_requirements(v["project_root"])
            
            libs = parse_site_packages(v["path"])
            tags = classify_venv({**v, "size": size, "days": days}, libs)
            main_py = detect_main_py(v["project_root"])
            
            results.append({
                "path": v["path"],
                "project_root": v["project_root"],
                "project_name": v["project_root"].name,
                "marker": v["marker"],
                "size": size,
                "created": created_dt,
                "age_days": days,
                "dependencies": deps,
                "libs": libs,
                "lib_count": len(libs),
                "tags": tags,
                "main_py": main_py,
            })
    except KeyboardInterrupt:
        print("\n[AVISO] Scan interrompido pelo usuário. Retornando resultados parciais...")
    
    if show_progress:
        sys.stdout.write("\r" + " " * 120 + "\r")  # Limpa a linha da progress bar
        print(f"[OK] Análise concluída: {len(results)} venv(s) processado(s) em {time.perf_counter() - t0:.1f}s.")
    
    results.sort(key=lambda x: x["size"], reverse=True)
    return results


def cross_analyze_libs(venv_results):
    """
    Cruza dados de libs entre todos os venvs para identificar:
    - Libs compartilhadas (usadas em múltiplos projetos)
    - Libs únicas (apenas em 1 projeto)
    - Libs pesadas (>10MB)
    Retorna dict com análise consolidada.
    """
    lib_usage = {}
    
    for venv in venv_results:
        proj_name = venv["project_name"]
        for lib_name, (ver, size, _) in venv["libs"].items():
            if lib_name not in lib_usage:
                lib_usage[lib_name] = []
            lib_usage[lib_name].append((proj_name, ver, size))
    
    shared_libs = {k: v for k, v in lib_usage.items() if len(v) > 1}
    unique_libs = {k: v for k, v in lib_usage.items() if len(v) == 1}
    heavy_libs = {}
    
    for lib_name, usages in lib_usage.items():
        max_size = max(u[2] for u in usages)
        if max_size > 10 * 1024 * 1024:
            heavy_libs[lib_name] = {
                "max_size": max_size,
                "projects": [u[0] for u in usages],
            }
    
    return {
        "shared_libs": shared_libs,
        "unique_libs": unique_libs,
        "heavy_libs": heavy_libs,
        "total_unique": len(unique_libs),
        "total_shared": len(shared_libs),
        "total_heavy": len(heavy_libs),
    }


# ==============================================================================
# AUTO-TESTE / VERIFICAÇÃO DIRETA (ProDeNov 3.1.9)
# ==============================================================================
if __name__ == "__main__":
    import tempfile
    import shutil
    
    print("="*70)
    print("[TESTE] Iniciando Auto-Teste do Venv Scanner...")
    print("="*70)
    
    # 1. Teste de Detecção em Diretório Falso
    print("\n[TESTE 1] Detecção de Venvs Falsos...")
    try:
        with tempfile.TemporaryDirectory() as tmpdir:
            fake_venv = Path(tmpdir) / "projeto" / "venv"
            fake_venv.mkdir(parents=True)
            (fake_venv / "qualquer_coisa.txt").write_text("x")
            
            found = find_venvs(tmpdir)
            assert len(found) == 0, f"[ER] Venv falso detectado: {found}"
            print("[OK] Teste 1 passou: Venvs falsos ignorados.")
    except Exception as e:
        print(f"[FALHA] Teste 1 falhou: {e}")
    
    # 2. Teste de Detecção de Venv Real
    print("\n[TESTE 2] Detecção de Venv Real (com pyvenv.cfg)...")
    try:
        with tempfile.TemporaryDirectory() as tmpdir:
            real_venv = Path(tmpdir) / "projeto" / "venv"
            real_venv.mkdir(parents=True)
            (real_venv / "pyvenv.cfg").write_text("home = C:\\Python312\n")
            (real_venv / "Lib" / "site-packages").mkdir(parents=True)
            
            found = find_venvs(tmpdir)
            assert len(found) == 1, f"[ER] Deveria encontrar 1 venv, encontrados {len(found)}"
            assert found[0]["marker"] == "venv", f"[ER] Marker incorreto: {found[0]['marker']}"
            print("[OK] Teste 2 passou: Venv real detectado com marker correto.")
    except Exception as e:
        print(f"[FALHA] Teste 2 falhou: {e}")
    
    # 3. Teste de Parse de requirements.txt
    print("\n[TESTE 3] Parse de requirements.txt...")
    try:
        with tempfile.TemporaryDirectory() as tmpdir:
            proj = Path(tmpdir) / "proj"
            proj.mkdir()
            (proj / "requirements.txt").write_text(
                "# Comentario\n"
                "click==8.3.2\n"
                "numpy>=2.0.0\n"
                "requests  # inline\n"
            )
            
            deps = parse_requirements(proj)
            assert deps is not None, "[ER] Deveria retornar dict"
            assert deps["click"] == "8.3.2", f"[ER] click: {deps.get('click')}"
            assert deps["numpy"] == "2.0.0", f"[ER] numpy: {deps.get('numpy')}"
            assert deps["requests"] == "*", f"[ER] requests: {deps.get('requests')}"
            print(f"[OK] Teste 3 passou: {len(deps)} deps parseadas.")
    except Exception as e:
        print(f"[FALHA] Teste 3 falhou: {e}")
    
    # 4. Teste de Parse de pyproject.toml
    print("\n[TESTE 4] Parse de pyproject.toml...")
    try:
        with tempfile.TemporaryDirectory() as tmpdir:
            proj = Path(tmpdir) / "proj"
            proj.mkdir()
            (proj / "pyproject.toml").write_text("""
[project]
name = "test"
dependencies = [
    "click>=8.1.0",
    "numpy>=1.24.0",
    "psutil>=5.9.0; platform_system != 'Android'",
]

[project.optional-dependencies]
dev = ["pytest>=7.0.0"]
""")
            
            deps = parse_pyproject_toml(proj)
            assert deps is not None, "[ER] Deveria retornar dict"
            assert deps["click"] == "8.1.0", f"[ER] click: {deps.get('click')}"
            assert deps["numpy"] == "1.24.0", f"[ER] numpy: {deps.get('numpy')}"
            assert deps["psutil"] == "5.9.0", f"[ER] psutil: {deps.get('psutil')}"
            assert deps["pytest"] == "7.0.0", f"[ER] pytest: {deps.get('pytest')}"
            print(f"[OK] Teste 4 passou: {len(deps)} deps parseadas de pyproject.toml.")
    except Exception as e:
        print(f"[FALHA] Teste 4 falhou: {e}")
    
    # 5. Teste de Parse de site-packages
    print("\n[TESTE 5] Parse de site-packages (.dist-info)...")
    try:
        with tempfile.TemporaryDirectory() as tmpdir:
            sp = Path(tmpdir) / "venv" / "Lib" / "site-packages"
            sp.mkdir(parents=True)
            
            (sp / "click-8.3.2.dist-info").mkdir()
            (sp / "click-8.3.2.dist-info" / "METADATA").write_text("Name: click\nVersion: 8.3.2\n")
            (sp / "click").mkdir()
            (sp / "click" / "__init__.py").write_text("# click")
            
            (sp / "numpy-2.3.5.dist-info").mkdir()
            (sp / "numpy").mkdir()
            (sp / "numpy" / "core.dll").write_bytes(b"\x00" * 1024)
            
            libs = parse_site_packages(Path(tmpdir) / "venv")
            assert "click" in libs, f"[ER] click não encontrado: {list(libs.keys())}"
            assert "numpy" in libs, f"[ER] numpy não encontrado: {list(libs.keys())}"
            assert libs["click"][0] == "8.3.2", f"[ER] Versão click: {libs['click'][0]}"
            assert libs["numpy"][1] >= 1024, f"[ER] Tamanho numpy: {libs['numpy'][1]}"
            print(f"[OK] Teste 5 passou: {len(libs)} libs detectadas com versão/tamanho.")
    except Exception as e:
        print(f"[FALHA] Teste 5 falhou: {e}")
    
    # 6. Teste de Detecção de main.py
    print("\n[TESTE 6] Detecção de main.py...")
    try:
        with tempfile.TemporaryDirectory() as tmpdir:
            proj = Path(tmpdir) / "proj"
            proj.mkdir()
            (proj / "main.py").write_text("print('hello')")
            
            main_path = detect_main_py(proj)
            assert main_path is not None, "[ER] main.py não detectado"
            assert "main.py" in main_path, f"[ER] Caminho incorreto: {main_path}"
            print(f"[OK] Teste 6 passou: main.py detectado em {main_path}.")
    except Exception as e:
        print(f"[FALHA] Teste 6 falhou: {e}")
    
    # 7. Teste de Classificação
    print("\n[TESTE 7] Classificação de Venvs...")
    try:
        info_ok = {"project_root": Path("."), "size": 50 * 1024 * 1024, "days": 30}
        tags_ok = classify_venv(info_ok, {})
        assert "ativo" in tags_ok or "orfao" in tags_ok, "[ER] Falta tag de estado"
        
        info_big = {"project_root": Path("."), "size": 600 * 1024 * 1024, "days": 30}
        tags_big = classify_venv(info_big, {})
        assert "inchado" in tags_big, f"[ER] Deveria ser inchado: {tags_big}"
        
        info_old = {"project_root": Path("."), "size": 50 * 1024 * 1024, "days": 200}
        tags_old = classify_venv(info_old, {})
        assert "antigo" in tags_old, f"[ER] Deveria ser antigo: {tags_old}"
        
        print("[OK] Teste 7 passou: Classificação funcionando.")
    except Exception as e:
        print(f"[FALHA] Teste 7 falhou: {e}")
    
    # 8. Teste de Scan Real (Documents)
    print("\n[TESTE 8] Scan Real em Documents (com progress bar)...")
    results = []  # FIX: inicializa para o Teste 9 não quebrar se o 8 falhar
    try:
        results = scan_all_venvs(DEFAULT_SCAN_ROOT, max_depth=6, show_progress=True)
        print(f"\n[INFO] {len(results)} venv(s) encontrado(s) em Documents.")
        for r in results[:5]:
            tags_str = ", ".join(r["tags"]) if r["tags"] else "-"
            main_str = "✓" if r["main_py"] else "✗"
            print(f"  {_format_size(r['size']):>10} | {r['age_days']:>4}d | {r['lib_count']:>3} libs | main:{main_str} | [{tags_str}] {r['project_name']}")
        print(f"[OK] Teste 8 passou: Scan real executado.")
    except Exception as e:
        print(f"[FALHA] Teste 8 falhou: {e}")
    
    # 9. Teste de Cross-Analysis
    print("\n[TESTE 9] Cross-Analysis de Libs...")
    try:
        if results:
            analysis = cross_analyze_libs(results)
            print(f"[INFO] Libs compartilhadas: {analysis['total_shared']}")
            print(f"[INFO] Libs únicas: {analysis['total_unique']}")
            print(f"[INFO] Libs pesadas (>10MB): {analysis['total_heavy']}")
            
            if analysis['heavy_libs']:
                print("\n[AMOSTRA] Top 5 libs pesadas:")
                for lib_name, info in sorted(analysis['heavy_libs'].items(), 
                                            key=lambda x: x[1]['max_size'], 
                                            reverse=True)[:5]:
                    proj_str = ", ".join(info['projects'][:3])
                    print(f"  {_format_size(info['max_size']):>10} | {lib_name:<20} | {proj_str}")
        
        print(f"[OK] Teste 9 passou: Cross-analysis executada.")
    except Exception as e:
        print(f"[FALHA] Teste 9 falhou: {e}")
    
    print("\n" + "="*70)
    print("[TESTE] Auto-Teste do Venv Scanner concluído.")
    print("="*70)
