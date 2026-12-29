
from pathlib import Path
import hashlib

PASTA = Path(r"C:\LaboratorioCyber\arquivos_teste")

def calcular_hash(arquivo):
    dados = arquivo.read_bytes()
    return hashlib.sha256(dados).hexdigest()

print("=== INVESTIGACAO DIGITAL ===\n")

for arquivo in PASTA.iterdir():

    if not arquivo.is_file():
        continue

    print("Arquivo:", arquivo.name)
    print("Tamanho:", arquivo.stat().st_size, "bytes")
    print("SHA256:", calcular_hash(arquivo))

    if arquivo.suffix == ".enc":
        print("ALERTA: arquivo com extensao .enc")
    else:
        print("Arquivo sem extensao .enc")

    print("-" * 45)
