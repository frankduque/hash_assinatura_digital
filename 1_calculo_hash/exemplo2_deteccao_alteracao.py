#!/usr/bin/env python3
"""Exemplo 2: Detecção de Alteração em Documento"""

import hashlib

print("=" * 60)
print("  EXEMPLO 2: DETECÇÃO DE ALTERAÇÃO")
print("=" * 60)

# Documento original enviado
documento_original = "Contrato de prestação de serviços"
hash_original = hashlib.sha256(documento_original.encode()).hexdigest()

print("\nDocumento original enviado:")
print(f"  Conteúdo: '{documento_original}'")
print(f"  Hash: {hash_original}")

# Documento recebido (alguém alterou um caractere)
documento_recebido = "Contrato de prestação de servicos"  # 'ç' virou 'c'
hash_recebido = hashlib.sha256(documento_recebido.encode()).hexdigest()

print("\nDocumento recebido:")
print(f"  Conteúdo: '{documento_recebido}'")
print(f"  Hash: {hash_recebido}")

print("\nVerificação de integridade:")
if hash_original == hash_recebido:
    print("  ✓ Documento íntegro!")
else:
    print("  ✗ ATENÇÃO! Documento foi alterado!")
    print("  Mesmo uma pequena alteração muda completamente o hash")

print("\n" + "=" * 60)
