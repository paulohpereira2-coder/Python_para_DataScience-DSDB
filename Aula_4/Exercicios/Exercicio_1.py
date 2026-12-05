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
