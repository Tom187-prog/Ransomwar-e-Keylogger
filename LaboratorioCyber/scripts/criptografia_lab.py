
from pathlib import Path
from cryptography.fernet import Fernet

# Diretórios exclusivos do laboratório
BASE = Path(r"C:\LaboratorioCyber")

ORIGINAL = BASE / "arquivos_teste" / "documento.txt"
CRIPTOGRAFADO = BASE / "arquivos_teste" / "documento.txt.enc"
RECUPERADO = BASE / "recuperacao" / "documento_recuperado.txt"
CHAVE = BASE / "chave_teste.key"


def obter_chave():
    if CHAVE.exists():
        return CHAVE.read_bytes()

    chave = Fernet.generate_key()
    CHAVE.write_bytes(chave)
    return chave


def criptografar():
    if not ORIGINAL.exists():
        print("Arquivo original nao encontrado.")
        return

    if CRIPTOGRAFADO.exists():
        print("Arquivo criptografado ja existe.")
        return

    chave = obter_chave()
    fernet = Fernet(chave)

    dados = ORIGINAL.read_bytes()
    resultado = fernet.encrypt(dados)

    CRIPTOGRAFADO.write_bytes(resultado)

    print("Criptografia concluida!")
    print("Arquivo original preservado.")
    print("Arquivo protegido:", CRIPTOGRAFADO)


def descriptografar():
    if not CRIPTOGRAFADO.exists():
        print("Arquivo criptografado nao encontrado.")
        return

    if not CHAVE.exists():
        print("Chave de recuperacao nao encontrada.")
        return

    fernet = Fernet(CHAVE.read_bytes())

    dados = CRIPTOGRAFADO.read_bytes()
    resultado = fernet.decrypt(dados)

    RECUPERADO.write_bytes(resultado)

    print("Recuperacao concluida!")
    print("Arquivo recuperado:", RECUPERADO)


print("=== LABORATORIO DE CRIPTOGRAFIA ===")
print("1 - Criptografar arquivo de teste")
print("2 - Recuperar arquivo de teste")

opcao = input("Escolha uma opcao: ")

if opcao == "1":
    criptografar()
elif opcao == "2":
    descriptografar()
else:
    print("Opcao invalida.")
