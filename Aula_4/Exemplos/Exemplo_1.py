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
    x="produto",
    y="faturamento_rs",
    color = "produto",
    title="Faturamento total por produto",
    text_auto=True
)

#Alterando o tamanho da fonte do gráfico
fig.update_layout(
    title_font_size=26,
    xaxis_title_font_size=20,
    yaxis_title_font_size=20,
    xaxis_tickfont_size=16,
    yaxis_tickfont_size=16,
    legend_font_size=26,
    legend_title_font_size=26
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

'''
Plotly Express - Gráfico de setores - px.pie
Objetivo: identificar a participação percentual de cada 
produto no faturamento da empresa.
'''

# dados = df.groupby("produto", as_index=False)["faturamento_rs"].sum()

fig_5 = px.pie(
    dados,
    names="produto",
    values="faturamento_rs",
    title="Participação no faturamento"
)

fig_5.show()

'''
Plotly Express - Gráfico de rosca - Donut Chart
É uma variação do gráfico de setores, muito utilizada em dashboards 
empresariais.
'''
fig_6 = px.pie(
    dados_1,
    names="produto",
    values="unidades_vendidas",
    hole=0.5,
    title="Distribuição de unidades vendidas"
)

fig_6.show()
