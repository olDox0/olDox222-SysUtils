# diskdiag/core/indexer.py
# -*- coding: utf-8 -*-
"""
Indexador de arquivos do DiskDiag.
Realiza varredura em árvore e sincronização com banco SQLite.
"""
import os
import sys
import time
from collections import deque
from pathlib import Path

# --- INJEÇÃO DE PATH PARA IMPORTS RELATIVOS ---
prj_rt = str(Path(__file__).resolve().parents[2])
if prj_rt not in sys.path:
    sys.path.insert(0, prj_rt)

try:
    from utils.path_utils import normalize_path, get_extension
    from utils.file_utils import safe_stat
    from diskdiag.core.storage import init_db, insert_files
except ImportError:
    from utils.path_utils import normalize_path, get_extension
    from utils.file_utils import safe_stat
    from diskdiag.core.storage import init_db, insert_files

def run_indexer(root_path, db_path):
    """
    Indexa todos os arquivos a partir de root_path no banco db_path.
    Usa varredura em profundidade com batches de 1000 arquivos.
    """
    root_path = normalize_path(root_path)
    conn = init_db(db_path)
    print(f"[INFO] Iniciando varredura em: {root_path}")
    stk = deque([root_path])
    bch = []
    tot = 0
    while stk:
        curr = stk.pop()
        try:
            with os.scandir(curr) as it:
                for ent in it:
                    if ent.is_dir(follow_symlinks=False):
                        stk.append(ent.path)
                    elif ent.is_file(follow_symlinks=False):
                        stat = safe_stat(ent.path)
                        if stat:
                            bch.append((ent.path, stat.st_size, stat.st_mtime, get_extension(ent.path)))
                            tot += 1
                    if len(bch) >= 1000:
                        insert_files(conn, bch)
                        bch = []
        except PermissionError:
            continue
    if bch:
        insert_files(conn, bch)
    print(f"[SUCESSO] {tot} arquivos indexados.")
    conn.close()

def prune_database(db_path, root_filter=None):
    """
    Remove registros fantasmas (arquivos que não existem mais no disco).
    root_filter: se fornecido, apenas verifica arquivos dentro deste caminho.
    """
    import sqlite3
    from diskdiag.core.storage import get_real_path
    conn = sqlite3.connect(db_path)
    cursor = conn.execute("SELECT id, path FROM files")
    rows = cursor.fetchall()
    ids_to_del = []
    checked = 0
    print(f"[SYNC] Iniciando auditoria de integridade em {len(rows)} registros...")
    for row_id, raw_path in rows:
        real_pth = get_real_path(raw_path)
        if not real_pth:
            ids_to_del.append(row_id)
            continue
        if root_filter:
            if not os.path.abspath(real_pth).startswith(os.path.abspath(root_filter)):
                continue
        if not os.path.exists(real_pth):
            ids_to_del.append(row_id)
        checked += 1
        if checked % 5000 == 0:
            print(f"  [SYNC] Verificados {checked} registros...")
    if ids_to_del:
        for i in range(0, len(ids_to_del), 1000):
            bch = ids_to_del[i:i+1000]
            conn.executemany("DELETE FROM files WHERE id = ?", [(i,) for i in bch])
        conn.commit()
        print(f"[SUCESSO] {len(ids_to_del)} registros fantasmas removidos do banco.")
    else:
        print("[INFO] Nenhum registro fantasma encontrado. Banco está limpo.")
    conn.close()

# ==============================================================================
# AUTO-TESTE / VERIFICAÇÃO DIRETA (ProDeNov 3.1.9)
# ==============================================================================
if __name__ == "__main__":
    import tempfile
    import shutil
    import sqlite3
    
    print("="*70)
    print("[TESTE] Iniciando Auto-Teste do Indexer Core...")
    print("="*70)

    # Cria diretório temporário para testes
    tmpdir = tempfile.mkdtemp()
    try:
        test_root = os.path.join(tmpdir, "test_index")
        test_db = os.path.join(tmpdir, "test_index.db")
        
        # Cria estrutura de arquivos de teste
        os.makedirs(os.path.join(test_root, "subdir1"))
        os.makedirs(os.path.join(test_root, "subdir2"))
        
        # Cria arquivos de teste
        test_files = [
            os.path.join(test_root, "file1.txt"),
            os.path.join(test_root, "file2.log"),
            os.path.join(test_root, "subdir1", "file3.py"),
            os.path.join(test_root, "subdir2", "file4.json"),
        ]
        
        for f in test_files:
            with open(f, 'w') as fp:
                fp.write(f"test content for {os.path.basename(f)}")
        
        # 1. Teste de Indexação Básica
        print("\n[TESTE 1] Indexação de Arquivos...")
        try:
            run_indexer(test_root, test_db)
            
            # Verifica se arquivos foram indexados
            conn = sqlite3.connect(test_db)
            count = conn.execute("SELECT COUNT(*) FROM files").fetchone()[0]
            conn.close()
            
            assert count == 4, f"[ER] Deveriam ser indexados 4 arquivos, encontrados {count}."
            print(f"[OK] Teste 1 passou: {count} arquivos indexados.")
        except Exception as e:
            print(f"[FALHA] Teste 1 falhou: {e}")

        # 2. Teste de Prune (Remoção de Fantasmas)
        print("\n[TESTE 2] Prune de Registros Fantasmas...")
        try:
            # Remove um arquivo do disco
            os.remove(test_files[0])
            
            # Executa prune
            prune_database(test_db, root_filter=test_root)
            
            # Verifica se registro foi removido
            conn = sqlite3.connect(test_db)
            count = conn.execute("SELECT COUNT(*) FROM files").fetchone()[0]
            conn.close()
            
            assert count == 3, f"[ER] Deveriam restar 3 arquivos após prune, encontrados {count}."
            print(f"[OK] Teste 2 passou: Registro fantasma removido ({count} arquivos restantes).")
        except Exception as e:
            print(f"[FALHA] Teste 2 falhou: {e}")

        # 3. Teste de Prune com Filtro de Raiz
        print("\n[TESTE 3] Prune com Filtro de Raiz...")
        try:
            # Remove arquivo dentro de subdir1
            os.remove(test_files[2])  # file3.py
            
            # Executa prune apenas em subdir1
            subdir1_path = os.path.join(test_root, "subdir1")
            prune_database(test_db, root_filter=subdir1_path)
            
            # Verifica se apenas arquivos DENTRO do filtro foram removidos
            conn = sqlite3.connect(test_db)
            count = conn.execute("SELECT COUNT(*) FROM files").fetchone()[0]
            conn.close()
            
            # Deveria ter removido file3.py (dentro de subdir1) mas mantido file2.log e file4.json
            assert count == 2, f"[ER] Deveriam restar 2 arquivos, encontrados {count}."
            print(f"[OK] Teste 3 passou: Filtro de raiz funcionou ({count} arquivos restantes).")
        except Exception as e:
            print(f"[FALHA] Teste 3 falhou: {e}")

        # 4. Teste de Indexação Incremental
        print("\n[TESTE 4] Indexação Incremental...")
        try:
            # Adiciona novo arquivo
            new_file = os.path.join(test_root, "subdir2", "file5.md")
            with open(new_file, 'w') as fp:
                fp.write("new content")
            
            # Re-indexa
            run_indexer(test_root, test_db)
            
            # Verifica se novo arquivo foi adicionado
            conn = sqlite3.connect(test_db)
            count = conn.execute("SELECT COUNT(*) FROM files").fetchone()[0]
            conn.close()
            
            # Deveria ter 3 arquivos originais (file2.log, file4.json) + file5.md = 3 arquivos
            # Mas como INSERT OR IGNORE é usado, se já existia, não duplica
            # Então deve ter 3 arquivos
            assert count == 3, f"[ER] Deveriam ser 3 arquivos após re-indexação, encontrados {count}."
            print(f"[OK] Teste 4 passou: Indexação incremental funcionou ({count} arquivos).")
        except Exception as e:
            print(f"[FALHA] Teste 4 falhou: {e}")
    
    finally:
        # Limpeza manual do diretório temporário
        try:
            shutil.rmtree(tmpdir, ignore_errors=True)
        except Exception:
            pass

    print("\n" + "="*70)
    print("[TESTE] Auto-Teste do Indexer Core concluído.")
    print("="*70)
