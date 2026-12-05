
'''
Plotly Express - Gráfico de linhas múltiplas
'''

import pandas as pd #importa a biblioteca pandas
import plotly.express as px #importa a plotly

df = pd.read_csv("basededados/vendas_industriais_500.csv") #importa a base de dados
print(df.head())

dados = df.groupby(["mes","produto"], as_index= False)["faturamento_rs"].sum()
dados = dados.sort_values("mes")

fig = px.line(
    dados,
    x="mes",
    y="faturamento_rs",
    color="produto",
    markers=True,
    title="Evolução do faturamento por produto"
)

fig.show()