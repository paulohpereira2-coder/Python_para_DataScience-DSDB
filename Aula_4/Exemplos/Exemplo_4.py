'''
Plotly Express - Gráfico de área - px.area
Objetivo: Visualizar a contribuição de cada produto para o 
faturamento ao longo do tempo
Plotly Express - Gráfico de área - px.area
'''
import pandas as pd #importa a biblioteca pandas
import plotly.express as px #importa a plotly

df = pd.read_csv("basededados/vendas_industriais_500.csv") #importa a base de dados
print(df.head())

dados = df.groupby(["mes","produto"], as_index= False)["faturamento_rs"].sum()
dados = dados.sort_values("mes")

fig = px.area(
    dados,
    x="mes",
    y="faturamento_rs",
    color="produto",
    title="Composição do faturamento mensal"
)

fig.show()