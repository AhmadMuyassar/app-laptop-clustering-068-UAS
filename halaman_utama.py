import streamlit as st

st.markdown("""
<div style="
    background: linear-gradient(135deg, #163832 0%, #235347 55%, #0F2622 100%);
    border: 1px solid rgba(142, 182, 155, 0.3);
    border-radius: 22px;
    padding: 3rem 2.6rem;
    color: #FFFFFF;
    margin-bottom: 1.8rem;
">
    <p style="
        color: #CBF3D4;
        font-size: 0.72rem;
        font-weight: 700;
        letter-spacing: 0.16em;
        text-transform: uppercase;
        margin-bottom: 0.6rem;
    ">LAPTOP CLUSTERING</p>
    <h1 style="
        color: #FFFFFF;
        font-size: 2.5rem;
        font-weight: 800;
        line-height: 1.15;
        margin: 0 0 0.7rem 0;
    ">Segmentasi Pasar<br>Laptop <span style="color: #CBF3D4; font-style: italic;">Akurat.</span></h1>
    <p style="
        color: #E1EAE4;
        font-size: 0.96rem;
        max-width: 480px;
        line-height: 1.55;
        margin-bottom: 1.4rem;
    ">
        Pemetaan 1.275 spesifikasi laptop ke dalam tiga segmen pasar menggunakan
        <b>K-Means (K=3)</b>.
    </p>
    <div style="display: flex; gap: 1.4rem; flex-wrap: wrap; font-size: 0.82rem; color: #CBF3D4; font-weight: 500;">
        <span>1.275 Data Bersih</span>
        <span>&bull;</span>
        <span>2 Model Dibandingkan</span>
        <span>&bull;</span>
        <span>Silhouette 0,3320</span>
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown("#### Segmen Pasar")
c1, c2, c3 = st.columns(3)

with c1:
    st.markdown("""
    <div class="emerald-card">
        <div class="icon-box">
            <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#FFFFFF" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"></polygon>
            </svg>
        </div>
        <div style="font-size: 0.7rem; font-weight: 700; color: #235347; text-transform: uppercase; letter-spacing: 0.08em;">Cluster 0 &bull; 183 Unit</div>
        <h4 style="margin: 0.25rem 0 0.45rem 0; color: #163832; font-size: 1.05rem;">Gaming &amp; Workstation</h4>
        <p style="font-size: 0.86rem; color: #4A5D55; margin: 0; line-height: 1.5;">
            RAM ~17 GB &bull; 16,4" &bull; 2,9 kg &bull; €2.153
        </p>
    </div>
    """, unsafe_allow_html=True)

with c2:
    st.markdown("""
    <div class="emerald-card">
        <div class="icon-box">
            <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#FFFFFF" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <rect x="2" y="3" width="20" height="14" rx="2" ry="2"></rect>
                <line x1="2" y1="20" x2="22" y2="20"></line>
            </svg>
        </div>
        <div style="font-size: 0.7rem; font-weight: 700; color: #235347; text-transform: uppercase; letter-spacing: 0.08em;">Cluster 1 &bull; 445 Unit</div>
        <h4 style="margin: 0.25rem 0 0.45rem 0; color: #163832; font-size: 1.05rem;">Ultrabook &amp; Portabel</h4>
        <p style="font-size: 0.86rem; color: #4A5D55; margin: 0; line-height: 1.5;">
            RAM ~7,6 GB &bull; 13,4" &bull; 1,4 kg &bull; €1.223
        </p>
    </div>
    """, unsafe_allow_html=True)

with c3:
    st.markdown("""
    <div class="emerald-card">
        <div class="icon-box">
            <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#FFFFFF" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <rect x="4" y="4" width="16" height="16" rx="2" ry="2"></rect>
                <line x1="9" y1="9" x2="15" y2="9"></line>
                <line x1="9" y1="13" x2="15" y2="13"></line>
                <line x1="9" y1="17" x2="12" y2="17"></line>
            </svg>
        </div>
        <div style="font-size: 0.7rem; font-weight: 700; color: #235347; text-transform: uppercase; letter-spacing: 0.08em;">Cluster 2 &bull; 647 Unit</div>
        <h4 style="margin: 0.25rem 0 0.45rem 0; color: #163832; font-size: 1.05rem;">Everyday Notebook</h4>
        <p style="font-size: 0.86rem; color: #4A5D55; margin: 0; line-height: 1.5;">
            RAM ~6,6 GB &bull; 15,8" &bull; 2,2 kg &bull; €786
        </p>
    </div>
    """, unsafe_allow_html=True)