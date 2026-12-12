import pandas as pd
import plotly.express as px
import streamlit as st
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

# 1. Importar o arquivo usinagem utilizando Pandas.
df = pd.read_csv("basededados/maquinas_industriais_100.csv") #importa a base de dados

print(df.head(10)) #exibe os 10 primeiros registros






