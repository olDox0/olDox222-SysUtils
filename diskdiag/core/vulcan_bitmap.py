# diskdiag/core/vulcan_bitmap.py
# -*- coding: utf-8 -*-
"""
Motor de Bitmap Vulcan.
Gera bitmap de características de paths para busca rápida e filtragem.
"""

BITMAP_TERMS = [
    "windows", "system32", "program files", "appdata", "local", "roaming",
    "microsoft", "temp", "drivers", "winsxs", "users", "common", "cache",
    "utils", "diskdiag", "core", "cli", "bloatbreaker", "doxbackup", 
    ".py", ".dll", ".exe", ".sys", ".log", ".bak", ".tmp", ".json"
]

def generate_bitmap(pth: str) -> int:
    """
    Gera bitmap inteiro representando características do path.
    Cada bit corresponde a um termo presente no BITMAP_TERMS.
    """
    pth_low = pth.lower()
    bitmap = 0
    for i, term in enumerate(BITMAP_TERMS):
        if term in pth_low: bitmap |= (1 << i)
    return bitmap

def get_query_mask(query_str: str) -> tuple:
    """
    Gera máscara de busca a partir de query string.
    Retorna (mask, is_mappable) onde is_mappable indica se há termos mapeáveis.
    """
    qry_low = query_str.lower()
    mask = 0
    for i, term in enumerate(BITMAP_TERMS):
        if term in qry_low: mask |= (1 << i)
    return mask, (mask > 0)

# ==============================================================================
# AUTO-TESTE / VERIFICAÇÃO DIRETA (ProDeNov 3.1.9)
# ==============================================================================
if __name__ == "__main__":
    print("="*70)
    print("[TESTE] Iniciando Auto-Teste do Vulcan Bitmap...")
    print("="*70)

    # 1. Teste de Geração de Bitmap
    print("\n[TESTE 1] Geração de Bitmap...")
    try:
        test_path = "C:\\Windows\\System32\\drivers\\etc\\hosts"
        bitmap = generate_bitmap(test_path)
        assert isinstance(bitmap, int), "[ER] Bitmap deveria ser inteiro."
        assert bitmap > 0, "[ER] Bitmap não deveria ser zero para path com termos conhecidos."
        
        # Verifica se 'windows' (bit 0) e 'system32' (bit 1) estão presentes
        assert (bitmap & 1) != 0, "[ER] Bit 0 (windows) deveria estar ativo."
        assert (bitmap & 2) != 0, "[ER] Bit 1 (system32) deveria estar ativo."
        
        print(f"[OK] Teste 1 passou: Bitmap gerado (0x{bitmap:08X}).")
    except Exception as e:
        print(f"[FALHA] Teste 1 falhou: {e}")

    # 2. Teste de Máscara de Query
    print("\n[TESTE 2] Máscara de Query...")
    try:
        query = "windows system32"
        mask, is_mappable = get_query_mask(query)
        assert isinstance(mask, int), "[ER] Máscara deveria ser inteiro."
        assert is_mappable is True, "[ER] Query com termos conhecidos deveria ser mapeável."
        assert (mask & 1) != 0, "[ER] Bit 0 (windows) deveria estar ativo na máscara."
        assert (mask & 2) != 0, "[ER] Bit 1 (system32) deveria estar ativo na máscara."
        
        print(f"[OK] Teste 2 passou: Máscara gerada (0x{mask:08X}, mappable={is_mappable}).")
    except Exception as e:
        print(f"[FALHA] Teste 2 falhou: {e}")

    # 3. Teste de Query Não Mapeável
    print("\n[TESTE 3] Query Não Mapeável...")
    try:
        query = "termo_desconhecido_xyz"
        mask, is_mappable = get_query_mask(query)
        assert mask == 0, "[ER] Máscara deveria ser zero para query sem termos conhecidos."
        assert is_mappable is False, "[ER] Query sem termos não deveria ser mapeável."
        
        print(f"[OK] Teste 3 passou: Query não mapeável tratada corretamente.")
    except Exception as e:
        print(f"[FALHA] Teste 3 falhou: {e}")

    # 4. Teste de Compatibilidade Bitmap/Máscara
    print("\n[TESTE 4] Compatibilidade Bitmap/Máscara...")
    try:
        path = "C:\\Windows\\System32\\config"
        query = "windows system32"
        
        bitmap = generate_bitmap(path)
        mask, _ = get_query_mask(query)
        
        # Verifica se a máscara é subconjunto do bitmap
        assert (bitmap & mask) == mask, "[ER] Máscara deveria ser subconjunto do bitmap."
        
        print(f"[OK] Teste 4 passou: Compatibilidade verificada.")
    except Exception as e:
        print(f"[FALHA] Teste 4 falhou: {e}")

    print("\n" + "="*70)
    print("[TESTE] Auto-Teste do Vulcan Bitmap concluído.")
    print("="*70)
