
from pathlib import Path
import hashlib

pasta = Path(r"C:\LaboratorioCyber\arquivos_teste")

nomes = [
    "mensagem.txt",
    "mensagem_recuperada.txt",
    "mensagem.txt.enc"
]

for nome in nomes:
    arquivo = pasta / nome

    print("\nArquivo:", nome)

    if not arquivo.exists():
        print("STATUS: NAO ENCONTRADO")
        continue

    dados = arquivo.read_bytes()

    print("STATUS: ENCONTRADO")
    print("Tamanho:", len(dados), "bytes")
    print("SHA256:", hashlib.sha256(dados).hexdigest())

original = pasta / "mensagem.txt"
recuperado = pasta / "mensagem_recuperada.txt"

print("\n=== COMPARACAO ===")

if original.exists() and recuperado.exists():
    print("Arquivos identicos:", original.read_bytes() == recuperado.read_bytes())
else:
    print("Comparacao impossivel: arquivo ausente.")
