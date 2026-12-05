'''
Plotly Express - Gráfico de dispersão - px.scatter
Objetivo: analisar a relação entre a quantidade vendida 
e o faturamento.
Este será o gráfico mais importante para introduzir o 
K-Means.
'''
import pandas as pd #importa a biblioteca pandas
import plotly.express as px #importa a plotly

df = pd.read_csv("basededados/vendas_industriais_500.csv") #importa a base de dados
print(df.head())

fig = px.scatter(
    df,
    x="unidades_vendidas",
    y="faturamento_rs",
    color="produto",
    title="Quantidade vendida x Faturamento"
)

fig.show()
