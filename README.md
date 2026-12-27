# LAPTOP CLUSTERING (Segmentasi Pasar Laptop)

Aplikasi web interaktif berbasis **Streamlit** untuk memetakan spesifikasi dan harga laptop ke dalam tiga segmen pasar menggunakan algoritma **K-Means Clustering (K=3)**. Proyek ini dibuat untuk memenuhi tugas Ujian Akhir Semester (UAS) mata kuliah **Data Mining**.

## Ringkasan Proyek
- **Dataset:** `laptop_price.csv` (1.303 baris awal → **1.275 baris bersih** setelah deduplikasi).
- **Fitur Utama:** `Inches`, `Ram_GB`, `Weight_kg`, `Cpu_GHz`, `Price_euros`.
- **Pemodelan:** Perbandingan **K-Means** vs **Agglomerative Clustering (Ward)** pada `K = 2–6`. Dipilih **K-Means (K=3)** karena unggul pada `K=3` (Silhouette Score **0.3320** vs **0.3229**) dan mendukung prediksi langsung untuk data baru.
- **Segmen Pasar:**
  - **Cluster 0 — Gaming & Workstation** (183 unit)
  - **Cluster 1 — Ultrabook & Portabel** (445 unit)
  - **Cluster 2 — Everyday Notebook** (647 unit)

## Struktur Folder
app-laptop-clustering/
├── .streamlit/
│   └── config.toml
├── dataset/
│   └── laptop_price.csv
├── model_laptop_kmeans.pkl
├── streamlit_app.py
├── halaman_utama.py
├── hal1-eda.py
├── hal2-prediksi.py
├── requirements.txt
└── README.md