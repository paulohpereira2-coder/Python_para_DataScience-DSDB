
'''
Plotly Express - Gráfico de linhas - px.line
px.line()
Objetivo: acompanhar a evolução do 
faturamento ao longo do tempo.
Plotly Express
Utilizando a base de dados vendas_industriais
Importando as bibliotecas base e carregando a base de dados
'''

import pandas as pd #importa a biblioteca pandas
import plotly.express as px #importa a plotly

df = pd.read_csv("basededados/vendas_industriais_500.csv") #importa a base de dados

dados = df.groupby("mes", as_index= False)["faturamento_rs"].sum()

dados = dados.sort_values("mes")
print(df.head())

fig = px.line(
    dados,
    x="mes",
    y="faturamento_rs",
    markers=True, #o parametro markers = True permite exibir os pontos de 
    # cada observação da linha
    title="Evolução mensal do faturamento"
)

fig.show()