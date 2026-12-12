# Criação de Dashboard com Streamlit
import streamlit as st
import pandas as pd
import plotly.express as px

from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

st.set_page_config(
    page_title="S&M Business Analytics",
    page_icon="📊",
    layout="wide"
)

# =====================================
# PERSONALIZAÇÃO CSS
# =====================================

st.markdown("""
<style>

    /* Título principal */
    h1 {
        color: #00BFFF !important;
    }

    /* Fundo dos indicadores */
    [data-testid="stMetric"] {
        background-color: #1E293B;
        padding: 20px;
        border-radius: 12px;
    }

    /* Valores dos indicadores */
    [data-testid="stMetricValue"] {
        color: #38BDF8 !important;
        font-size: 32px;
        font-weight: bold;
    }

    /* Títulos dos indicadores */
    [data-testid="stMetricLabel"] {
        color: #FFFFFF !important;
    }

</style>
""", unsafe_allow_html=True)

# =====================================
# PALETA DE CORES DOS GRÁFICOS
# =====================================

cores = [
    "#0072B2",  # azul forte
    "#E69F00",  # laranja/âmbar
    "#009E73",  # verde
    "#CC79A7",  # rosa/magenta suave
    "#56B4E9",  # azul claro
    "#D55E00",  # vermelho-alaranjado
]

# =====================================
# BARRA LATERAL
# =====================================

st.sidebar.title("UNISENAI")

st.sidebar.subheader("Pós-graduação")

st.sidebar.write("Data Science e Big Data na Indústria")

st.sidebar.divider()

st.sidebar.subheader("Disciplina")

st.sidebar.write("Python para Data Science")

st.sidebar.write("Professor: Daniel Vieira")

st.sidebar.write("Data: 12/12/2026")

st.sidebar.divider()

st.sidebar.subheader("Tecnologias utilizadas")

st.sidebar.markdown("""
- Python
- Pandas
- Plotly
- Streamlit
- Scikit-learn
""")

# =====================================
# ÁREA PRINCIPAL
# =====================================

st.title("S&M Business Analytics")

st.subheader("Dashboard de análise de máquinas industriais")

st.markdown("""
Esta aplicação tem como objetivo realizar a análise de dados
do comportamento de máquinas industriais, utilizando técnicas de visualização
de dados e aprendizado de máquina com o algoritmo K-Means.
""")

# =====================================
# CARREGAMENTO DA BASE DE DADOS
# =====================================

st.sidebar.divider()

st.sidebar.subheader("Configurações da análise")

arquivo = st.sidebar.file_uploader(
    "Selecione a base de máquinas industriais",
    type=["csv", "json"]
)

if arquivo is not None:

    # =====================================
    # LEITURA DO ARQUIVO
    # =====================================

    try:

        if arquivo.name.lower().endswith(".csv"):

            df = pd.read_csv(arquivo)

        elif arquivo.name.lower().endswith(".json"):

            df = pd.read_json(arquivo)

    except Exception as erro:

        st.error(f"Erro ao carregar o arquivo: {erro}")

        st.stop()

    # =====================================
    # VALIDAÇÃO DA BASE DE DADOS
    # =====================================

    colunas_necessarias = [
        "maquina",
        "turno",
        "producao_unidades",
        "vibracao_mm_s",
        "corrente_a",
        "temperatura_c",
        "status"
    ]

    if not set(colunas_necessarias).issubset(df.columns):

        st.error("A base não possui as colunas necessárias.")

        st.write("Colunas esperadas:", colunas_necessarias)

        st.stop()

    if df.empty:

        st.error("A base de dados está vazia.")

        st.stop()

    # Padronizar textos

    df["maquina"] = df["maquina"].astype(str).str.strip()
    df["turno"] = df["turno"].astype(str).str.strip()
    df["status"] = df["status"].astype(str).str.strip()

    # Converter colunas para valores numéricos

    colunas_numericas = [
        "producao_unidades",
        "vibracao_mm_s",
        "corrente_a",
        "temperatura_c"
    ]

    for coluna in colunas_numericas:

        df[coluna] = pd.to_numeric(
            df[coluna],
            errors="coerce"
        )

    # Verificar valores ausentes

    if df[colunas_necessarias].isnull().any().any():

        st.error("A base possui valores ausentes ou inválidos.")

        st.stop()

    # Preservar a base original

    df_original = df.copy()

    # =====================================
    # INFORMAÇÕES DO ARQUIVO
    # =====================================

    st.sidebar.success("Base carregada com sucesso!")

    st.sidebar.write(f"Arquivo: {arquivo.name}")

    st.sidebar.write(f"Registros: {len(df)}")

    st.sidebar.write(f"Colunas: {len(df.columns)}")

    st.sidebar.divider()

    # =====================================
    # FILTROS NA BARRA LATERAL
    # =====================================

    opcoes_turno = ["Todos"] + sorted(df["turno"].unique().tolist())

    turno = st.sidebar.selectbox(
        "Selecione o turno",
        opcoes_turno
    )

    opcoes_status = ["Todos"] + sorted(df["status"].unique().tolist())

    status = st.sidebar.selectbox(
        "Selecione o status",
        opcoes_status
    )

    # Limitar a quantidade de clusters

    X = df[["producao_unidades","vibracao_mm_s","corrente_a","temperatura_c"]]

    quantidade_distinta = len(X.drop_duplicates())

    max_clusters = min(6, quantidade_distinta)

    if max_clusters < 2:

        st.error("Não existem dados distintos suficientes para o K-Means.")

        st.stop()

    k = st.sidebar.slider(
        "Número de clusters",
        min_value=2,
        max_value=max_clusters,
        value=min(3, max_clusters)
    )

    df_turno = (
        df if turno == "Todos"
        else df[df["turno"] == turno].copy()
    )

    # =====================================
    # CÁLCULO DOS INDICADORES
    # =====================================

    qtd_maquinas = df_turno["maquina"].nunique()

    df_defeituosas = df_turno[df_turno["status"] == "Defeituosa"]
    qtd_defeituosas = df_defeituosas["maquina"].nunique()

    pct_defeituosas = (
        (qtd_defeituosas / qtd_maquinas) * 100
        if qtd_maquinas > 0 else 0.0
    )

    temp_media = df_turno["temperatura_c"].mean()
    corrente_media = df_turno["corrente_a"].mean()
    vibracao_media = df_turno["vibracao_mm_s"].mean()

    # =====================================
    # INDICADORES NA PARTE SUPERIOR
    # =====================================

    col1, col2, col3, col4, col5, col6 = st.columns(6)

    col1.metric(
        "Quantidade total de máquinas",
        f"{qtd_maquinas}"
    )

    col2.metric(
        "Máquinas defeituosas",
        f"{qtd_defeituosas}"
    )

    col3.metric(
        "% de máquinas defeituosas",
        f"{pct_defeituosas:.2f}%"
    )

    col4.metric(
        "Temperatura média",
        f"{temp_media:.2f} °C"
    )

    col5.metric(
        "Corrente elétrica média",
        f"{corrente_media:.2f} A"
    )

    col6.metric(
        "Vibração média",
        f"{vibracao_media:.2f} mm/s"
    )

    st.divider()

    # =====================================
    # TREINAR O MODELO K-MEANS (BASE COMPLETA)
    # =====================================

    scaler = StandardScaler()

    X_normalizado = scaler.fit_transform(X)

    modelo = KMeans(
        n_clusters=k,
        random_state=42,
        n_init=10
    )

    df["cluster"] = modelo.fit_predict(X_normalizado).astype(str)

    df_turno = (
        df if turno == "Todos"
        else df[df["turno"] == turno].copy()
    )


    # =====================================
    # ANÁLISE DE MÁQUINAS E PRODUÇÃO
    # =====================================

    st.subheader(f"Análise operacional - Turno: {turno}")

    # 1. Distribuição das máquinas por status (Pizza)
    maquinas_status = (
        df_turno.groupby("status", as_index=False)["maquina"]
        .nunique()
        .rename(columns={"maquina": "qtd_maquinas"})
    )

    fig_status_pizza = px.pie(
        maquinas_status,
        names="status",
        values="qtd_maquinas",
        color="status",
        color_discrete_sequence=cores,
        template="plotly_white",
        title="Distribuição das máquinas por status"
    )

    fig_status_pizza.update_traces(
        textinfo="label+percent+value"
    )

    fig_status_pizza.update_layout(
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        font_color="#31333F"
    )

    # =====================================
    # GRÁFICO POR TURNOS
    # =====================================

    producao_turno = df.groupby(
        "turno",
        as_index=False
    )["producao_unidades"].sum()

    fig_prod_turno = px.bar(
        producao_turno,
        x="turno",
        y="producao_unidades",
        color="turno",
        text_auto=True,
        color_discrete_sequence=cores,
        template="plotly_white",
        title="Produção total por turno - {turno}"
    )

    fig_prod_turno.update_layout(
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        font_color="#31333F"
    )

    col1, col2 = st.columns(2)

    col1.plotly_chart(
        fig_status_pizza,
        theme=None
    )

    col2.plotly_chart(
        fig_prod_turno,
        theme=None
    )

    # =====================================
    # Quantidade de máquinas por turno e status (Barras agrupadas)
    # =====================================
    
    maq_turno_status = (
        df.groupby(["turno", "status"], as_index=False)["maquina"]
        .nunique()
        .rename(columns={"maquina": "qtd_maquinas"})
    )

    fig_turno_status = px.bar(
        maq_turno_status,
        x="turno",
        y="qtd_maquinas",
        color="status",
        barmode="group",
        text_auto=True,
        color_discrete_sequence=cores,
        template="plotly_white",
        title="Quantidade de máquinas por turno e status"
    )

    fig_turno_status.update_layout(
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        font_color="#31333F"
    )

    # 4. Relação entre vibração e temperatura, diferenciando por status (Dispersão)
    fig_disp_status = px.scatter(
        df_turno,
        x="vibracao_mm_s",
        y="temperatura_c",
        color="status",
        hover_data=["maquina", "turno", "corrente_a", "producao_unidades"],
        color_discrete_sequence=cores,
        template="plotly_white",
        title="Relação entre vibração e temperatura por status"
    )

    fig_disp_status.update_layout(
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        font_color="#31333F"
    )

    col3, col4 = st.columns(2)

    col3.plotly_chart(
        fig_turno_status,
        theme=None
    )

    col4.plotly_chart(
        fig_disp_status,
        theme=None
    )

    # =====================================
    # MACHINE LEARNING - K-MEANS
    # =====================================

    st.divider()

    st.subheader("Agrupamento com K-Means")

    st.caption(
        "O agrupamento considera todos os registros "
        "da base de dados carregada."
    )

    # =====================================
    # MÉTODO DO COTOVELO
    # =====================================
    inercias = []

    limite_cotovelo = min(10, quantidade_distinta)

    for i in range(1, limite_cotovelo + 1):

        modelo_cotovelo = KMeans(
            n_clusters=i,
            random_state=42,
            n_init=10
        )

        modelo_cotovelo.fit(X_normalizado)

        inercias.append(modelo_cotovelo.inertia_)

    df_cotovelo = pd.DataFrame({
        "clusters": range(1, limite_cotovelo + 1),
        "inercia": inercias
    })

    fig_cotovelo = px.line(
        df_cotovelo,
        x="clusters",
        y="inercia",
        markers=True,
        color_discrete_sequence=cores,
        template="plotly_white",
        title="Método do cotovelo",
        labels={
            "clusters": "Número de clusters",
            "inercia": "Inércia"
        }
    )

    fig_cotovelo.add_vline(
        x=k,
        line_dash="dash",
        line_color="red",
        annotation_text=f"K = {k}"
    )

    fig_cotovelo.update_xaxes(dtick=1)

    fig_cotovelo.update_layout(
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        font_color="#31333F"
    )


    # =====================================
    # GRÁFICO DE DISPERSÃO
    # =====================================
    # 5. Relação entre vibração e temperatura, diferenciando por cluster (Dispersão)
    fig_disp_cluster = px.scatter(
        df,
        x="vibracao_mm_s",
        y="temperatura_c",
        color="cluster",
        hover_data=["maquina", "turno", "status", "corrente_a"],
        color_discrete_sequence=cores,
        template="plotly_white",
        title=f"Relação entre vibração e temperatura por cluster - K = {k}"
    )

    fig_disp_cluster.update_layout(
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        font_color="#31333F"
    )

    col5, col6 = st.columns(2)

    col5.plotly_chart(
        fig_cotovelo,
        theme=None
    )

    col6.plotly_chart(
        fig_disp_cluster,
        theme=None
    )

    # =====================================
    # GRÁFICO DE BARRAS
    # =====================================
    # 6. Quantidade de máquinas defeituosas e não defeituosas por cluster (Barras agrupadas)
    maq_cluster_status = (
        df.groupby(["cluster", "status"], as_index=False)["maquina"]
        .nunique()
        .rename(columns={"maquina": "qtd_maquinas"})
    )

    fig_cluster_status = px.bar(
        maq_cluster_status,
        x="cluster",
        y="qtd_maquinas",
        color="status",
        barmode="group",
        text_auto=True,
        color_discrete_sequence=cores,
        template="plotly_white",
        title="Quantidade de máquinas defeituosas e não defeituosas por cluster"
    )

    fig_cluster_status.update_layout(
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        font_color="#31333F"
    )

    st.plotly_chart(
        fig_cluster_status,
        theme=None
    )

    # =====================================
    # EXIBIR BASE DE DADOS
    # =====================================

    st.divider()

    with st.expander("Visualizar base de dados original"):

        st.dataframe(df_original)

    with st.expander("Visualizar resultados do agrupamento"):

        st.dataframe(df)

    # =====================================
    # EXPORTAR RESULTADOS DO K-MEANS
    # =====================================

    st.download_button(
        label="Baixar resultados do agrupamento",
        data=df.to_csv(index=False).encode("utf-8"),
        file_name="maquinas_agrupadas.csv",
        mime="text/csv"
    )

else:

    st.info(
        "Selecione uma base de máquinas industriais CSV ou JSON "
        "na barra lateral para iniciar a análise."
    )

# =====================================
# RODAPÉ
# =====================================

st.divider()

st.caption(
    "Python para Data Science | UNISENAI | 2026"
)