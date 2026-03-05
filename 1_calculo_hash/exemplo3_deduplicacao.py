#!/usr/bin/env python3
"""Exemplo 3: Identificação de Arquivos Duplicados"""

import hashlib

print("=" * 60)
print("  EXEMPLO 3: DETECÇÃO DE ARQUIVOS DUPLICADOS")
print("=" * 60)

# Simulando conteúdo de arquivos
arquivo1_nome = "foto_ferias.jpg"
arquivo1_conteudo = b"pixels: FF00AA BB11CC DD22EE..."

arquivo2_nome = "copia_foto.jpg"
arquivo2_conteudo = b"pixels: FF00AA BB11CC DD22EE..."  # Mesmo conteúdo

arquivo3_nome = "outra_foto.jpg"
arquivo3_conteudo = b"pixels: AA00FF CC11BB EE22DD..."  # Conteúdo diferente

# Calculando hashes
hash1 = hashlib.sha256(arquivo1_conteudo).hexdigest()
hash2 = hashlib.sha256(arquivo2_conteudo).hexdigest()
hash3 = hashlib.sha256(arquivo3_conteudo).hexdigest()

print("\nArquivos encontrados:")
print(f"  1. {arquivo1_nome} → Hash: {hash1}")
print(f"  2. {arquivo2_nome} → Hash: {hash2}")
print(f"  3. {arquivo3_nome} → Hash: {hash3}")

print("\nAnálise:")
if hash1 == hash2:
    print(f"  ✓ Arquivos 1 e 2 são duplicados (mesmo conteúdo)")
    print(f"    Pode-se economizar espaço removendo um deles!")

if hash1 == hash3:
    print(f"  ✓ Arquivos 1 e 3 são duplicados")
else:
    print(f"  → Arquivo 3 é diferente")

print("\nUso prático: Sistemas de backup, cloud storage, etc.")
print("\n" + "=" * 60)
