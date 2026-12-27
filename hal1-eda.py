import joblib
import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import silhouette_score

DATA_PATH = "dataset/laptop_price.csv"
MODEL_PATH = "model_laptop_kmeans.pkl"
FEATURES = ["Inches", "Ram_GB", "Weight_kg", "Cpu_GHz", "Price_euros"]

CLUSTER_LABELS = {
    0: "Gaming & Workstation",
    1: "Ultrabook & Portabel",
    2: "Everyday Notebook",
}


@st.cache_data
def load_data(path: str):
    df = pd.read_csv(path, encoding="latin1")
    df["Ram_GB"] = df["Ram"].str.replace("GB", "", regex=False).astype(int)
    df["Weight_kg"] = df["Weight"].str.replace(
        "kg", "", regex=False).astype(float)
    df["Cpu_GHz"] = df["Cpu"].str.extract(r"(\d+(?:\.\d+)?)GHz").astype(float)
    df_clean = df.drop_duplicates(
        subset=df.columns.difference(["laptop_ID"])).copy()
    return df, df_clean


@st.cache_resource
def load_model(path: str):
    return joblib.load(path)


st.markdown("""
<div style="margin-bottom: 1.2rem;">
    <h1 style="color: #163832; font-size: 2rem; font-weight: 800; margin: 0;">
        Exploratory Data Analysis
    </h1>
    <p style="color: #4A5D55; font-size: 0.92rem; margin: 0.25rem 0 0 0;">
        Eksplorasi dataset spesifikasi dan harga laptop (setelah pembersihan duplikat)
    </p>
</div>
""", unsafe_allow_html=True)

try:
    df_raw, df_clean = load_data(DATA_PATH)
    pipeline = load_model(MODEL_PATH)
except FileNotFoundError as e:
    st.error(f"File tidak ditemukan: {e}")
    st.stop()

df_clean["Cluster"] = pipeline.predict(df_clean[FEATURES])
df_clean["Segmen"] = df_clean["Cluster"].map(CLUSTER_LABELS)
X_scaled = pipeline.named_steps["scaler"].transform(df_clean[FEATURES])
sil_km3 = silhouette_score(X_scaled, df_clean["Cluster"])

m1, m2, m3, m4, m5 = st.columns(5)
m1.metric("Data Awal", f"{len(df_raw):,}")
m2.metric("Data Bersih", f"{len(df_clean):,}")
m3.metric("Atribut", f"{len(FEATURES)}")
m4.metric("Rata-rata Harga", f"€{df_clean['Price_euros'].mean():,.0f}")
m5.metric("Silhouette (K=3)", f"{sil_km3:.4f}")

st.markdown("#### Sampel Data Laptop")
st.dataframe(df_clean[FEATURES].head(
    5), use_container_width=True, hide_index=True)

st.markdown("#### Statistik Deskriptif")
st.dataframe(df_clean[FEATURES].describe().round(2), use_container_width=True)

st.markdown("---")

c1, c2 = st.columns(2)
with c1:
    st.markdown("##### Distribusi Harga (€)")
    fig1, ax1 = plt.subplots(figsize=(6, 3.8))
    fig1.patch.set_facecolor("#F9F7F2")
    ax1.set_facecolor("#FFFFFF")
    sns.histplot(df_clean["Price_euros"], bins=30,
                 kde=True, color="#235347", ax=ax1)
    ax1.set_xlabel("Harga (€)")
    ax1.set_ylabel("Jumlah")
    st.pyplot(fig1)

with c2:
    st.markdown("##### Tipe Laptop")
    fig2, ax2 = plt.subplots(figsize=(6, 3.8))
    fig2.patch.set_facecolor("#F9F7F2")
    ax2.set_facecolor("#FFFFFF")
    order = df_clean["TypeName"].value_counts().index
    sns.countplot(data=df_clean, y="TypeName",
                  order=order, color="#163832", ax=ax2)
    ax2.set_xlabel("Jumlah")
    ax2.set_ylabel("")
    st.pyplot(fig2)

c3, c4 = st.columns(2)
with c3:
    st.markdown("##### Korelasi Fitur")
    fig3, ax3 = plt.subplots(figsize=(6, 4))
    fig3.patch.set_facecolor("#F9F7F2")
    sns.heatmap(df_clean[FEATURES].corr(), annot=True,
                fmt=".2f", cmap="YlGn", ax=ax3)
    st.pyplot(fig3)

with c4:
    st.markdown("##### RAM vs Harga per Segmen")
    fig4, ax4 = plt.subplots(figsize=(6, 4))
    fig4.patch.set_facecolor("#F9F7F2")
    ax4.set_facecolor("#FFFFFF")
    palette = {
        "Gaming & Workstation": "#163832",
        "Ultrabook & Portabel": "#8EB69B",
        "Everyday Notebook": "#C8A96B",
    }
    sns.scatterplot(
        data=df_clean, x="Ram_GB", y="Price_euros",
        hue="Segmen", palette=palette, alpha=0.75, ax=ax4
    )
    ax4.set_xlabel("RAM (GB)")
    ax4.set_ylabel("Harga (€)")
    ax4.legend(title="", fontsize=8)
    st.pyplot(fig4)

st.markdown("---")
st.caption(
    "**Catatan:** Sebanyak 28 data duplikat telah dihapus sehingga tersisa 1.275 data bersih tanpa missing value. "
    "Korelasi terkuat terdapat pada **Inches vs Weight_kg (0,83)** dan **Ram_GB vs Price_euros (0,74)**, "
    "dengan mayoritas harga berada di kisaran €500–€1.500."
)
