import joblib
import pandas as pd
import streamlit as st

DATA_PATH = "dataset/laptop_price.csv"
MODEL_PATH = "model_laptop_kmeans.pkl"
FEATURES = ["Inches", "Ram_GB", "Weight_kg", "Cpu_GHz", "Price_euros"]

CLUSTER_INFO = {
    0: {
        "svg": '<polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"></polygon>',
        "nama": "Gaming & Workstation",
        "deskripsi": "Layar besar, RAM tinggi, bobot berat, harga premium.",
        "cocok_untuk": "Gaming berat, rendering 3D, video editing, dan komputasi berat.",
    },
    1: {
        "svg": '<rect x="2" y="3" width="20" height="14" rx="2" ry="2"></rect><line x1="2" y1="20" x2="22" y2="20"></line>',
        "nama": "Ultrabook & Portabel",
        "deskripsi": "Layar ringkas, bobot ringan, harga menengah-atas.",
        "cocok_untuk": "Mobilitas tinggi, kerja jarak jauh, dan penggunaan harian premium.",
    },
    2: {
        "svg": '<rect x="4" y="4" width="16" height="16" rx="2" ry="2"></rect><line x1="9" y1="9" x2="15" y2="9"></line><line x1="9" y1="13" x2="15" y2="13"></line><line x1="9" y1="17" x2="12" y2="17"></line>',
        "nama": "Everyday Notebook",
        "deskripsi": "Layar standar, spesifikasi seimbang, harga ekonomis.",
        "cocok_untuk": "Kuliah harian, kantor, browsing, dan dokumen.",
    },
}

@st.cache_data
def load_data(path: str):
    df = pd.read_csv(path, encoding="latin1")
    df["Ram_GB"] = df["Ram"].str.replace("GB", "", regex=False).astype(int)
    df["Weight_kg"] = df["Weight"].str.replace("kg", "", regex=False).astype(float)
    df["Cpu_GHz"] = df["Cpu"].str.extract(r"(\d+(?:\.\d+)?)GHz").astype(float)
    return df.drop_duplicates(subset=df.columns.difference(["laptop_ID"])).copy()

@st.cache_resource
def load_model(path: str):
    return joblib.load(path)

st.markdown("""
<div style="margin-bottom: 1.2rem;">
    <p style="color: #235347; font-size: 0.72rem; font-weight: 700; letter-spacing: 0.14em; text-transform: uppercase; margin: 0;">
        PREDIKSI &amp; REKOMENDASI
    </p>
    <h1 style="color: #163832; font-size: 1.9rem; font-weight: 800; margin: 0.15rem 0 0 0;">
        Cek Segmen Laptop
    </h1>
</div>
""", unsafe_allow_html=True)

try:
    df_clean = load_data(DATA_PATH)
    pipeline = load_model(MODEL_PATH)
except Exception as e:
    st.error(f"Gagal memuat data atau model: {e}")
    st.stop()

df_clean["Cluster"] = pipeline.predict(df_clean[FEATURES])

c1, c2, c3 = st.columns(3)
with c1:
    inches = st.number_input("Ukuran Layar (Inches)", min_value=10.0, max_value=19.0, value=14.0, step=0.1)
with c2:
    ram_gb = st.selectbox("RAM (GB)", [2, 4, 6, 8, 12, 16, 24, 32, 64], index=3)
with c3:
    weight_kg = st.number_input("Berat (kg)", min_value=0.5, max_value=5.0, value=1.5, step=0.1)

c4, c5, _ = st.columns(3)
with c4:
    cpu_ghz = st.number_input("CPU (GHz)", min_value=0.8, max_value=4.0, value=2.4, step=0.1)
with c5:
    price_euros = st.number_input("Harga (€)", min_value=100.0, max_value=7000.0, value=950.0, step=50.0)

st.markdown("<br>", unsafe_allow_html=True)
if st.button("Cek Segmen", type="primary"):
    input_df = pd.DataFrame([{
        "Inches": inches,
        "Ram_GB": ram_gb,
        "Weight_kg": weight_kg,
        "Cpu_GHz": cpu_ghz,
        "Price_euros": price_euros,
    }], columns=FEATURES)

    pred_cluster = int(pipeline.predict(input_df)[0])
    info = CLUSTER_INFO[pred_cluster]

    st.markdown(f"""
    <div style="
        background: linear-gradient(135deg, #163832 0%, #235347 100%);
        border: 1px solid #8EB69B;
        border-radius: 18px;
        padding: 1.6rem 1.8rem;
        color: #FFFFFF;
        margin: 1rem 0 1.5rem 0;
        display: flex;
        align-items: center;
        gap: 1.2rem;
    ">
        <div style="
            width: 52px; height: 52px; min-width: 52px;
            border-radius: 14px;
            background: rgba(255,255,255,0.12);
            border: 1px solid rgba(203,243,212,0.35);
            display: flex; align-items: center; justify-content: center;
        ">
            <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#FFFFFF" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                {info['svg']}
            </svg>
        </div>
        <div>
            <p style="color: #CBF3D4; font-size: 0.72rem; font-weight: 700; letter-spacing: 0.12em; text-transform: uppercase; margin: 0;">
                Cluster {pred_cluster}
            </p>
            <h2 style="color: #FFFFFF; font-size: 1.55rem; font-weight: 800; margin: 0.1rem 0 0.25rem 0;">
                {info['nama']}
            </h2>
            <p style="color: #E1EAE4; font-size: 0.88rem; margin: 0;">
                {info['deskripsi']} Ideal untuk: {info['cocok_untuk']}
            </p>
        </div>
    </div>
    """, unsafe_allow_html=True)

    sub = df_clean[df_clean["Cluster"] == pred_cluster].copy()
    sub["Selisih_Harga"] = (sub["Price_euros"] - price_euros).abs()
    rekomendasi = sub.sort_values("Selisih_Harga").head(6).reset_index(drop=True)

    st.markdown("##### Produk Serupa")
    for row_start in range(0, len(rekomendasi), 3):
        cols = st.columns(3)
        for idx, col in enumerate(cols):
            if row_start + idx < len(rekomendasi):
                item = rekomendasi.iloc[row_start + idx]
                with col:
                    st.markdown(f"""
                    <div class="emerald-card" style="margin-bottom: 1rem;">
                        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.45rem;">
                            <span style="font-size: 0.7rem; font-weight: 700; color: #235347; background: #EDF2EE; padding: 0.2rem 0.55rem; border-radius: 999px;">
                                {item['TypeName']}
                            </span>
                            <span style="font-size: 0.76rem; color: #556660; font-weight: 600;">
                                {item['Company']}
                            </span>
                        </div>
                        <h4 style="margin: 0 0 0.3rem 0; color: #163832; font-size: 0.96rem;">
                            {item['Product']}
                        </h4>
                        <p style="font-size: 0.78rem; color: #556660; margin: 0 0 0.85rem 0; line-height: 1.4;">
                            {item['Inches']}" &bull; {item['Ram']} &bull; {item['Weight']}<br>{item['Cpu']}
                        </p>
                        <span style="
                            display: inline-block;
                            background: #163832;
                            color: #CBF3D4;
                            font-weight: 700;
                            font-size: 0.84rem;
                            padding: 0.25rem 0.75rem;
                            border-radius: 999px;
                        ">
                            €{item['Price_euros']:,.2f}
                        </span>
                    </div>
                    """, unsafe_allow_html=True)