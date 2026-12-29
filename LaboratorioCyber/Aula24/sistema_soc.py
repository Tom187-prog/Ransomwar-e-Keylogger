
from collections import Counter
from datetime import datetime

arquivo = "eventos.txt"
relatorio = "relatorio_soc.txt"

falhas = Counter()
sucessos = 0
alertas = []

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

linhas = [
    "RELATORIO DE SEGURANCA - SOC",
    f"Gerado em: {datetime.now()}",
    "",
    f"Total de falhas: {sum(falhas.values())}",
    f"Total de sucessos: {sucessos}",
    "",
    "ANALISE DE TENTATIVAS:"
]

for (usuario, origem), quantidade in falhas.items():
    linhas.append(
        f"Usuario: {usuario} | Origem: {origem} | Falhas: {quantidade}"
    )

    if quantidade >= 5:
        alerta = (
            f"ALERTA: possivel atividade automatizada "
            f"para {usuario}, origem {origem}"
        )
        alertas.append(alerta)

linhas.append("")
linhas.append("ALERTAS IDENTIFICADOS:")

if alertas:
    linhas.extend(alertas)
else:
    linhas.append("Nenhum alerta identificado.")

linhas.extend([
    "",
    "CONCLUSAO:",
    "Alertas indicam padroes suspeitos,",
    "mas nao comprovam invasao."
])

with open(relatorio, "w", encoding="utf-8") as f:
    f.write("\n".join(linhas))

print("Analise concluida.")
print("Relatorio criado:", relatorio)
print("Total de alertas:", len(alertas))
