import streamlit as st
import pandas as pd

# =========================
# CONFIGURAÇÃO DOS NOMES DE COLUNAS
# (ajuste aqui de acordo com o seu .parquet)
# =========================
COL_ARTISTA = "Artist"
COL_MUSICA = "Track"
COL_SPOTIFY = "Stream"
COL_YOUTUBE = "Views"
COL_YT_URL = "Url_youtube"

ARQUIVO_DADOS = "Dados_Artistas.parquet"  # nome do arquivo que você vai importar

# =========================
# CONFIG STREAMLIT
# =========================
st.set_page_config(
    page_title="DJ Wilck - As mais tocadas",
    page_icon="🎧",
    layout="wide",
)

# =========================
# CARREGAR DADOS (PARQUET)
# =========================
@st.cache_data
def load_data():
    # IMPORTANTE: precisa ter pyarrow instalado:
    # pip install pyarrow
    df = pd.read_parquet(ARQUIVO_DADOS)
    return df

df = load_data()

# Opcional: ajuda para enxergar o que veio do parquet
with st.expander("👀 Ver amostra dos dados brutos"):
    st.dataframe(df.head())

# =========================
# ESTILOS GERAIS (CSS)
# =========================
st.markdown(
    """
    <style>
    body {
        background-color: #050816;
    }
    .main-title {
        font-size: 2.4rem;
        font-weight: 800;
        margin-bottom: 0.2rem;
    }
    .main-subtitle {
        font-size: 1.1rem;
        color: #d1d5db;
        margin-bottom: 1.5rem;
    }
    .music-card {
        background: linear-gradient(135deg, #111827 0%, #020617 100%);
        border-radius: 18px;
        padding: 1.5rem;
        border: 1px solid #1f2933;
        box-shadow: 0 10px 30px rgba(0,0,0,0.4);
        margin-bottom: 1rem;
    }
    .music-title {
        font-size: 1.3rem;
        font-weight: 700;
        color: #ecfeff;
        margin-bottom: 0.3rem;
    }
    .music-artist {
        font-size: 0.95rem;
        color: #9ca3af;
        margin-bottom: 0.8rem;
    }
    .metric-label {
        font-size: 0.80rem;
        letter-spacing: 0.06em;
        text-transform: uppercase;
        color: #9ca3af;
        margin-bottom: 0.2rem;
    }
    .metric-value-spotify {
        font-size: 1.1rem;
        font-weight: 700;
        color: #22c55e; /* verde Spotify */
    }
    .metric-value-youtube {
        font-size: 1.1rem;
        font-weight: 700;
        color: #ef4444; /* vermelho YouTube */
    }
    .metric-value-count {
        font-size: 1.1rem;
        font-weight: 700;
        color: #38bdf8;
    }
    .logo-box {
        text-align: center;
        margin-bottom: 1.2rem;
    }
    .sidebar-title {
        font-weight: 700;
        font-size: 1.0rem;
        margin-top: 0.5rem;
        margin-bottom: 0.4rem;
    }
    hr {
        border: 0;
        border-top: 1px solid #1f2937;
        margin: 1.5rem 0;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# =========================
# CABEÇALHO PRINCIPAL
# =========================
st.markdown(
    """
    <div class="main-title">DJ Wilck 🎧 - As mais tocadas no Spotify e YouTube</div>
    <div class="main-subtitle">
        Bem-vindo à rádio do <b>DJ Wilckzão</b>!  
        Aqui você confere as faixas mais estouradas, com estatísticas em tempo real de Spotify e YouTube.
    </div>
    """,
    unsafe_allow_html=True,
)

# =========================
# SIDEBAR – FILTROS
# =========================
with st.sidebar:
    st.markdown("### 🎛 Filtros")

    # Logo (troque o arquivo se quiser)
    st.markdown('<div class="logo-box">', unsafe_allow_html=True)
    st.image("logo_dj_wilck.png", caption="DJ Wilck Productions", use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown('<div class="sidebar-title">Artista</div>', unsafe_allow_html=True)
    artistas = sorted(df[COL_ARTISTA].unique())

    artista_selecionado = st.selectbox(
        "Selecione um artista",
        options=["Todos"] + artistas,
        index=0,
        label_visibility="collapsed"
    )

# =========================
# APLICAR FILTROS
# =========================
if artista_selecionado != "Todos":
    df_filtrado = df[df[COL_ARTISTA] == artista_selecionado].copy()
else:
    df_filtrado = df.copy()

# =========================
# ESTATÍSTICAS DO ARTISTA
# =========================
total_musicas = len(df_filtrado)
total_streams_spotify = df_filtrado[COL_SPOTIFY].sum()
total_views_youtube = df_filtrado[COL_YOUTUBE].sum()

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown('<div class="metric-label">Total de músicas</div>', unsafe_allow_html=True)
    st.markdown(
        f'<div class="metric-value-count">{total_musicas:,}</div>',
        unsafe_allow_html=True,
    )

with col2:
    st.markdown('<div class="metric-label">Total de streams (Spotify)</div>', unsafe_allow_html=True)
    st.markdown(
        f'<div class="metric-value-spotify">{int(total_streams_spotify):,}</div>',
        unsafe_allow_html=True,
    )

with col3:
    st.markdown('<div class="metric-label">Total de views (YouTube)</div>', unsafe_allow_html=True)
    st.markdown(
        f'<div class="metric-value-youtube">{int(total_views_youtube):,}</div>',
        unsafe_allow_html=True,
    )

st.markdown("---")

# =========================
# LISTAGEM DAS MÚSICAS
# =========================
st.markdown("## 🎶 Músicas")

if df_filtrado.empty:
    st.info("Nenhuma música encontrada para esse filtro.")
else:
    for _, row in df_filtrado.iterrows():
        st.markdown('<div class="music-card">', unsafe_allow_html=True)

        # Título e artista
        st.markdown(
            f"""
            <div class="music-title">{row[COL_MUSICA]}</div>
            <div class="music-artist">Artista: {row[COL_ARTISTA]}</div>
            """,
            unsafe_allow_html=True,
        )

        # Métricas em colunas
        c1, c2, c3 = st.columns([1, 1, 1.2])

        with c1:
            st.markdown('<div class="metric-label">Streams no Spotify</div>', unsafe_allow_html=True)
            st.markdown(
                f'<div class="metric-value-spotify">{int(row[COL_SPOTIFY]):,}</div>',
                unsafe_allow_html=True,
            )

        with c2:
            st.markdown('<div class="metric-label">Views no YouTube</div>', unsafe_allow_html=True)
            st.markdown(
                f'<div class="metric-value-youtube">{int(row[COL_YOUTUBE]):,}</div>',
                unsafe_allow_html=True,
            )

        with c3:
            st.markdown('<div class="metric-label">Link do Vídeo</div>', unsafe_allow_html=True)
            st.markdown(
                f'<a href="{row[COL_YT_URL]}" target="_blank">Abrir no YouTube ▶️</a>',
                unsafe_allow_html=True,
            )

        # Player integrado
        st.video(row[COL_YT_URL])

        st.markdown("</div>", unsafe_allow_html=True)
        st.markdown("<hr/>", unsafe_allow_html=True)
