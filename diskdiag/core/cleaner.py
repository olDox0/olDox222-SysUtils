# diskdiag/core/pip_cleaner.py
# -*- coding: utf-8 -*-
"""
Scanner de lixo pip do DiskDiag.
Identifica caches, wheels temporários e __pycache__ em ambientes Python.
"""
import os
import sys
from pathlib import Path
from utils.error_info import handle_error

def get_pip_targets():
    """
    Retorna lista de paths onde pip armazena caches e pacotes.
    Inclui: site-packages (roaming/local/global) e pip cache.
    """
    targets = set()
    
    roaming = os.environ.get('APPDATA')
    if roaming:
        python_roaming = Path(roaming) / "Python"
        if python_roaming.exists():
            for ver_dir in python_roaming.glob("Python*"):
                sp = ver_dir / "site-packages"
                if sp.exists(): targets.add(str(sp))
    
    lcl = os.environ.get('LOCALAPPDATA')
    if lcl:
        pip_cache = Path(lcl) / "pip" / "cache"
        if pip_cache.exists(): targets.add(str(pip_cache))
        
        programs_python = Path(lcl) / "Programs" / "Python"
        if programs_python.exists():
            for py_install in programs_python.glob("Python*"):
                sp = py_install / "Lib" / "site-packages"
                if sp.exists(): targets.add(str(sp))
    
    global_sp = Path(sys.base_prefix) / "Lib" / "site-packages"
    if global_sp.exists(): targets.add(str(global_sp))
    
    return list(targets)

def scan_pip_junk():
    """
    Escaneia targets pip em busca de arquivos temporários:
    - Wheels (.whl)
    - __pycache__
    - Builds temporários (pip-req-build-*)
    - Arquivos com prefixo ~
    """
    targets = get_pip_targets()
    junk_list = []
    tot_sz = 0
    cur_venv = sys.prefix
    
    for base_pth in targets:
        if cur_venv in base_pth: continue
        
        p = Path(base_pth)
        if not p.exists(): continue
        
        try:
            is_cache = "pip" in str(p).lower()
            entries = p.rglob('*') if is_cache else p.iterdir()
            
            for ent in entries:
                nm = ent.name.lower()
                is_junk = False
                
                if nm.startswith('~') or nm == "__pycache__": is_junk = True
                elif ent.suffix == ".whl" or "pip-req-build-" in nm: is_junk = True
                
                if is_junk and ent.exists():
                    try:
                        if ent.is_file():
                            sz = ent.stat().st_size
                        else:
                            sz = sum(f.stat().st_size for f in ent.rglob('*') if f.is_file())
                        
                        junk_list.append((str(ent), sz))
                        tot_sz += sz
                    except Exception as e:
                        import sys as _dox_sys, os as _dox_os
                        exc_obj, exc_tb = _dox_sys.exc_info()
                        f_nm = _dox_os.path.split(exc_tb.tb_frame.f_code.co_filename)[1]
                        ln_n = exc_tb.tb_lineno
                        print(f"\033[1;34m[ FORENSIC ]\033[0m \033[1mFile: {f_nm} | L: {ln_n} | Func: scan_pip_junk\033[0m")
                        print(f"\033[31m  ■ Type: {type(e).__name__} | Value: {e}\033[0m")
        except Exception as e:
            handle_error(e, ctx1=f"pip_scan:{p.name}", silent=True)
    
    return junk_list, tot_sz

# ==============================================================================
# AUTO-TESTE / VERIFICAÇÃO DIRETA (ProDeNov 3.1.9)
# ==============================================================================
if __name__ == "__main__":
    print("="*70)
    print("[TESTE] Iniciando Auto-Teste do Pip Cleaner...")
    print("="*70)

    # 1. Teste de Detecção de Targets
    print("\n[TESTE 1] get_pip_targets() - Detecção de Paths...")
    try:
        targets = get_pip_targets()
        assert isinstance(targets, list), "[ER] Deveria retornar lista."
        
        if len(targets) == 0:
            print("[AVISO] Nenhum target pip encontrado. Ambiente pode estar isolado.")
        else:
            print(f"[OK] Teste 1 passou: {len(targets)} target(s) pip detectado(s).")
            for t in targets[:3]:
                print(f"  → {t}")
    except Exception as e:
        print(f"[FALHA] Teste 1 falhou: {e}")

    # 2. Teste de Identificação de Junk
    print("\n[TESTE 2] scan_pip_junk() - Identificação de Lixo...")
    try:
        import tempfile
        
        with tempfile.TemporaryDirectory() as tmpdir:
            pip_cache = Path(tmpdir) / "pip_cache"
            pip_cache.mkdir()
            
            test_files = [
                pip_cache / "package-1.0.0-py3-none-any.whl",
                pip_cache / "__pycache__",
                pip_cache / "~temp_file.tmp",
                pip_cache / "pip-req-build-abc123",
                pip_cache / "normal_file.txt",
            ]
            
            for f in test_files:
                if f.name == "__pycache__" or "pip-req-build" in f.name:
                    f.mkdir()
                    (f / "dummy.txt").write_text("test")
                else:
                    f.write_text("test content")
            
            original_get_targets = get_pip_targets
            def mock_get_targets():
                return [str(pip_cache)]
            
            import diskdiag.core.pip_cleaner as pip_module
            pip_module.get_pip_targets = mock_get_targets
            
            try:
                junk, total_size = scan_pip_junk()
                
                assert len(junk) >= 3, f"[ER] Deveria encontrar pelo menos 3 junk, encontrados {len(junk)}"
                assert total_size > 0, "[ER] Tamanho total deveria ser > 0"
                
                print(f"[OK] Teste 2 passou: {len(junk)} arquivo(s) junk identificado(s), {total_size} bytes.")
            finally:
                pip_module.get_pip_targets = original_get_targets
    except Exception as e:
        print(f"[FALHA] Teste 2 falhou: {e}")

    # 3. Teste de Exclusão do Venv Atual (CORRIGIDO)
    print("\n[TESTE 3] Exclusão do Venv Atual...")
    try:
        import tempfile
        
        with tempfile.TemporaryDirectory() as tmpdir:
            cur_venv = Path(tmpdir) / "current_venv"
            cur_venv.mkdir()
            other_venv = Path(tmpdir) / "other_venv"
            other_venv.mkdir()
            
            # Cria arquivos .whl em ambos
            (cur_venv / "temp.whl").write_text("current")
            (other_venv / "temp.whl").write_text("other")
            
            # Salva valores originais
            original_prefix = sys.prefix
            original_get_targets = get_pip_targets
            
            # Mock: retorna ambos os venvs
            def mock_get_targets():
                return [str(cur_venv), str(other_venv)]
            
            import diskdiag.core.pip_cleaner as pip_module
            
            try:
                # 1. Primeiro aplica o mock
                pip_module.get_pip_targets = mock_get_targets
                
                # 2. Depois muda sys.prefix
                sys.prefix = str(cur_venv)
                
                # 3. Executa o scan
                junk, _ = scan_pip_junk()
                
                # Verifica resultados
                junk_paths = [j[0] for j in junk]
                
                # current_venv NÃO deveria estar nos resultados
                has_current = any(str(cur_venv) in p for p in junk_paths)
                # other_venv DEVERIA estar nos resultados
                has_other = any(str(other_venv) in p for p in junk_paths)
                
                assert not has_current, f"[ER] Venv atual não deveria ser escaneado. Paths: {junk_paths}"
                assert has_other, f"[ER] Outros venvs deveriam ser escaneados. Paths: {junk_paths}"
                
                print(f"[OK] Teste 3 passou: Venv atual excluído corretamente do scan.")
            finally:
                # Restaura valores originais
                sys.prefix = original_prefix
                pip_module.get_pip_targets = original_get_targets
    except Exception as e:
        print(f"[FALHA] Teste 3 falhou: {e}")

    # 4. Teste de Scan Real (Ambiente Atual)
    print("\n[TESTE 4] Scan Real do Ambiente Atual...")
    try:
        junk, total_size = scan_pip_junk()
        
        print(f"[INFO] Ambiente real: {len(junk)} arquivo(s) junk, {total_size / (1024*1024):.2f} MB")
        
        if junk:
            print("\n[AMOSTRA] Primeiros 5 itens encontrados:")
            for path, size in junk[:5]:
                print(f"  {size:>10} bytes | {path}")
        
        print(f"[OK] Teste 4 passou: Scan real executado sem erros.")
    except Exception as e:
        print(f"[FALHA] Teste 4 falhou: {e}")

    print("\n" + "="*70)
    print("[TESTE] Auto-Teste do Pip Cleaner concluído.")
    print("="*70)

# 206.12.07 - problema do dia 7
# venv) C:\Users\olDox222\Documents\A20251122\DOSSIER\Altonomo\Projetos_E_Programas\Projeto SysUtils>doxoade run diskdiag\core\cleaner.py
# [HERMES-LOGGER] ✔ Logger assíncrono inicializado
# [INFO] [5.511ms] Hermes Diagnostic hooks instalados
# [INFO] [5.597ms] Hermes Async Logger inicializado
# [17:56:15] Executando run...
# --- [RUN:HYBRID] Executing: cleaner.py ---
# ======================================================================
# [TESTE] Iniciando Auto-Teste do Pip Cleaner...
# ======================================================================

# [TESTE 1] get_pip_targets() - Detecção de Paths...
# [OK] Teste 1 passou: 2 target(s) pip detectado(s).
#   → C:\Users\olDox222\AppData\Local\pip\cache
#   → C:\Users\olDox222\AppData\Local\Programs\Python\Python312\Lib\site-packages

# [TESTE 2] scan_pip_junk() - Identificação de Lixo...
# [FALHA] Teste 2 falhou: [ER] Deveria encontrar pelo menos 3 junk, encontrados 1

# [TESTE 3] Exclusão do Venv Atual...
# [FALHA] Teste 3 falhou: [ER] Outros venvs deveriam ser escaneados. Paths: ['C:\\Users\\olDox222\\AppData\\Local\\pip\\cache\\wheels\\07\\37\\12\\f3390260c831aa68c3835d6ec2e10d8da094b5fc0ac32feb14\\proxy_tools-0.1.0-py3-none-any.whl', 'C:\\Users\\olDox222\\AppData\\Local\\Programs\\Python\\Python312\\Lib\\site-packages\\scipy-1.18.1-cp312-cp312-win_amd64.whl', 'C:\\Users\\olDox222\\AppData\\Local\\Programs\\Python\\Python312\\Lib\\site-packages\\__pycache__']

# [TESTE 4] Scan Real do Ambiente Atual...
# [INFO] Ambiente real: 1 arquivo(s) junk, 0.00 MB

# [AMOSTRA] Primeiros 5 itens encontrados:
#         2944 bytes | C:\Users\olDox222\AppData\Local\pip\cache\wheels\07\37\12\f3390260c831aa68c3835d6ec2e10d8da094b5fc0ac32feb14\proxy_tools-0.1.0-py3-none-any.whl
# [OK] Teste 4 passou: Scan real executado sem erros.

# ======================================================================
# [TESTE] Auto-Teste do Pip Cleaner concluído.
# ======================================================================
# [run] ✔ Sucesso em 3.141s
