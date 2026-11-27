import pandas as pd
import matplotlib.pyplot as plt

dados = pd.read_csv("desempenho.csv")

print(dados)

# Frequência das avaliações
frequencia = dados["avaliacao"].value_counts()

# Proporção das avaliações
proporcao = dados["avaliacao"].value_counts(normalize=True) * 100

print("\nFrequência das avaliações:")
print(frequencia)

print("\nProporção das avaliações (%):")
print(proporcao.round(2))

# Estatísticas do tempo de resposta
print("\nEstatísticas do tempo de resposta:")

print("Média:", round(dados["tempo"].mean(), 2))
print("Mediana:", dados["tempo"].median())
print("Mínimo:", dados["tempo"].min())
print("Máximo:", dados["tempo"].max())

# Medidas de dispersão
print("Amplitude:", dados["tempo"].max() - dados["tempo"].min())
print("Variância:", round(dados["tempo"].var(), 2))
print("Desvio padrão:", round(dados["tempo"].std(), 2))

# Gráfico de linhas
tempo_medio = dados.groupby("data")["tempo"].mean()

plt.plot(tempo_medio.index, tempo_medio.values, marker="o")
plt.title("Evolução do tempo médio de resposta")
plt.xlabel("Data")
plt.ylabel("Tempo médio (ms)")
plt.grid()
plt.show()

# Histograma
plt.hist(dados["tempo"], bins=6, edgecolor="black")
plt.title("Distribuição dos tempos de resposta")
plt.xlabel("Tempo de resposta (ms)")
plt.ylabel("Frequência")
plt.show()

# Boxplot dos módulos
login = dados[dados["modulo"] == "Login"]["tempo"]
pedidos = dados[dados["modulo"] == "Pedidos"]["tempo"]
relatorios = dados[dados["modulo"] == "Relatórios"]["tempo"]

plt.boxplot([login, pedidos, relatorios])
plt.xticks([1, 2, 3], ["Login", "Pedidos", "Relatórios"])
plt.title("Tempo de resposta por módulo")
plt.ylabel("Tempo de resposta (ms)")
plt.grid(axis="y")
plt.show()

# Dispersão entre usuários e tempo de resposta
plt.scatter(dados["usuarios"], dados["tempo"])
plt.title("Usuários simultâneos x Tempo de resposta")
plt.xlabel("Usuários simultâneos")
plt.ylabel("Tempo de resposta (ms)")
plt.grid()
plt.show()

# Dispersão entre requisições e erros
plt.scatter(dados["requisicoes"], dados["erros"])
plt.title("Requisições x Quantidade de erros")
plt.xlabel("Quantidade de requisições")
plt.ylabel("Quantidade de erros")
plt.grid()
plt.show()

# Correlação entre as variáveis quantitativas
correlacao = dados[["usuarios", "requisicoes", "tempo", "erros"]].corr()

print("\nMatriz de correlação:")
print(correlacao.round(4))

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