import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

#Função reutilizável para plotar histogramas
def analisar_dados(dataframe):
    return {
        'media': dataframe.mean(),
        'mediana': dataframe.median(),
        'desvio_padrao': dataframe.std(),
        'maximo': dataframe.max(),
        'minimo': dataframe.min()
    }

temperatura = pd.DataFrame({
    'Dia': ['Seg', 'Ter', 'Qua', 'Qui', 'Sex', 'Sab', 'Dom'],
    'Temperatura_Min': [15, 16, 14, 17, 18, 19, 20],
    'Temperatura_Max': [28, 30, 26, 31, 32, 33, 34]
})

#Adicionar coluna de temperatura média por dia
temperatura['Temperatura_Media'] = (temperatura['Temperatura_Min'] + temperatura['Temperatura_Max']) / 2

print("\n=== Temperatura por Dia ===")
print(temperatura.to_string(index=False))

print("\n=== Análise Geral de Temperatura ===")
print(analisar_dados(temperatura[['Temperatura_Min', 'Temperatura_Max']]))

#Gráfico de temperatura
plt.figure(figsize=(10, 6))
dias = temperatura['Dia']
x = np.arange(len(dias))
width = 0.25

plt.plot(dias, temperatura['Temperatura_Min'], marker='o', linewidth=2, markersize=8, label='Temperatura Mínima')
plt.plot(dias, temperatura['Temperatura_Max'], marker='s', linewidth=2, markersize=8, label='Temperatura Máxima')
plt.plot(dias, temperatura['Temperatura_Media'], marker='^', linewidth=2, markersize=8, label='Temperatura Média', linestyle='--')

plt.xlabel('Dias da Semana')
plt.ylabel('Temperatura (°C)')
plt.title('Variação de Temperatura na Semana')
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()