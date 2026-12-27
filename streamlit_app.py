import streamlit as st

st.set_page_config(
    page_title="LaptoSpec — Segmentasi Laptop",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', sans-serif;
    }

    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {background: transparent !important;}

    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #163832 0%, #0F2622 100%);
    }
    [data-testid="stSidebar"] * {
        color: #EDF2EE !important;
    }

    .stButton > button[kind="primary"] {
        background-color: #163832;
        color: #FFFFFF;
        border: 1px solid #8EB69B;
        border-radius: 999px;
        padding: 0.55rem 1.6rem;
        font-weight: 600;
        transition: all 0.2s ease;
    }
    .stButton > button[kind="primary"]:hover {
        background-color: #235347;
        border-color: #CBF3D4;
        transform: translateY(-1px);
    }

    .emerald-card {
        background: #FFFFFF;
        border: 1px solid #DCE6E0;
        border-radius: 16px;
        padding: 1.35rem;
        box-shadow: 0 4px 16px rgba(22, 56, 50, 0.04);
        height: 100%;
    }
    .icon-box {
        width: 40px;
        height: 40px;
        border-radius: 10px;
        background: #163832;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        margin-bottom: 0.85rem;
    }
</style>
""", unsafe_allow_html=True)

pg_home = st.Page("halaman_utama.py", title="Beranda",
                  icon=":material/home:", default=True)
pg_eda = st.Page("hal1-eda.py", title="EDA",
                 icon=":material/analytics:")
pg_pred = st.Page("hal2-prediksi.py", title="Segmentasi",
                  icon=":material/laptop_mac:")

pg = st.navigation([pg_home, pg_eda, pg_pred])

with st.sidebar:
    st.caption("K-Means Clustering (K=3)")

pg.run()
