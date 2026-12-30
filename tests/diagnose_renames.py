# -*- coding: utf-8 -*-
"""Diagnostica por que apply_variable_renaming produz source inválido."""
import sys, py_compile, tempfile, os
from pathlib import Path
from doxoade.commands.intelligence_systems.intelligence_utils import (
    VariableOptimizer, apply_variable_renaming,
)

# Lista de arquivos que falharam (pegue do seu log, ou rode em um sample)
TARGETS = [
    # exemplos — substitua pelo primeiro grupo que der fallback
    "doxoade/commands/check_systems/check_engine.py",
    "doxoade/commands/intelligence_systems/intelligence.py",
    "doxoade/commands/intelligence_systems/intelligence_utils.py",
]

def compile_check(src):
    tmp = tempfile.mktemp(suffix='.py')
    try:
        Path(tmp).write_text(src, encoding='utf-8')
        py_compile.compile(tmp, doraise=True)
        return True, None
    except py_compile.PyCompileError as e:
        return False, str(e).splitlines()[:5]
    except Exception as e:
        return False, [f'{type(e).__name__}: {e}']
    finally:
        try: os.unlink(tmp)
        except: pass

for path in TARGETS:
    print(f"\n{'='*70}\n📄 {path}")
    try:
        src = Path(path).read_text(encoding='utf-8', errors='ignore')
    except FileNotFoundError:
        print("  (não existe)"); continue

    # Gera mapping local (mesmo modo semântico do pipeline)
    rep = VariableOptimizer(src, path, [], semantic=True).get_report()
    mapping = {c['original']: c['suggested'] for c in rep['candidates']}
    print(f"  candidatos: {len(mapping)}")

    # Aplica rename
    renamed = apply_variable_renaming(src, mapping)
    ok, err = compile_check(renamed)
    if ok:
        print(f"  ✅ rename aplicado e compila")
    else:
        print(f"  ❌ rename quebrou:")
        for line in err:
            print(f"      {line}")
        # Show a diff mínimo para localizar a quebra
        import difflib
        diff = list(difflib.unified_diff(
            src.splitlines(), renamed.splitlines(),
            fromfile='original', tofile='renamed', lineterm='', n=1,
        ))
        print(f"\n  diff (primeiras 60 linhas):")
        for line in diff[:60]:
            print(f"      {line}")
