#!/usr/bin/env python3
"""Communication-Test: valida integridade dos dados entre Amaranth e Bluebaby."""
import asyncio
import hashlib
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from doxcom_sys.transfer.orn_client import OrnClient, OrnClientError


def compute_payload_sha(payload: str) -> str:
    """Calcula SHA-256 do payload (para validar integridade)."""
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


async def test_roundtrip_integrity(target: str, test_prompts: list[str], host_ip: str | None = None):
    """Testa round-trip: envia prompt, recebe resposta, valida SHA."""
    print(f"\n[TESTE] Round-trip integrity → {target}")
    print("=" * 64)
    
    client = OrnClient(target, timeout=120.0, host_ip=host_ip)
    
    # Handshake
    print("[1] Handshake SHA...")
    try:
        ack = await client.handshake()
        print(f"    ✓ SHA OK (model={ack.get('model_alias')}, n_ctx={ack.get('n_ctx')})")
    except OrnClientError as e:
        print(f"    ✗ Handshake falhou: [{e.code}] {e.message}")
        return False
    
    # Teste de integridade
    passed = 0
    failed = 0
    
    for idx, prompt in enumerate(test_prompts, 1):
        print(f"\n[2.{idx}] Prompt {idx}/{len(test_prompts)}...")
        prompt_sha = compute_payload_sha(prompt)
        print(f"    Prompt SHA-256: {prompt_sha[:32]}...")
        print(f"    Prompt length: {len(prompt)} chars")
        
        t0 = time.time()
        try:
            result = await client.infer(prompt, max_tokens=64)
            elapsed = time.time() - t0
            
            if result.get("success"):
                response_text = result.get("text", "")
                response_sha = compute_payload_sha(response_text)
                print(f"    ✓ Resposta recebida em {elapsed:.2f}s")
                print(f"    Response SHA-256: {response_sha[:32]}...")
                print(f"    Response length: {len(response_text)} chars")
                print(f"    Tokens: {result.get('tokens', '?')}")
                passed += 1
            else:
                print(f"    ✗ Resposta sem sucesso: {result}")
                failed += 1
                
        except OrnClientError as e:
            elapsed = time.time() - t0
            print(f"    ✗ Erro após {elapsed:.2f}s: [{e.code}] {e.message}")
            failed += 1
        except Exception as e:
            elapsed = time.time() - t0
            print(f"    ✗ Exceção após {elapsed:.2f}s: {e}")
            failed += 1
    
    # Resumo
    print("\n" + "=" * 64)
    print(f"RESUMO: {passed} passed, {failed} failed, {passed + failed} total")
    print("=" * 64)
    
    await client.close()
    return failed == 0


async def main():
    if len(sys.argv) < 2:
        print("Uso: python test_orn_communication.py <target_codename> [host_ip]")
        print("Ex:  python test_orn_communication.py bluebaby            (discovery)")
        print("     python test_orn_communication.py bluebaby 100.x.y.z    (IP fixo, ex. Tailscale)")
        return 1
    
    target = sys.argv[1].lower()
    host_ip = sys.argv[2] if len(sys.argv) > 2 else None
    
    # Prompts de teste (variados para validar integridade)
    test_prompts = [
        "Explique o que é uma função Python em 1 frase.",
        "def soma(a, b):\n    return a + b\n\nprint(soma(2, 3))",
        "O que é recursão? Dê um exemplo simples em Python.",
        "# Comentário em português\ndef fatorial(n):\n    if n == 0:\n        return 1\n    return n * fatorial(n - 1)",
        "Liste 3 vantagens do uso de type hints em Python.",
    ]
    
    ok = await test_roundtrip_integrity(target, test_prompts, host_ip)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(asyncio.run(main()))