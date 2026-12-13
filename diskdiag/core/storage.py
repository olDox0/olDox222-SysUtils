# diskdiag/core/storage.py
# -*- coding: utf-8 -*-
"""
Core de persistência do DiskDiag.
Gerencia banco SQLite com compressão Vulcan e busca por bitmap.
"""
import sqlite3
import os
import sys
import array
import ctypes
from pathlib import Path

# --- INJEÇÃO DE PATH PARA IMPORTS RELATIVOS ---
prj_rt = str(Path(__file__).resolve().parents[2])
if prj_rt not in sys.path:
    sys.path.insert(0, prj_rt)

try:
    from . import vulcan_dict, vulcan_bitmap
    from .compression_presets import WINDOWS_STANDARD_DICT
except ImportError:
    from diskdiag.core import vulcan_dict, vulcan_bitmap
    from diskdiag.core.compression_presets import WINDOWS_STANDARD_DICT

VLS_DLL = Path(__file__).resolve().parents[2] / "doxoade" / "tools" / "vulcan" / "native" / "vls_scanner.dll"

def init_db(db_path):
    """
    Inicializa banco de dados com schema de arquivos.
    Retorna conexão SQLite configurada.
    """
    conn = sqlite3.connect(db_path)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS files (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            path BLOB UNIQUE, 
            size INTEGER,
            mtime REAL,
            ext TEXT,
            bitmap INTEGER DEFAULT 0
        )
    """)
    conn.execute("CREATE INDEX IF NOT EXISTS idx_bitmap ON files(bitmap)")
    conn.execute("CREATE INDEX IF NOT EXISTS idx_ext ON files(ext)")
    return conn

def get_real_path(stored_data):
    """
    Recupera path real a partir de dados armazenados (comprimidos ou não).
    """
    if not stored_data: return ""
    raw_bytes = bytes(stored_data)
    if raw_bytes.startswith(b"V!"): return vulcan_dict.decompress_from_binary(raw_bytes[2:], WINDOWS_STANDARD_DICT)
    try: return raw_bytes.decode('utf-8', errors='ignore')
    except: return str(stored_data)

def insert_files(conn, bch):
    """
    Insere lote de arquivos no banco com compressão e bitmap.
    """
    processed = []
    for pth, sz, mtime, ext in bch:
        bmap = vulcan_bitmap.generate_bitmap(pth)
        if len(pth) > 30:
            comp = b"V!" + vulcan_dict.compress_to_binary(pth, WINDOWS_STANDARD_DICT)
            processed.append((comp, sz, mtime, ext, bmap))
        else:
            processed.append((pth.encode('utf-8'), sz, mtime, ext, bmap))
    conn.executemany("INSERT OR IGNORE INTO files (path, size, mtime, ext, bitmap) VALUES (?,?,?,?,?)", processed)
    conn.commit()

def search_files_turbo(conn, query_text, limit=30):
    """
    Busca turbo usando bitmap e DLL nativa VLS (se disponível).
    """
    mask, is_mappable = vulcan_bitmap.get_query_mask(query_text)
    if is_mappable and VLS_DLL.exists():
        cursor = conn.execute("SELECT bitmap FROM files")
        bitmap_stm = array.array('Q', [row[0] for row in cursor])
        tot = len(bitmap_stm)
        res_buf = array.array('i', [0] * tot) 
        lib = ctypes.CDLL(str(VLS_DLL))
        match_cnt = lib.vls_filter_bitmaps(
            ctypes.cast(bitmap_stm.buffer_info()[0], ctypes.POINTER(ctypes.c_uint64)),
            ctypes.cast(res_buf.buffer_info()[0], ctypes.POINTER(ctypes.c_int32)),
            tot,
            mask
        )
        ids = res_buf[:match_cnt][:limit]
        if not ids: return []
        placeholders = ",".join(["?"] * len(ids))
        rows = conn.execute(f"SELECT path, size FROM files WHERE id IN ({placeholders})", ids).fetchall()
        return [(get_real_path(r[0]), r[1]) for r in rows]

def search_files(conn, query_text, limit=30):
    """
    Busca padrão usando bitmap ou LIKE fallback.
    """
    mask, is_mappable = vulcan_bitmap.get_query_mask(query_text)
    if is_mappable:
        sql = "SELECT path, size FROM files WHERE (bitmap & ?) == ? ORDER BY size DESC LIMIT ?"
        params = (mask, mask, limit)
    else:
        sql = "SELECT path, size FROM files WHERE CAST(path AS TEXT) LIKE ? ORDER BY size DESC LIMIT ?"
        params = (f"%{query_text}%", limit)
    rows = conn.execute(sql, params).fetchall()
    return [(get_real_path(r[0]), r[1]) for r in rows]

def get_top_files(conn, limit=20):
    """Retorna top N arquivos por tamanho."""
    rows = conn.execute("SELECT path, size FROM files ORDER BY size DESC LIMIT ?", (limit,)).fetchall()
    return [(get_real_path(r[0]), r[1]) for r in rows]

def get_all_files(conn):
    """Retorna todos os arquivos do banco."""
    cursor = conn.execute("SELECT path, size FROM files")
    for row in cursor: yield (get_real_path(row[0]), row[1])

def get_extension_usage(conn, path_filter=None):
    """Retorna uso de espaço por extensão."""
    return conn.execute("SELECT ext, SUM(size) as total FROM files GROUP BY ext ORDER BY total DESC").fetchall()

def _format_size(sz):
    """Formata tamanho em bytes para unidade legível."""
    if sz is None: return "0 B"
    for unit in ["B", "KB", "MB", "GB", "TB"]:
        if sz < 1024: return f"{sz:.2f} {unit}"
        sz /= 1024
    return f"{sz:.2f} PB"

def find_duplicates(conn, min_size_kb=50):
    """Encontra arquivos duplicados por tamanho e bitmap."""
    qry = """
        SELECT path, size, bitmap FROM files 
        WHERE size > ? AND (size, bitmap) IN (
            SELECT size, bitmap FROM files 
            GROUP BY size, bitmap HAVING COUNT(*) > 1
        )
        ORDER BY size DESC
    """
    min_bytes = min_size_kb * 1024
    rows = conn.execute(qry, (min_bytes,)).fetchall()
    clones = {}
    for pth, sz, bmap in rows:
        sig = f"{sz}_{bmap}"
        if sig not in clones: clones[sig] = []
        clones[sig].append(get_real_path(pth))
    return clones

# ==============================================================================
# AUTO-TESTE / VERIFICAÇÃO DIRETA (ProDeNov 3.1.9)
# ==============================================================================
if __name__ == "__main__":
    import tempfile
    import os
    
    print("="*70)
    print("[TESTE] Iniciando Auto-Teste do Storage Core...")
    print("="*70)

    # Cria banco temporário para testes
    with tempfile.TemporaryDirectory() as tmpdir:
        test_db = os.path.join(tmpdir, "test_storage.db")
        conn = None
        
        try:
            # 1. Teste de Inicialização do Banco
            print("\n[TESTE 1] Inicialização do Banco...")
            try:
                conn = init_db(test_db)
                assert conn is not None, "[ER] Conexão não deveria ser nula."
                
                # Verifica se tabelas foram criadas
                tables = conn.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()
                table_names = [t[0] for t in tables]
                assert 'files' in table_names, "[ER] Tabela 'files' não foi criada."
                
                conn.close()
                conn = None
                print(f"[OK] Teste 1 passou: Banco inicializado em {test_db}.")
            except Exception as e:
                print(f"[FALHA] Teste 1 falhou: {e}")
                if conn:
                    conn.close()
                    conn = None

            # 2. Teste de Inserção e Recuperação
            print("\n[TESTE 2] Inserção e Recuperação de Arquivos...")
            try:
                conn = init_db(test_db)
                
                test_files = [
                    ("C:\\Windows\\System32\\config\\SAM", 1024000, 1234567890.0, ".sam"),
                    ("C:\\Program Files\\app\\data.json", 512000, 1234567891.0, ".json"),
                    ("C:\\Users\\test\\document.txt", 256000, 1234567892.0, ".txt"),
                ]
                
                insert_files(conn, test_files)
                
                # Verifica inserção
                count = conn.execute("SELECT COUNT(*) FROM files").fetchone()[0]
                assert count == 3, f"[ER] Deveriam existir 3 arquivos, encontrados {count}."
                
                # Testa recuperação
                top_files = get_top_files(conn, 10)
                assert len(top_files) == 3, f"[ER] Deveriam retornar 3 arquivos, retornaram {len(top_files)}."
                
                # Verifica se paths foram descomprimidos corretamente
                paths = [f[0] for f in top_files]
                assert "C:\\Windows\\System32\\config\\SAM" in paths, "[ER] Path comprimido não foi recuperado."
                
                conn.close()
                conn = None
                print(f"[OK] Teste 2 passou: {count} arquivos inseridos e recuperados.")
            except Exception as e:
                print(f"[FALHA] Teste 2 falhou: {e}")
                if conn:
                    conn.close()
                    conn = None

            # 3. Teste de Busca por Bitmap
            print("\n[TESTE 3] Busca por Bitmap...")
            try:
                conn = init_db(test_db)
                
                # Busca por 'windows'
                results = search_files(conn, "windows", limit=10)
                assert len(results) > 0, "[ER] Busca por 'windows' deveria retornar resultados."
                
                # Verifica se apenas paths com 'windows' foram retornados
                for path, size in results:
                    assert "windows" in path.lower(), f"[ER] Path '{path}' não contém 'windows'."
                
                conn.close()
                conn = None
                print(f"[OK] Teste 3 passou: Busca por bitmap retornou {len(results)} resultados.")
            except Exception as e:
                print(f"[FALHA] Teste 3 falhou: {e}")
                if conn:
                    conn.close()
                    conn = None

            # 4. Teste de Busca por LIKE (Fallback)
            print("\n[TESTE 4] Busca por LIKE (Fallback)...")
            try:
                conn = init_db(test_db)
                
                # Busca por termo não mapeável
                results = search_files(conn, "document", limit=10)
                assert len(results) > 0, "[ER] Busca por 'document' deveria retornar resultados."
                
                # Verifica se paths contêm o termo
                for path, size in results:
                    assert "document" in path.lower(), f"[ER] Path '{path}' não contém 'document'."
                
                conn.close()
                conn = None
                print(f"[OK] Teste 4 passou: Busca por LIKE retornou {len(results)} resultados.")
            except Exception as e:
                print(f"[FALHA] Teste 4 falhou: {e}")
                if conn:
                    conn.close()
                    conn = None

            # 5. Teste de Duplicatas
            print("\n[TESTE 5] Detecção de Duplicatas...")
            try:
                conn = init_db(test_db)
                
                # Insere duplicata (mesmo tamanho e bitmap)
                dup_files = [
                    ("C:\\Windows\\System32\\config\\SAM.bak", 1024000, 1234567893.0, ".bak"),
                ]
                insert_files(conn, dup_files)
                
                # Busca duplicatas
                duplicates = find_duplicates(conn, min_size_kb=50)
                assert len(duplicates) > 0, "[ER] Deveria detectar duplicatas."
                
                conn.close()
                conn = None
                print(f"[OK] Teste 5 passou: {len(duplicates)} grupo(s) de duplicatas detectado(s).")
            except Exception as e:
                print(f"[FALHA] Teste 5 falhou: {e}")
                if conn:
                    conn.close()
                    conn = None
                    
        finally:
            # Garante que a conexão seja fechada mesmo em caso de erro
            if conn:
                try:
                    conn.close()
                except:
                    pass

    print("\n" + "="*70)
    print("[TESTE] Auto-Teste do Storage Core concluído.")
    print("="*70)
