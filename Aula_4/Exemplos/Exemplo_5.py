'''
Plotly Express - Gráfico histograma - px.histogram
'''
import pandas as pd #importa a biblioteca pandas
import plotly.express as px #importa a plotly

df = pd.read_csv("basededados/vendas_industriais_500.csv") #importa a base de dados
print(df.head())

fig = px.histogram(
    df,
    x="unidades_vendidas",
    nbins=20,
    title="Distribuição das quantidades vendidas"
)

fig.show()


fig_1 = px.histogram(
    df, 
    x="unidades_vendidas",
    color="produto",
    nbins=20,
    barmode="overlay",
    opacity=0.7,
    title="Distribuição das vendas por produto"
)

fig_1.show()