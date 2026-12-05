"""
Plotly Express
Utilizando a base de dados vendas_industriais
Importando as bibliotecas base e carregando a base de dados
"""

import pandas as pd #importa a biblioteca pandas
import plotly.express as px #importa a plotly

df = pd.read_csv("basededados/vendas_industriais_500.csv") #importa a base de dados

print(df.head())

'''
Plotly Express - Gráfico de barras
Gráfico de barras – px.bar()
Objetivo: identificar quais produtos geram maior faturamento 
para a empresa.
'''
dados = df.groupby("produto", as_index=False)["faturamento_rs"].sum()

fig = px.bar(
    dados,
    x="faturamento_rs",
    y="produto",
    color = "produto",
    title="Faturamento total por produto",
    text_auto=True
)
fig.show()

'''
Plotly Express - Gráfico de barras horizontal
Objetivo: Comparar a quantidade total de unidades 
vendidas por produto
'''

dados_1 = df.groupby("produto", as_index=False)["unidades_vendidas"].sum()

fig_2 = px.bar(
    dados_1,
    x="unidades_vendidas",
    y="produto",
    color = "produto",
    orientation = "h",
    title="Quantidade vendida por produto",
    text_auto=True
)
fig_2.show()


fig_3 = px.bar(
    dados_1,
    x="unidades_vendidas",
    y="produto",
    orientation = "h",
    title="Quantidade vendida por produto",
    color_discrete_sequence = ["blue"],
    text_auto=True
)
fig_3.show()


"""
Plotly Express - Gráfico de barras horizontal
Criando um dicionário de cores
"""

cores_produtos = {
    "CLP": "#2563EB",
    "Inversor de frequência": "#14B8A6",
    "Motor elétrico": "#F59E0B",
    "Produto A": "#8B5CF6",
    "Sencor indutivo": "#EF4444"
}

fig_4 = px.bar(
    dados_1,
    x="unidades_vendidas",
    y="produto",
    color="produto",
    orientation="h",
    title="Quantidade vendida por produto",
    color_discrete_map = cores_produtos,
    text_auto=True
)
fig_4.show()