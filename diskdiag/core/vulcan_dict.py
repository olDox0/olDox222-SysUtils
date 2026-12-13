# diskdiag/core/vulcan_dict.py
# -*- coding: utf-8 -*-
"""
Motor de compressão Vulcan Dictionary.
Treina dicionário a partir de corpus e realiza compressão/descompressão binária.
"""
import zlib

def train_dictionary(corpus_list):
    """
    Treina um dicionário a partir de uma lista de strings.
    Retorna os primeiros 4000 bytes do corpus unificado.
    """
    if not corpus_list: return b""
    unified = b" ".join(s.encode('utf-8', errors='ignore') for s in corpus_list)
    return unified[:4000]

def compress_to_binary(dat, dictionary):
    """
    Comprime dados string para binário usando zlib com dicionário pré-treinado.
    """
    co = zlib.compressobj(level=9, method=zlib.DEFLATED, wbits=-15, zdict=dictionary)
    return co.compress(dat.encode('utf-8', errors='ignore')) + co.flush()

def decompress_from_binary(compressed_bytes, dictionary):
    """
    Descomprime dados binários usando zlib com dicionário pré-treinado.
    Retorna string ou mensagem de erro em caso de falha.
    """
    try:
        do = zlib.decompressobj(wbits=-15, zdict=dictionary)
        return do.decompress(compressed_bytes).decode('utf-8', errors='ignore')
    except Exception as e: return f"[VULCAN_FAIL: {str(e)[:10]}]"

# ==============================================================================
# AUTO-TESTE / VERIFICAÇÃO DIRETA (ProDeNov 3.1.9)
# ==============================================================================
if __name__ == "__main__":
    print("="*70)
    print("[TESTE] Iniciando Auto-Teste do Vulcan Dictionary...")
    print("="*70)

    # 1. Teste de Treinamento de Dicionário
    print("\n[TESTE 1] Treinamento de Dicionário...")
    try:
        corpus = ["C:\\Windows\\System32", "C:\\Program Files", "AppData\\Local"]
        dict_result = train_dictionary(corpus)
        assert isinstance(dict_result, bytes), "[ER] Dicionário deveria ser bytes."
        assert len(dict_result) > 0, "[ER] Dicionário não deveria estar vazio."
        assert len(dict_result) <= 4000, "[ER] Dicionário excedeu 4000 bytes."
        print(f"[OK] Teste 1 passou: Dicionário treinado ({len(dict_result)} bytes).")
    except Exception as e:
        print(f"[FALHA] Teste 1 falhou: {e}")

    # 2. Teste de Compressão e Descompressão
    print("\n[TESTE 2] Compressão e Descompressão...")
    try:
        corpus = ["C:\\Windows\\System32", "C:\\Program Files", "AppData\\Local"]
        dictionary = train_dictionary(corpus)
        
        test_path = "C:\\Windows\\System32\\drivers\\etc\\hosts"
        compressed = compress_to_binary(test_path, dictionary)
        assert isinstance(compressed, bytes), "[ER] Compressão deveria retornar bytes."
        assert len(compressed) > 0, "[ER] Compressão não deveria estar vazia."
        
        decompressed = decompress_from_binary(compressed, dictionary)
        assert decompressed == test_path, f"[ER] Descompressão falhou: esperado '{test_path}', obtido '{decompressed}'."
        
        print(f"[OK] Teste 2 passou: Compressão ({len(compressed)} bytes) e descompressão funcionais.")
    except Exception as e:
        print(f"[FALHA] Teste 2 falhou: {e}")

    # 3. Teste de Falha Controlada
    print("\n[TESTE 3] Falha Controlada (dados corrompidos)...")
    try:
        corpus = ["C:\\Windows"]
        dictionary = train_dictionary(corpus)
        
        corrupted_data = b"\x00\x01\x02\x03\x04\x05"
        result = decompress_from_binary(corrupted_data, dictionary)
        assert "[VULCAN_FAIL:" in result, "[ER] Deveria retornar mensagem de erro controlada."
        
        print(f"[OK] Teste 3 passou: Falha tratada corretamente.")
    except Exception as e:
        print(f"[FALHA] Teste 3 falhou: {e}")

    print("\n" + "="*70)
    print("[TESTE] Auto-Teste do Vulcan Dictionary concluído.")
    print("="*70)
