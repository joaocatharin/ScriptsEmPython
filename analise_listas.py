import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

lista1 = [10, 20, 30, 40, 50]
lista2 = [5, 15, 25, 35, 45]

# Criar un DataFrame a partir de las dos listas
df = pd.DataFrame({'Columna1': lista1, 'Columna2': lista2})
print("DataFrame original:")
print(df)

#Estatísticas
print(df.describe())
print(f"Correlação: {df['Columna1'].corr(df['Columna2'])}")

# Adicionar uma nova coluna com a soma das duas colunas
df['Soma'] = df['Columna1'] + df['Columna2']
df['Proporção'] = df['Columna1'] / df['Columna2']

df['Coluna1_Log'] = np.log(df['Columna1'])
df['Coluna2_Log'] = np.log(df['Columna2'])
print("\nDataFrame modificado:")
print(df)

# Gráficos de linha, scatter plot, histogramas
plt.plot(df['Columna1'], label='Columna1')
plt.plot(df['Columna2'], label='Columna2')
plt.title('Gráfico de Linha')
plt.legend()
plt.show()

#Função reutilizável para plotar histogramas
def analisar_dados(dataframe):
    return {
        'media': dataframe.mean(),
        'mediana': dataframe.median(),
        'desvio_padrao': dataframe.std(),
        'maximo': dataframe.max(),
        'minimo': dataframe.min()
    }
    
# Chamando a função para analisar os dados do DataFrame
analise = analisar_dados(df[['Columna1', 'Columna2', 'Soma', 'Proporção']])
print("\nAnálise dos dados:")
for chave, valor in analise.items():
    print(f"{chave}: \n{valor}\n")# Gráfico de dispersão
plt.scatter(df['Columna1'], df['Columna2'])
plt.title('Gráfico de Dispersão')
plt.xlabel('Columna1')
plt.ylabel('Columna2')
plt.show()

