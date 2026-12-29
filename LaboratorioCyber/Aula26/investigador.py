
import csv
from collections import Counter

arquivo = "eventos.csv"

falhas = Counter()
tipos = Counter()
eventos = []

with open(arquivo, "r", encoding="utf-8-sig") as f:
    leitor = csv.DictReader(f)

    for linha in leitor:
        eventos.append(linha)
        tipos[linha["tipo"]] += 1

        if linha["tipo"] == "login_failure":
            chave = (linha["usuario"], linha["origem"])
            falhas[chave] += 1

print("=== LINHA DO TEMPO ===")

for evento in eventos:
    print(
        evento["horario"],
        evento["tipo"],
        evento["usuario"],
        evento["detalhe"]
    )

print("\n=== RESUMO DOS EVENTOS ===")

for tipo, quantidade in tipos.items():
    print(f"{tipo}: {quantidade}")

print("\n=== ALERTAS ===")

for (usuario, origem), quantidade in falhas.items():
    if quantidade >= 5:
        print(
            f"ALERTA: {usuario} teve {quantidade} falhas "
            f"da origem {origem}"
        )

if tipos["process_start"] > 0:
    print("INDICIO: processo iniciado")

if tipos["network_connection"] > 0:
    print("INDICIO: conexao de rede observada")

if tipos["file_encrypted"] > 0:
    print("INDICIO: arquivo com extensao ENC identificado")

print("\n=== CONCLUSAO ===")
print("Existem eventos suspeitos que precisam ser correlacionados.")
print("Os registros nao comprovam, isoladamente, uma invasao.")
