
import pandas as pd
import matplotlib.pyplot as plt

# Leitura dos dados
dados = pd.read_csv("chamados.csv")

print(dados)

# Quantidade e proporção por categoria
print("\nQuantidade por categoria:")
print(dados["categoria"].value_counts())

print("\nProporção por categoria (%):")
print((dados["categoria"].value_counts(normalize=True) * 100).round(2))

# Quantidade e proporção por prioridade
print("\nQuantidade por prioridade:")
print(dados["prioridade"].value_counts())

print("\nProporção por prioridade (%):")
print((dados["prioridade"].value_counts(normalize=True) * 100).round(2))

# Estatísticas do tempo de atendimento
print("\nEstatísticas do tempo de atendimento:")
print("Média:", round(dados["tempo"].mean(), 2))
print("Mediana:", dados["tempo"].median())
print("Mínimo:", dados["tempo"].min())
print("Máximo:", dados["tempo"].max())
print("Amplitude:", dados["tempo"].max() - dados["tempo"].min())
print("Variância:", round(dados["tempo"].var(), 2))
print("Desvio padrão:", round(dados["tempo"].std(), 2))

# Tempo médio por categoria
print("\nTempo médio por categoria:")
print(dados.groupby("categoria")["tempo"].mean().round(2))

# Tempo médio por prioridade
print("\nTempo médio por prioridade:")
print(dados.groupby("prioridade")["tempo"].mean().round(2))

# Correlações
correlacao = dados[
    ["interacoes", "reaberturas", "tempo", "satisfacao"]
].corr()

print("\nMatriz de correlação:")
print(correlacao.round(4))

# Proporções específicas
alta = dados[dados["prioridade"] == "Alta"]
reabertos = dados[dados["reaberturas"] > 0]
acima_limite = dados[dados["tempo"] > 120]

print("\nProporções específicas:")
print("Alta prioridade:", round(len(alta) / len(dados) * 100, 2), "%")
print("Reabertos:", round(len(reabertos) / len(dados) * 100, 2), "%")
print("Acima de 120 minutos:", round(len(acima_limite) / len(dados) * 100, 2), "%")

# Seleção de uma amostra
amostra = dados.sample(n=5, random_state=42)

print("\nAmostra de 5 chamados:")
print(amostra)

# Identificação de outliers
q1 = dados["tempo"].quantile(0.25)
q3 = dados["tempo"].quantile(0.75)

iqr = q3 - q1

limite_inferior = q1 - 1.5 * iqr
limite_superior = q3 + 1.5 * iqr

outliers = dados[
    (dados["tempo"] < limite_inferior) |
    (dados["tempo"] > limite_superior)
]

print("\nIdentificação de outliers:")
print("Q1:", q1)
print("Q3:", q3)
print("IQR:", iqr)
print("Limite inferior:", limite_inferior)
print("Limite superior:", limite_superior)
print("Quantidade de outliers:", len(outliers))
print(outliers)

# Satisfação dos usuários
print("\nSatisfação média por situação:")
print("Chamados reabertos:", round(reabertos["satisfacao"].mean(), 2))
print("Sem reabertura:", round(dados[dados["reaberturas"] == 0]["satisfacao"].mean(), 2))

# ==============================
# DASHBOARD
# ==============================

fig, axs = plt.subplots(3, 2, figsize=(13, 12))

fig.suptitle("Dashboard - Análise de Chamados de Suporte", fontsize=16)

# Gráfico de chamados por categoria
categorias = dados["categoria"].value_counts()

axs[0, 0].bar(categorias.index, categorias.values)
axs[0, 0].set_title("Chamados por categoria")
axs[0, 0].set_ylabel("Quantidade")

# Gráfico de setores por prioridade
prioridades = dados["prioridade"].value_counts()

axs[0, 1].pie(
    prioridades.values,
    labels=prioridades.index,
    autopct="%1.1f%%"
)
axs[0, 1].set_title("Proporção por prioridade")

# Histograma
axs[1, 0].hist(dados["tempo"], bins=6, edgecolor="black")
axs[1, 0].set_title("Distribuição do tempo de atendimento")
axs[1, 0].set_xlabel("Tempo (minutos)")
axs[1, 0].set_ylabel("Frequência")

# Boxplot por prioridade
baixa = dados[dados["prioridade"] == "Baixa"]["tempo"]
media = dados[dados["prioridade"] == "Média"]["tempo"]
alta = dados[dados["prioridade"] == "Alta"]["tempo"]

axs[1, 1].boxplot([baixa, media, alta])
axs[1, 1].set_xticks([1, 2, 3])
axs[1, 1].set_xticklabels(["Baixa", "Média", "Alta"])
axs[1, 1].set_title("Tempo de atendimento por prioridade")
axs[1, 1].set_ylabel("Tempo (minutos)")

# Dispersão entre interações e tempo
axs[2, 0].scatter(dados["interacoes"], dados["tempo"])
axs[2, 0].set_title("Interações x Tempo de atendimento")
axs[2, 0].set_xlabel("Interações")
axs[2, 0].set_ylabel("Tempo (minutos)")
axs[2, 0].grid()

# Dispersão entre reaberturas e satisfação
axs[2, 1].scatter(dados["reaberturas"], dados["satisfacao"])
axs[2, 1].set_title("Reaberturas x Satisfação")
axs[2, 1].set_xlabel("Reaberturas")
axs[2, 1].set_ylabel("Satisfação")
axs[2, 1].grid()

plt.tight_layout()
plt.savefig("dashboard_chamados.png", dpi=150)
plt.show()

# Gráfico temporal de chamados
# Depende da data de abertura, ausente na base original.

if "data_abertura" in dados.columns:
    dados["data_abertura"] = pd.to_datetime(
        dados["data_abertura"], dayfirst=True
    )

    evolucao = dados.groupby("data_abertura").size()

    plt.plot(evolucao.index, evolucao.values, marker="o")
    plt.title("Evolução dos chamados")
    plt.xlabel("Data de abertura")
    plt.ylabel("Quantidade de chamados")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("evolucao_chamados.png")
    plt.show()
else:
    print("\nGráfico temporal indisponível: base sem data de abertura.")
