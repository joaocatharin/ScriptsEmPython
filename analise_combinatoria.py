import pandas as pd
import numpy as np
import json
import random
import os

def analyze_megasena(file_path, start_concurso, end_concurso):
    # Carregamento dos dados ignorando cabeçalhos iniciais comuns em arquivos da Caixa
    df = pd.read_excel(file_path)
    if 'Concurso' not in df.columns:
        for i in range(10):
            temp_df = pd.read_excel(file_path, skiprows=i+1)
            if 'Concurso' in temp_df.columns:
                df = temp_df
                break
    
    # Filtragem e ordenação
    df = df[(df['Concurso'] >= start_concurso) & (df['Concurso'] <= end_concurso)]
    df = df.sort_values('Concurso')
    
    # Identificação das colunas de dezenas
    cols_dezenas = [c for c in df.columns if 'Bola' in str(c) or 'Dezena' in str(c)][:6]

    analysis_data = []
    prev_numbers = None
    
    for index, row in df.iterrows():
        current_numbers = sorted([int(row[c]) for c in cols_dezenas])
        if prev_numbers is not None:
            repeated = set(current_numbers).intersection(set(prev_numbers))
            evens = len([n for n in current_numbers if n % 2 == 0])
            consecutives = sum(1 for i in range(len(current_numbers)-1) if current_numbers[i+1] == current_numbers[i] + 1)
            
            analysis_data.append({
                'Concurso': int(row['Concurso']),
                'Repetidos': sorted(list(repeated)),
                'Qtd_Repetidos': len(repeated),
                'Pares': evens,
                'Soma': sum(current_numbers),
                'Consecutivos': consecutives
            })
        prev_numbers = current_numbers
    return pd.DataFrame(analysis_data)

def generate_lottery_games(num_games=10, numbers_per_game=6, max_number=60):
    """
    Gera jogos de loteria com números aleatórios.
    
    Args:
        num_games: Número de jogos a gerar (padrão: 10)
        numbers_per_game: Quantidade de números por jogo (padrão: 6)
        max_number: Valor máximo dos números (padrão: 60)
    
    Returns:
        DataFrame com os jogos gerados
    """
    games = []
    for game_num in range(1, num_games + 1):
        # Gera números únicos entre 1 e max_number
        numbers = sorted(random.sample(range(1, max_number + 1), numbers_per_game))
        games.append({
            'Jogo': game_num,
            'Números': numbers,
            'Números_Formatados': ' - '.join(map(str, numbers))
        })
    
    return pd.DataFrame(games)

# Execução e salvamento dos resultados
# Detectar o caminho do arquivo Mega-Sena.xlsx
downloads_path = os.path.expanduser('~/Downloads/Mega-Sena.xlsx')
output_path = os.path.expanduser('~/analise_resultados.csv')

if os.path.exists(downloads_path):
    df_analysis = analyze_megasena(downloads_path, 2200, 2960)
    df_analysis.to_csv(output_path, index=False)
    print(f"Análise concluída! Arquivo salvo em: {output_path}")
else:
    print(f"Erro: Arquivo não encontrado em {downloads_path}")
    print("Por favor, coloque o arquivo Mega-Sena.xlsx na pasta Downloads")

# Gerar 10 jogos de loteria
print("\n" + "="*50)
print("GERANDO 10 JOGOS DE LOTERIA")
print("="*50 + "\n")

df_games = generate_lottery_games(num_games=10, numbers_per_game=6, max_number=60)

# Exibir os jogos
for _, row in df_games.iterrows():
    print(f"Jogo {row['Jogo']:2d}: {row['Números_Formatados']}")

# Salvar em XLSX
games_output_path = os.path.expanduser('~/jogos_loteria.xlsx')
df_games[['Jogo', 'Números_Formatados']].to_excel(games_output_path, index=False)
print(f"\nJogos salvos em: {games_output_path}")
