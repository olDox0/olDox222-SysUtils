# sysutils/cli/main.py
"""
Orquestrador CLI (Zeus). Ponto de entrada do SysUtils com Lazy Loading,
ponte para comandos portados (Doxoade Bridge) e sincronização de blocos vitais.
"""
import os, sys; _b = os.path.join(os.getcwd(), ".doxoade", "vulcan", "bootstrap.py")
if os.path.exists(_b):
    import importlib.util as _u; _s = _u.spec_from_file_location("_vb", _b)
    _m = _u.module_from_spec(_s); _s.loader.exec_module(_m); _m.ignite(__file__, globals())

import sys
import os
import json
import hashlib
from pathlib import Path

prj_rt = str(Path(__file__).resolve().parents[1])
if prj_rt not in sys.path: sys.path.insert(0, prj_rt)

import click
import traceback
import tempfile
import subprocess
from importlib import import_module

def sync_vital_bricks():
    try:
        from doxoade.core_database import get_db_connection
        import shutil
    except ImportError:
        return
    VITALS = {
        'vulcan_dict':   'diskdiag/core/vulcan_dict.py',
        'vulcan_bitmap': 'diskdiag/core/vulcan_bitmap.py'
    }
    try:
        conn = get_db_connection()
        for nm, local_path in VITALS.items():
            row = conn.execute("SELECT filename FROM moduloid_acervo WHERE name=?", (nm,)).fetchone()
            if not row: continue
            from doxoade.commands.moduloid_systems.moduloid_acervo import BRICKS_DIR
            src_brick = BRICKS_DIR / row[0]
            if not os.path.exists(local_path) or \
               hashlib.md5(src_brick.read_bytes()).hexdigest() != hashlib.md5(open(local_path, 'rb').read()).hexdigest():
                os.makedirs(os.path.dirname(local_path), exist_ok=True)
                shutil.copy2(src_brick, local_path)
        conn.close()
    except Exception: pass  

class SysUtilsLazyGroup(click.Group):
    PORT_MANIFEST = Path(".doxoade") / "port_commands.json"
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._lazy_map = {
            'disk':  'diskdiag.cli.commands:cli',
            'ram':   'ramdiag.cli.commands:cli',
            'backup':'doxbackup.cli.commands:cli',
            'bloat': 'bloatbreaker.cli.commands:cli',
            'win':   'sysdiag.cli.commands:cli',
            'net':   'netdiag.cli.commands:cli',
            'verify':'doxbackup.core.verify:cli',
            'sync':  'syncdiag.cli.commands:cli',
            'share': 'syncdiag.cli.commands:share_group',  
            'leap':  'leap_sys.cli.cmd_leap:cli',
            'energy': 'energy_sys.cli.cmd_energy:cli',
            'android': 'android_sys.cli.cmd_android:cli',
            'audio': 'android_sys.cli.cmd_android:audio_group',
            'view':   'view_sys.cmd_view:cli',
            'doxnet':    'doxney_sys.cli.cmd_doxney:cli',
        }
        self._ported_map = self._load_ported_commands()

    def _load_ported_commands(self):
        try:
            if not self.PORT_MANIFEST.exists(): return {}
            dat = json.loads(self.PORT_MANIFEST.read_text(encoding="utf-8"))
            raw_commands = dat.get("commands", {})
            priority = dat.get("priority", "local_first")
            resolved = {}
            if isinstance(raw_commands, list):
                for cmd_nm in raw_commands: resolved[cmd_nm] = {"doxoade_name": cmd_nm}
            elif isinstance(raw_commands, dict):
                for cmd_nm, meta in raw_commands.items():
                    if not isinstance(meta, dict): meta = {}
                    resolved[cmd_nm] = {"doxoade_name": cmd_nm, **meta}
            if priority == "local_first":
                final = {}
                for cmd_nm, meta in resolved.items():
                    alias = meta.get("alias", cmd_nm)
                    if alias in self._lazy_map:
                        alias = f"dox{cmd_nm}"
                        meta["alias"] = alias
                        meta["reason"] = f"Conflito com comando local '{cmd_nm}'"
                    final[alias] = meta
                return final
            return resolved
        except Exception: return {}

    def _validate_syntax(self, mod_pth: str) -> bool:
        import py_compile
        import tempfile
        if ':' in mod_pth: mod_pth = mod_pth.split(':')[0]
        fl_pth = mod_pth.replace('.', '/') + '.py'
        if not os.path.exists(fl_pth): return True  
        try:
            py_compile.compile(fl_pth, doraise=True)
            return True
        except py_compile.PyCompileError as e:
            err_msg = str(e)
            ln_num = "desconhecida"
            import re
            match = re.search(r'line (\d+)', err_msg)
            if match: ln_num = match.group(1)
            print(f"\n\x1b[41;1m 🔥 ERRO DE SINTAXE DETECTADO \x1b[0m")
            print(f"\x1b[1;31m  ■ Arquivo: \x1b[0m{fl_pth}")
            print(f"\x1b[1;31m  ■ Linha:   \x1b[0m{ln_num}")
            print(f"\x1b[1;31m  ■ Erro:    \x1b[0m{err_msg.split('(')[0].strip()}")
            print(f"\n\x1b[33m  💡 Dica: Use 'doxoade check -fp {fl_pth}' para diagnóstico completo.\x1b[0m")
            print(f"\x1b[33m  💡 Ou abra no Notepad++: notepad++ -n{ln_num} {fl_pth}\x1b[0m\n")
            return False

    def list_commands(self, ctx):
        all_names = set(self._lazy_map.keys()) | set(self._ported_map.keys())
        return sorted(all_names)

    def get_command(self, ctx, nm):
        if nm in self._lazy_map:
            mod_pth = self._lazy_map[nm]
            if not self._validate_syntax(mod_pth):
                @click.command(nm=nm)
                def syntax_error_placeholder():
                    click.secho(f"[ERRO] Comando '{nm}' não pode ser carregado devido a erro de sintaxe.", fg="red", bold=True)
                    click.secho("Veja o diagnóstico acima para detalhes.", fg="yellow")
                return syntax_error_placeholder
            mod_pth, attr_name = self._lazy_map[nm].split(':')
            try:
                mod = import_module(mod_pth)
                return getattr(mod, attr_name)
            except Exception as e:
                err_msg = traceback.format_exc()
                click.secho(f"\n[FATAL] Erro ao carregar comando '{nm}': {e}\nerr: \n {err_msg}", fg='red')
                return None
        if nm in self._ported_map:
            meta = self._ported_map[nm]
            doxoade_cmd_nm = meta.get("doxoade_name", nm)
            try:
                from utils.doxoade_bridge import load_command
                return load_command(doxoade_cmd_nm)
            except Exception as e:
                err_msg = traceback.format_exc()
                click.secho(
                    f"\n[FATAL] Erro ao carregar comando Doxoade '{doxoade_cmd_nm}' "
                    f"(alias: '{nm}'): {e}\n err: \n {err_msg}", fg='red'
                )
                return None
        return None

@click.group(cls=SysUtilsLazyGroup)
def cli(): pass

MAIN_PORT_IMPORT_OLD = """import sys
import os
import hashlib"""
MAIN_PORT_IMPORT_NEW = """import sys
import os
import json
import hashlib"""
MAIN_PORT_INIT_OLD = """        self._lazy_map = {
            'disk':   'diskdiag.cli.commands:cli',
            'ram':    'ramdiag.cli.commands:cli',
            'backup': 'doxbackup.cli.commands:cli',
            'bloat':  'bloatbreaker.cli.commands:cli',
            'win':    'sysdiag.cli.commands:cli',
            'net':    'netdiag.cli.commands:cli',
        }"""
MAIN_PORT_INIT_NEW = """        self._lazy_map = {
            'disk':   'diskdiag.cli.commands:cli',
            'ram':    'ramdiag.cli.commands:cli',
            'backup': 'doxbackup.cli.commands:cli',
            'bloat':  'bloatbreaker.cli.commands:cli',
            'win':    'sysdiag.cli.commands:cli',
            'net':    'netdiag.cli.commands:cli',
        }
        self._ported_commands = self._load_ported_commands()"""
MAIN_PORT_LIST_OLD = """    def list_commands(self, ctx):
        return sorted(self._lazy_map.keys())"""
MAIN_PORT_LIST_NEW = """    PORT_MANIFEST = Path(".doxoade") / "port_commands.json"
    def _load_ported_commands(self):
        try:
            if self.PORT_MANIFEST.exists():
                data = json.loads(self.PORT_MANIFEST.read_text(encoding="utf-8"))
                return set(data.get("commands", []))
        except Exception: pass
        return set()
    def list_commands(self, ctx):
        return sorted(set(self._lazy_map.keys()) | self._ported_commands)"""
MAIN_PORT_GET_OLD = """    def get_command(self, ctx, name):
        if name not in self._lazy_map: return None
        module_path, attr_name = self._lazy_map[name].split(':')
        try:
            mod = import_module(module_path)
            return getattr(mod, attr_name)
        except Exception as e:
            click.secho(f"\\n[FATAL] Erro ao carregar comando '{name}': {e}", fg='red')
            return None"""
MAIN_PORT_GET_NEW = """    def get_command(self, ctx, name):
        if name in self._ported_commands:
            try:
                from utils.doxoade_bridge import load_command
                return load_command(name)
            except Exception as e:
                click.secho(f"\\n[FATAL] Erro ao carregar comando portado '{name}': {e}", fg='red')
                return None
        if name not in self._lazy_map: return None
        module_path, attr_name = self._lazy_map[name].split(':')
        try:
            mod = import_module(module_path)
            return getattr(mod, attr_name)
        except Exception as e:
            click.secho(f"\\n[FATAL] Erro ao carregar comando '{name}': {e}", fg='red')
            return None"""

def _patch_main_for_ported_commands(rt: Path, apply_changes: bool = False):
    main_pth = rt / "cli" / "main.py"
    if not main_pth.exists():
        click.secho("[AVISO] cli/main.py não encontrado.", fg="yellow")
        return False
    original = main_pth.read_text(encoding="utf-8")
    if "_load_ported_commands" in original:
        click.secho("[OK] cli/main.py já suporta comandos portados.", fg="green")
        return True
    replacements = [
        (MAIN_PORT_IMPORT_OLD, MAIN_PORT_IMPORT_NEW),
        (MAIN_PORT_INIT_OLD, MAIN_PORT_INIT_NEW),
        (MAIN_PORT_LIST_OLD, MAIN_PORT_LIST_NEW),
        (MAIN_PORT_GET_OLD, MAIN_PORT_GET_NEW),
    ]
    cnt = original
    failed = []
    for old, new in replacements:
        if old not in cnt:
            failed.append(old.splitlines()[0])
            continue
        cnt = cnt.replace(old, new, 1)
    if failed:
        click.secho("[FALHA] cli/main.py não bate com o padrão esperado.", fg="red")
        click.echo("Padrões não encontrados:")
        for f in failed: click.echo(f"  - {f}")
        click.echo("Aplicação automática abortada. Use o snippet manual.")
        return False
    if not apply_changes:
        click.secho("[DRY] cli/main.py seria patcheado.", fg="yellow")
        return True
    backup_pth = main_pth.with_name("main.py.dox_port.bak")
    backup_pth.write_text(original, encoding="utf-8")
    main_pth.write_text(cnt, encoding="utf-8")
    click.secho("  [APPLIED] cli/main.py", fg="green")
    click.echo(f"Backup: {backup_pth}")
    return True

def main():
    sync_vital_bricks()
    try:
        prj_rt = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        if prj_rt not in sys.path: sys.path.insert(0, prj_rt)
        if "--no-sync" not in sys.argv:
            try:
                from doxoade.commands.macrothon_systems.macrothon_sync import run_sync_logic
                run_sync_logic(os.getcwd())
            except: pass 
        cli(obj={})
    except Exception as e:
        err_msg = traceback.format_exc()
        cur_dir = os.path.dirname(os.path.abspath(__file__))
        rescue_script = os.path.join(cur_dir, 'rescue.py')
        fd, pth = tempfile.mkstemp()
        try:
            with os.fdopen(fd, 'w', encoding='utf-8') as tmp: tmp.write(err_msg)
            subprocess.run([sys.executable, rescue_script, pth], check=False)
        finally:
            try: os.remove(pth)
            except Exception as e:
                import sys as _dox_sys, os as _dox_os
                exc_obj, exc_tb = _dox_sys.exc_info() 
                f_nm = _dox_os.path.split(exc_tb.tb_frame.f_code.co_filename)[1]
                ln_n = exc_tb.tb_lineno
                print(f"\033[1;34m[ FORENSIC ]\033[0m \033[1mFile: {f_nm} | L: {ln_n} | Func: main\033[0m")
                print(f"\033[31m  ■ Type: {type(e).__name__} | Value: {e}\033[0m")
        sys.exit(1)

# ==============================================================================
# AUTO-TESTE / VERIFICAÇÃO DIRETA (ProDeNov 3.1.9)
# ==============================================================================
if __name__ == "__main__":
    print("="*70)
    print("[TESTE] Iniciando Auto-Teste do Orquestrador (Zeus)...")
    print("="*70)

    # 1. Teste de Inicialização do LazyGroup
    print("\n[TESTE 1] Inicialização do SysUtilsLazyGroup...")
    try:
        group = SysUtilsLazyGroup()
        assert hasattr(group, '_lazy_map'), "[ER] Falha: _lazy_map não inicializado."
        assert 'disk' in group._lazy_map, "[ER] Falha: comando 'disk' ausente no mapa."
        print("[OK] Teste 1 passou: LazyGroup inicializado corretamente.")
    except Exception as e:
        print(f"[FALHA] Teste 1 falhou: {e}")

    # 2. Teste de Validação de Sintaxe
    print("\n[TESTE 2] Validação de Sintaxe (_validate_syntax)...")
    try:
        # 2.1 Caminho inexistente (deve retornar True para não bloquear ported commands)
        res_inexistente = group._validate_syntax("modulo.inexistente:cli")
        assert res_inexistente is True, "[ER] Caminho inexistente deveria retornar True."
        
        # 2.2 Arquivo com erro de sintaxe
        test_mod_name = "test_syntax_check"
        test_file_path = test_mod_name.replace('.', '/') + '.py'
        with open(test_file_path, 'w') as f:
            f.write("def broken(\n") # Sintaxe inválida
            
        res_quebrado = group._validate_syntax(f"{test_mod_name}:cli")
        assert res_quebrado is False, "[ER] Arquivo com erro de sintaxe deveria retornar False."
        
        # Limpeza
        os.remove(test_file_path)
        print("[OK] Teste 2 passou: Validação de sintaxe respondendo corretamente.")
    except Exception as e:
        print(f"[FALHA] Teste 2 falhou: {e}")

    # 3. Teste de Carregamento de Comandos Portados (Sem manifesto)
    print("\n[TESTE 3] Carregamento de Comandos Portados (Sem manifesto)...")
    try:
        if group.PORT_MANIFEST.exists():
            group.PORT_MANIFEST.unlink()
        
        ported = group._load_ported_commands()
        assert isinstance(ported, dict), "[ER] _load_ported_commands deveria retornar um dict."
        print(f"[OK] Teste 3 passou: Retornou dict vazio/parseado ({len(ported)} comandos).")
    except Exception as e:
        print(f"[FALHA] Teste 3 falhou: {e}")

    # 4. Teste de Listagem de Comandos
    print("\n[TESTE 4] Listagem de Comandos (list_commands)...")
    try:
        import click
        ctx = click.Context(group)
        cmds = group.list_commands(ctx)
        assert isinstance(cmds, list), "[ER] list_commands deveria retornar uma lista."
        assert 'disk' in cmds, "[ER] Comando 'disk' deveria estar na lista."
        print(f"[OK] Teste 4 passou: {len(cmds)} comandos disponíveis.")
    except Exception as e:
        print(f"[FALHA] Teste 4 falhou: {e}")

    print("\n" + "="*70)
    print("[TESTE] Auto-Teste do Zeus concluído.")
    print("="*70)

if __name__ == '__main__': main()
