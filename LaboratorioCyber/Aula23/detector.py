from collections import Counter

arquivo = "eventos.txt"

falhas = Counter()
sucessos = 0

with open(arquivo, "r", encoding="utf-8") as f:
    for linha in f:
        if "resultado=falha" in linha:
            partes = linha.split()
            usuario = partes[1].split("=")[1]
            origem = partes[3].split("=")[1]
            falhas[(usuario, origem)] += 1

        elif "resultado=sucesso" in linha:
            sucessos += 1

print("=== RELATORIO DE AUTENTICACAO ===")

for (usuario, origem), quantidade in falhas.items():
    print(f"Usuario: {usuario}")
    print(f"Origem: {origem}")
    print(f"Falhas: {quantidade}")

    if quantidade >= 5:
        print("ALERTA: possivel tentativa automatizada")

print(f"\nTotal de sucessos: {sucessos}")
