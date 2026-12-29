
from collections import Counter

arquivo = "eventos.txt"

falhas = Counter()
sucessos = 0

with open(arquivo, "r", encoding="utf-8") as f:
    for linha in f:
        partes = linha.split()

        if len(partes) < 4:
            continue

        usuario = partes[1].split("=")[1]
        resultado = partes[2].split("=")[1]
        origem = partes[3].split("=")[1]

        if resultado == "falha":
            falhas[(usuario, origem)] += 1

        elif resultado == "sucesso":
            sucessos += 1

print("=== DETECTOR DE FORCA BRUTA ===")

for (usuario, origem), quantidade in falhas.items():

    if quantidade >= 5:
        classificacao = "ALERTA ALTO"
    elif quantidade >= 2:
        classificacao = "ALERTA MODERADO"
    else:
        classificacao = "SEM ALERTA"

    print(f"\nUsuario: {usuario}")
    print(f"Origem: {origem}")
    print(f"Falhas: {quantidade}")
    print(f"Classificacao: {classificacao}")

print("\nTotal de sucessos:", sucessos)
print("Analise finalizada.")
