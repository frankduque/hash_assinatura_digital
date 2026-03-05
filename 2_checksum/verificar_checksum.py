#!/usr/bin/env python3
import hashlib
import os
#Link exemplo: https://www.python.org/downloads/release/python-3143/
hash_esperado = "b68ad91421afbbd1a628105199c8c5f6179b21ba799067a8d8c0bbac3b7defb0"


arquivo = "python-3.14.3-amd64.exe"
hash_obj = hashlib.sha256()

print(f"Calculando SHA256 de {arquivo}...")
with open(arquivo, 'rb') as f:
    hash_obj.update(f.read())

hash_calculado = hash_obj.hexdigest()
print(f"Hash Calculado: {hash_calculado}")
print(f"Hash Esperado:  {hash_esperado}")
print(f"Tamanho: {os.path.getsize(arquivo) / (1024**2):.2f} MB")
print(f"\n{'✓ Arquivo íntegro!' if hash_calculado == hash_esperado else '✗ Arquivo corrompido!'}")
