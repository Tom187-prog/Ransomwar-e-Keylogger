
from pathlib import Path
from datetime import datetime
import hashlib

PASTA = Path(r"C:\LaboratorioCyber\arquivos_teste")

arquivos = [
    PASTA / "mensagem.txt",
    PASTA / "mensagem_recuperada.txt",
    PASTA / "mensagem.txt.enc"
]

def calcular_hash(arquivo):
    return hashlib.sha256(
        arquivo.read_bytes()
    ).hexdigest()

print("=== ANALISE FORENSE DIGITAL ===")

resultados = {}

for arquivo in arquivos:

    print("\nArquivo:", arquivo.name)

    if not arquivo.exists():
        print("Arquivo nao encontrado.")
        continue

    info = arquivo.stat()

    print("Tamanho:", info.st_size, "bytes")

    horario = datetime.fromtimestamp(
        info.st_mtime
    )

    print("Modificado:", horario)

    hash_arquivo = calcular_hash(arquivo)

    resultados[arquivo.name] = hash_arquivo

    print("SHA-256:", hash_arquivo)

print("\n=== VERIFICACAO DE INTEGRIDADE ===")

original = resultados.get("mensagem.txt")
recuperado = resultados.get("mensagem_recuperada.txt")

if original and recuperado:
    if original == recuperado:
        print("INTEGRIDADE CONFIRMADA!")
        print("Os arquivos possuem o mesmo hash.")
    else:
        print("ATENCAO: os hashes sao diferentes.")
else:
    print("Nao foi possivel comparar os arquivos.")
