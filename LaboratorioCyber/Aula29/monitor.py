import hashlib
import json
import sys
from pathlib import Path

PASTA = Path(r"C:\LaboratorioCyber\Aula29")
ALVO = PASTA / "arquivos_monitorados"
BASELINE = PASTA / "baseline.json"


def calcular_hash(arquivo):
    sha256 = hashlib.sha256()

    with arquivo.open("rb") as f:
        for bloco in iter(lambda: f.read(4096), b""):
            sha256.update(bloco)

    return sha256.hexdigest()


def coletar_arquivos():
    resultado = {}

    for arquivo in ALVO.rglob("*"):
        if arquivo.is_file() and not arquivo.is_symlink():
            caminho = str(arquivo.relative_to(ALVO))
            resultado[caminho] = calcular_hash(arquivo)

    return resultado


def criar_referencia():
    dados = coletar_arquivos()

    BASELINE.write_text(
        json.dumps(dados, indent=4),
        encoding="utf-8"
    )

    print("Referencia inicial criada.")
    print("Arquivos registrados:", len(dados))


def comparar():
    if not BASELINE.exists():
        print("Erro: crie primeiro a referencia inicial.")
        return

    anterior = json.loads(BASELINE.read_text(encoding="utf-8"))
    atual = coletar_arquivos()

    for nome in sorted(set(anterior) | set(atual)):
        if nome not in anterior:
            print("NOVO:", nome)
        elif nome not in atual:
            print("REMOVIDO:", nome)
        elif anterior[nome] != atual[nome]:
            print("ALTERADO:", nome)
        else:
            print("SEM ALTERACAO:", nome)


def gerar_relatorio():
    import contextlib
    import io

    saida = io.StringIO()

    with contextlib.redirect_stdout(saida):
        comparar()

    conteudo = saida.getvalue()

    relatorio = PASTA / "relatorio_integridade.txt"
    relatorio.write_text(
        "RELATORIO DE INTEGRIDADE - AULA 29\n\n" + conteudo,
        encoding="utf-8"
    )

    print("Relatorio criado:", relatorio)


if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in (
        "criar", "comparar", "relatorio"
    ):
        print("Uso: python monitor.py criar, comparar ou relatorio")

    elif sys.argv[1] == "criar":
        criar_referencia()

    elif sys.argv[1] == "comparar":
        comparar()

    elif sys.argv[1] == "relatorio":
        gerar_relatorio()