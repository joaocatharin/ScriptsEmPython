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


#Dados de notas dos alunos
alunos = pd.DataFrame({
    'Nome': ['Ana', 'Bruno', 'Carlos', 'Diana', 'Edu'],
    'Matematica': [85, 92, 78, 88, 95],
    'Portugues': [80, 88, 82, 90, 92],
    'Historia': [75, 85, 80, 87, 89]
})
# Adicionar coluna de média por aluno
alunos['Media'] = alunos[['Matematica', 'Portugues', 'Historia']].mean(axis=1)

print("\n=== Notas dos Alunos ===")
print(alunos.to_string(index=False))

print("\n=== Análise Geral de Notas ===")
print(analisar_dados(alunos[['Matematica', 'Portugues', 'Historia']]))

# Gráfico de notas por aluno
plt.figure(figsize=(10, 6))
x = np.arange(len(alunos['Nome']))
width = 0.25

plt.bar(x - width, alunos['Matematica'], width, label='Matemática')
plt.bar(x, alunos['Portugues'], width, label='Português')
plt.bar(x + width, alunos['Historia'], width, label='História')

plt.xlabel('Alunos')
plt.ylabel('Notas')
plt.title('Desempenho dos Alunos por Disciplina')
plt.xticks(x, alunos['Nome'])
plt.legend()
plt.grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.show()
