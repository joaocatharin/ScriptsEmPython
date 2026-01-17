import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


# Função reutilizável para análise de dados estatísticos
def analisar_dados(dataframe):
    """Calcula estatísticas descritivas para um dataframe."""
    if dataframe.empty:
        print("Erro: DataFrame vazio")
        return None
    
    return {
        'media': dataframe.mean(),
        'mediana': dataframe.median(),
        'desvio_padrao': dataframe.std(),
        'maximo': dataframe.max(),
        'minimo': dataframe.min()
    }


# Dados de vendas mensais
vendas_mensais = [200, 220, 250, 270, 300, 320, 350, 370, 400, 420, 450, 480]
meses = list(range(1, 13))
produtos = pd.DataFrame({
    'Produto': ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J'],
    'Quantidade': [15, 8, 22, 12, 30, 25, 18, 10, 5, 28],
    'Preco': [100, 150, 80, 200, 50, 120, 90, 300, 400, 60]
})
print("\nAnálise de Vendas:")
print(produtos.describe())
print("\nVendas Mensais:", vendas_mensais)

# Análise estatística dos produtos
analise = analisar_dados(produtos[['Quantidade', 'Preco']])
if analise:
    print("\nEstatísticas dos Produtos:")
    print(analise)

# Gráfico de vendas mensais
plt.figure(figsize=(10, 6))
plt.bar(meses, vendas_mensais, color='steelblue')
plt.title('Vendas Mensais')
plt.xlabel('Mês')
plt.ylabel('Vendas')
plt.grid(axis='y', alpha=0.3)
plt.tight_layout()
#plt.savefig('vendas_mensais.png')  # Salva em arquivo
print("\nGráfico salvo como 'vendas_mensais.png'")
plt.show()