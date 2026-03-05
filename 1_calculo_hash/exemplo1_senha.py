#!/usr/bin/env python3
"""Exemplo 1: Verificação de Senha"""

import hashlib

print("=" * 60)
print("  EXEMPLO 1: VERIFICAÇÃO DE SENHA")
print("=" * 60)

# Simulação: senha armazenada como hash no banco de dados
senha_cadastrada = "minhaSenha123"
hash_no_banco = hashlib.sha256(senha_cadastrada.encode()).hexdigest()

print("\nCadastro do usuário:")
print(f"  Senha cadastrada: {senha_cadastrada}")
print(f"  Hash armazenado: {hash_no_banco}")
print("  ✓ Sistema NUNCA armazena a senha em texto puro!")

print("\n" + "-" * 60)

# Simulação: usuário fazendo login
print("\nLogin do usuário:")
senha_digitada = "minhaSenha123"
hash_digitado = hashlib.sha256(senha_digitada.encode()).hexdigest()

print(f"  Senha digitada: {senha_digitada}")

print("\nComparação:")
print(f"  Hash armazenado no banco: {hash_no_banco}")
print(f"  Hash da senha digitada:   {hash_digitado}")

if hash_digitado == hash_no_banco:
    print("\n  ✓ Os hashes são IGUAIS!")
    print("  ✓ Senha válida - Login bem-sucedido!")
else:
    print("\n  ✗ Os hashes são DIFERENTES!")
    print("  ✗ Senha incorreta!")

print("\n" + "=" * 60)
