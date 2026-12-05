'''
Plotly Express - Gráfico boxplot - px.box
Objetivo: analisar a dispersão do faturamento de cada produto e 
identificar possíveis outliers.
'''

import pandas as pd #importa a biblioteca pandas
import plotly.express as px #importa a plotly

df = pd.read_csv("basededados/vendas_industriais_500.csv") #importa a base de dados
print(df.head())

fig = px.box(
    df,
    x="produto",
    y="faturamento_rs",
    color="produto",
    points="outliers",
    title="Distribuição do faturamento por produto"
)

fig.show()

