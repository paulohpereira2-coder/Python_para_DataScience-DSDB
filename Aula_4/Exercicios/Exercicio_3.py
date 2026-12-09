'''
Exercício 3 – Produtividade por máquina
Agrupe os dados por máquina CNC e calcule a quantidade total de 
peças produzidas por cada equipamento.
Construa um gráfico de barras utilizando Plotly.
O gráfico deverá apresentar título, valores nas barras e uma cor 
diferente para cada máquina.
Questão para análise: qual máquina apresentou a maior produção 
total?
Conceitos: groupby(), sum() e px.bar().
'''

import pandas as pd #importa a biblioteca pandas
import plotly.express as px #importa a plotly

df = pd.read_csv("basededados/usinagem.csv")
print(df.head())

# Agrupando os dados por máquina e calculando a quantidade total de peças produzidas
produtividade_maquinas = df.groupby('maquina', as_index=False)[
    'pecas_produzidas'].sum()

# Construindo o gráfico de barras
fig = px.bar(
    produtividade_maquinas,
    x='maquina',
    y='pecas_produzidas',
    color='maquina',
    title='Produtividade por Máquina CNC',
    text_auto=True
)

fig.show()

# Questão para análise: qual máquina apresentou a maior produção total?
# R. A máquina com a maior produção total pode ser identificada 
# observando o gráfico de barras.
# CNC-02 com 3233 peças produzidas.