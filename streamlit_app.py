import streamlit as st

st.set_page_config(
    page_title="LaptoSpec — Segmentasi Laptop",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Inisialisasi state tema (default: Terang)
if "dark_mode" not in st.session_state:
    st.session_state.dark_mode = False

pg_home = st.Page("halaman_utama.py", title="Beranda",
                  icon=":material/home:", default=True)
pg_eda = st.Page("hal1-eda.py", title="EDA", icon=":material/analytics:")
pg_pred = st.Page("hal2-prediksi.py", title="Segmentasi",
                  icon=":material/laptop_mac:")

pg = st.navigation([pg_home, pg_eda, pg_pred])

# Tombol toggle Gelap / Terang di sidebar
with st.sidebar:
    dark_mode = st.toggle("Mode Gelap", value=st.session_state.dark_mode)
    st.session_state.dark_mode = dark_mode
    st.caption("**LaptoSpec**")
    st.caption("K-Means Clustering (K=3)")

# Palet warna dinamis sesuai mode
if st.session_state.dark_mode:
    bg_app = "#0B1917"
    text_main = "#EDF2EE"
    text_muted = "#A8BDB3"
    card_bg = "#122622"
    card_border = "#235347"
    heading_color = "#CBF3D4"
else:
    bg_app = "#F9F7F2"
    text_main = "#163832"
    text_muted = "#4A5D55"
    card_bg = "#FFFFFF"
    card_border = "#DCE6E0"
    heading_color = "#163832"

st.markdown(f"""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {{
        font-family: 'Plus Jakarta Sans', sans-serif;
    }}

    .stApp {{
        background-color: {bg_app};
        color: {text_main};
    }}

    .stApp h1, .stApp h2, .stApp h3, .stApp h4, .stApp h5, .stApp label, .stApp [data-testid="stMetricValue"] {{
        color: {heading_color} !important;
    }}
    .stApp p, .stApp [data-testid="stMetricLabel"] {{
        color: {text_muted};
    }}

    #MainMenu {{visibility: hidden;}}
    footer {{visibility: hidden;}}
    header {{background: transparent !important;}}

    [data-testid="stSidebar"] {{
        background: linear-gradient(180deg, #163832 0%, #0F2622 100%);
    }}
    [data-testid="stSidebar"] * {{
        color: #EDF2EE !important;
    }}

    .stButton > button[kind="primary"] {{
        background-color: #163832;
        color: #FFFFFF;
        border: 1px solid #8EB69B;
        border-radius: 999px;
        padding: 0.55rem 1.6rem;
        font-weight: 600;
        transition: all 0.2s ease;
    }}
    .stButton > button[kind="primary"]:hover {{
        background-color: #235347;
        border-color: #CBF3D4;
        transform: translateY(-1px);
    }}

    .emerald-card {{
        background: {card_bg};
        border: 1px solid {card_border};
        border-radius: 16px;
        padding: 1.35rem;
        box-shadow: 0 4px 16px rgba(0, 0, 0, 0.08);
        height: 100%;
    }}
    .emerald-card h4 {{
        color: {heading_color} !important;
    }}
    .emerald-card p {{
        color: {text_muted} !important;
    }}

    .icon-box {{
        width: 40px;
        height: 40px;
        border-radius: 10px;
        background: #163832;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        margin-bottom: 0.85rem;
    }}
</style>
""", unsafe_allow_html=True)

pg.run()
