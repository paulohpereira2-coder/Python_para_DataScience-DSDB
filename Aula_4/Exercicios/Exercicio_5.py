'''
Exercício 5 – Análise dos parâmetros de usinagem
Construa um gráfico de dispersão que permita analisar a relação 
entre a velocidade de rotação e a temperatura de operação das 
máquinas CNC.
Questão para análise: existe uma relação aparente 
entre o aumento da velocidade de rotação e a 
temperatura de operação?
Conceito: px.scatter().
'''

import pandas as pd #importa a biblioteca pandas
import plotly.express as px #importa a plotly

df = pd.read_csv("basededados/usinagem.csv")
print(df.head())

# Construindo o gráfico de dispersão
fig = px.scatter(
    df,
    x="rotacao_rpm",
    y="temperatura_c",
    color="maquina",
    title="Relação entre Velocidade de Rotação e Temperatura de Operação"
)

fig.show()

correlacao = df['rotacao_rpm'].corr(df['temperatura_c'])
print(f"Correlação entre velocidade de rotação e temperatura de operação: {correlacao:.2f}")


# Questão para análise: existe uma relação aparente 
# entre o aumento da velocidade de rotação e a 
# temperatura de operação?

# R. Não há relação linear aparente entre a velocidade de rotação e a temperatura de operação. 
# No gráfico de dispersão, os pontos aparecem dispersos sem tendência clara de subida ou 
# descida conforme a rotação aumenta, o que é confirmado pela correlação de -0,05, valor 
# muito próximo de zero (indicando ausência de relação linear relevante).