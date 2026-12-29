
from pathlib import Path
import hashlib
from datetime import datetime

PASTA = Path(r"C:\LaboratorioCyber\arquivos_teste")

arquivos = [
    "senha.txt",
    "relatorio.txt",
    "documento.txt",
    "documento.txt.enc"
]

print("=== INVESTIGACAO FORENSE ===")

for nome in arquivos:

    arquivo = PASTA / nome

    print("\nArquivo:", nome)

    if not arquivo.exists():
        print("Nao encontrado")
        continue

    dados = arquivo.read_bytes()

    hash_sha = hashlib.sha256(dados).hexdigest()

    horario = datetime.fromtimestamp(
        arquivo.stat().st_mtime
    )

    print("Status: Encontrado")
    print("Tamanho:", len(dados), "bytes")
    print("SHA-256:", hash_sha)
    print("Modificado:", horario)

original = PASTA / "documento.txt"
criptografado = PASTA / "documento.txt.enc"

print("\n=== ANALISE DE EVIDENCIAS ===")

if original.exists() and criptografado.exists():
    print("Original e arquivo ENC encontrados.")
    print("Os dois arquivos estao disponiveis para analise.")
else:
    print("Evidencias incompletas.")
