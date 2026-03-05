#!/usr/bin/env python3
"""Exemplo 5: Tamanho Fixo do Hash"""

import hashlib

print("=" * 60)
print("  EXEMPLO 5: TAMANHO FIXO DO HASH")
print("=" * 60)
print("Entrada de qualquer tamanho → Hash sempre do mesmo tamanho")

# Mensagens de tamanhos diferentes
msg1 = "A"
msg2 = "Olá, este é um texto médio com algumas palavras"
msg3 = "Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat."

hash1 = hashlib.sha256(msg1.encode()).hexdigest()
hash2 = hashlib.sha256(msg2.encode()).hexdigest()
hash3 = hashlib.sha256(msg3.encode()).hexdigest()

print(f"\nMensagem 1 ({len(msg1)} caractere):")
print(f"  '{msg1}'")
print(f"  SHA256: {hash1}")
print(f"  Tamanho do hash: {len(hash1)} caracteres")

print(f"\nMensagem 2 ({len(msg2)} caracteres):")
print(f"  '{msg2[:40]}...'")
print(f"  SHA256: {hash2}")
print(f"  Tamanho do hash: {len(hash2)} caracteres")

print(f"\nMensagem 3 ({len(msg3)} caracteres):")
print(f"  '{msg3[:40]}...'")
print(f"  SHA256: {hash3}")
print(f"  Tamanho do hash: {len(hash3)} caracteres")

print("\n✓ Todos os hashes SHA256 têm exatamente 64 caracteres!")
print("  Independente do tamanho da entrada (1 byte ou 1 GB)")

print("\nUsos práticos do tamanho fixo:")
print("  • Bancos de dados: Coluna de tamanho fixo para índices rápidos")
print("  • Comparação: Mais rápido comparar 64 caracteres do que arquivos gigantes")
print("  • Armazenamento: Economiza espaço (hash pequeno representa arquivo enorme)")

print("\n" + "=" * 60)
