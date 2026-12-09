'''
Exercício 2 – Indicadores de produção da base de dados 
usinagem
Calcule e apresente os seguintes indicadores industriais:
- Temperatura média de operação.
- Velocidade média de rotação.
- Tempo médio de ciclo.
- Temperatura máxima registrada.
- Quantidade total de peças produzidas.
- Quantidade total de peças defeituosas.
- Quantidade total de peças aprovadas.
- Percentual geral de peças defeituosas.
'''

import pandas as pd #importa a biblioteca pandas
import plotly.express as px #importa a plotly

df = pd.read_csv("basededados/usinagem.csv")
print(df.head())

# 1.  Temperatura média de operação
temp_media = df['temperatura_c'].mean()

# 2. Velocidade média de rotação
velocidade_media = df['rotacao_rpm'].mean()

# 3. Tempo médio de ciclo
tempo_medio = df['tempo_ciclo_min'].mean()

# 4. Temperatura máxima registrada
temp_max = df['temperatura_c'].max()

# 5. Quantidade total de peças produzidas
pecas_produzidas = df['pecas_produzidas'].sum()

# 6. Quantidade total de peças defeituosas
pecas_defeituosas = df['pecas_defeituosas'].sum()

# 7. Quantidade total de peças aprovadas
pecas_aprovadas = pecas_produzidas - pecas_defeituosas

# 8. Percentual geral de peças defeituosas
percentual_defeitos = (pecas_defeituosas / pecas_produzidas) * 100 if pecas_produzidas > 0 else 0


# Exibindo os resultados
print("---------------------------------------------"
        "--- Indicadores de produção (Usinagem) ---")
print(f"Temperatura média de operação: {temp_media:.2f} °C")
print(f"Velocidade média de rotação: {velocidade_media:.2f} RPM")
print(f"Tempo médio de ciclo: {tempo_medio:.2f} minutos")
print(f"Temperatura máxima registrada: {temp_max:.2f} °C")
print(f"Quantidade total de peças produzidas: {pecas_produzidas}")
print(f"Quantidade total de peças defeituosas: {pecas_defeituosas}")
print(f"Quantidade total de peças aprovadas: {pecas_aprovadas}")
print(f"Percentual geral de peças defeituosas: {percentual_defeitos:.2f} %")