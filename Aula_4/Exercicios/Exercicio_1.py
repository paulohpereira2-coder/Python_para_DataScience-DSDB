'''
Exercício 1 – Importação e exploração dos dados
Desenvolva um programa em Python capaz de:
- Importar o arquivo usinagem utilizando Pandas.
- Exibir os dez primeiros registros.
- Exibir a quantidade de linhas e colunas.
- Identificar os tipos de dados.
- Verificar a existência de valores nulos.
- Apresentar um resumo estatístico.
Conceitos: read_csv(), head(), shape, info(), isnull() e 
describe()
Para calcular a taxa de defeitos por máquina

taxa de defeitos =  
                (total de peças defeituosas/total de peças produzidas) x 100
'''
import pandas as pd #importa a biblioteca pandas
import plotly.express as px #importa a plotly

# 1. Importar o arquivo usinagem utilizando Pandas.
df = pd.read_csv("basededados/usinagem.csv") #importa a base de dados

# 2. Exibir os dez primeiros registros
print("--- 10 primeiros registros ---")
print(df.head(10)) #exibe os 10 primeiros registros

# 3. Exibir a quantidade de linhas e colunas
print("\n--- Quantidade de linhas e colunas ---")
print(f"Linhas: {df.shape[0]} | Colunas: {df.shape[1]}")

# 4. Identificar os tipos de dados
print("\n--- Tipos de dados ---")
print(df.info())

# 5. Verificar a existência de valores nulos
print("\n--- Valores nulos ---")
print(df.isnull().sum())

# 6. Apresentar um resumo estatístico
print("\n--- Resumo estatístico ---")
print(df.describe())

# 7. Calcular a taxa de defeitos por máquina
print("\n--- Taxa de defeitos por máquina ---")
maquinas =  df.groupby('maquina', as_index=False)[
                        ['pecas_produzidas', 'pecas_defeituosas']
            ].sum()
print(maquinas)

maquinas['Taxa_Defeitos'] = (maquinas['pecas_defeituosas'] / maquinas['pecas_produzidas']) * 100

print("n--- Taxa de defeitos por máquina ---")
print(maquinas)