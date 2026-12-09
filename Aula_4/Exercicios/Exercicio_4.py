'''
Exercício 4 – Análise da produção por turno
Calcule a quantidade total de peças produzidas e defeituosas em 
cada turno de trabalho.
Construa um gráfico de setores para representar a distribuição da 
produção por turno.
Calcule também o percentual de peças defeituosas de cada turno.
Questão para análise: qual turno apresentou a menor taxa de 
defeitos?
Conceitos: groupby(), sum(), criação de colunas e px.pie().
'''

import pandas as pd #importa a biblioteca pandas
import plotly.express as px #importa a plotly

df = pd.read_csv("basededados/usinagem.csv")
print(df.head())

# Agrupando os dados por turno e calculando a quantidade total de peças produzidas
producao_turno = df.groupby('turno', as_index=False)[
    ['pecas_produzidas', 'pecas_defeituosas']].sum()

# Calculando o percentual de peças defeituosas por turno
producao_turno['percentual_defeitos'] = (
    producao_turno['pecas_defeituosas'] / producao_turno['pecas_produzidas']) * 100

# Construindo o gráfico de setores
fig = px.pie(
    producao_turno,
    values='pecas_produzidas',
    names='turno',
    title='Distribuição da Produção por Turno'
)
fig.show()

fig_2 = px.pie(
    producao_turno,
    values='percentual_defeitos',
    names='turno',
    title='Percentual de Defeitos por Turno'
)
fig_2.show()

# Questão para análise: qual turno apresentou a menor taxa de 
# defeitos?
# R. O turno que apresentou a menor taxa de defeitos identificando pelo gráfico de setores do percentual de defeitos por turno.
# foi o turno da tarde com 4.38%

print(f"Turno com menor taxa de defeitos: {producao_turno.loc[producao_turno[
    'percentual_defeitos'].idxmin(), 'turno']} com {
    producao_turno['percentual_defeitos'].min():.2f}% de defeitos.")

