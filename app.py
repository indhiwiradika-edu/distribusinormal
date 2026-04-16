# ================================================================
# SIMULASI DISTRIBUSI NORMAL - Streamlit App
# Developed by: I Nyoman Indhi Wiradika
# Statistika Dasar - Universitas Pendidikan Ganesha
# ================================================================

import streamlit as st
import numpy as np
import pandas as pd
from scipy import stats
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots

# ── Konfigurasi halaman ─────────────────────────────────────
st.set_page_config(
    page_title="Distribusi Normal Interaktif",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ── CSS kustom ──────────────────────────────────────────────
st.markdown("""
<style>
    /* Sidebar */
    [data-testid="stSidebar"] { background: linear-gradient(180deg, #4a235a 0%, #764ba2 100%); }
    [data-testid="stSidebar"] * { color: white !important; }
    [data-testid="stSidebar"] .stRadio label { font-size: 15px; padding: 4px 0; }

    /* Main area */
    .main .block-container { padding-top: 1.5rem; padding-bottom: 5rem; }

    /* Welcome banner */
    .welcome-banner {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white; border-radius: 14px; padding: 28px 32px;
        text-align: center; margin-bottom: 24px;
    }
    .welcome-banner h1 { margin: 0 0 8px 0; font-size: 28px; color: white; }
    .welcome-banner p  { margin: 4px 0; opacity: 0.9; font-size: 15px; }
    .welcome-banner hr { border-color: rgba(255,255,255,0.3); margin: 12px 0; }
    .welcome-banner .dev { font-size: 13px; opacity: 0.8; }

    /* Cards */
    .card {
        background: white; border-radius: 12px; padding: 20px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.08); margin-bottom: 16px;
    }
    .card-kuliner {
        background: linear-gradient(135deg, #f093fb, #f5576c);
        color: white; border-radius: 12px; padding: 22px;
    }
    .card-busana {
        background: linear-gradient(135deg, #4facfe, #00f2fe);
        color: white; border-radius: 12px; padding: 22px;
    }
    .card-kuliner h3, .card-busana h3 { color: white; margin-top: 0; }
    .card-kuliner p,  .card-busana p  { opacity: 0.92; font-size: 13px; margin: 3px 0; }

    /* Konsep card */
    .konsep-card {
        background: white; border-left: 5px solid #764ba2;
        border-radius: 8px; padding: 16px 20px; margin: 10px 0;
        box-shadow: 0 2px 6px rgba(0,0,0,0.07);
    }
    .konsep-card h4 { color: #764ba2; margin-top: 0; }

    /* Rumus box */
    .rumus-box {
        background: linear-gradient(135deg, #667eea, #764ba2);
        color: white; border-radius: 12px; padding: 20px;
        text-align: center; margin: 10px 0;
    }
    .rumus-box h4 { color: #ffe066; margin: 0 0 10px 0; }
    .rumus-box p  { font-size: 18px; margin: 0; }

    /* Aturan boxes */
    .rule68  { background:#d1ecf1; color:#0c5460; border-radius:10px; padding:16px; text-align:center; }
    .rule95  { background:#fff3cd; color:#856404; border-radius:10px; padding:16px; text-align:center; }
    .rule997 { background:#f8d7da; color:#721c24; border-radius:10px; padding:16px; text-align:center; }
    .rule68 h2, .rule95 h2, .rule997 h2 { margin: 0 0 6px 0; font-size: 32px; }

    /* Stat badge */
    .badge-row { display: flex; flex-wrap: wrap; gap: 8px; margin: 8px 0; }
    .stat-badge {
        background: #764ba2; color: white; border-radius: 20px;
        padding: 5px 14px; font-size: 13px; display: inline-block;
    }

    /* Section title */
    .section-title {
        color: #4a235a; border-bottom: 2px solid #764ba2;
        padding-bottom: 8px; margin-bottom: 20px;
    }

    /* Kuis */
    .kuis-correct   { background:#d4edda; color:#155724; border-radius:8px; padding:12px 16px; margin-top:8px; }
    .kuis-incorrect { background:#f8d7da; color:#721c24; border-radius:8px; padding:12px 16px; margin-top:8px; }

    /* Footer */
    .footer {
        position: fixed; bottom: 0; left: 0; width: 100%; z-index: 999;
        background: linear-gradient(135deg, #4a235a, #764ba2);
        color: white; text-align: center; padding: 10px;
        font-size: 13px;
    }

    /* Metric override */
    [data-testid="metric-container"] { background: white; border-radius: 10px; padding: 12px; }
</style>
""", unsafe_allow_html=True)

# ── Session state ────────────────────────────────────────────
if "kul_data"       not in st.session_state: st.session_state.kul_data       = None
if "bus_data"       not in st.session_state: st.session_state.bus_data       = None
if "kuis_jawaban"   not in st.session_state: st.session_state.kuis_jawaban   = {}
if "kuis_submitted" not in st.session_state: st.session_state.kuis_submitted = {}

# ── Sidebar navigasi ────────────────────────────────────────
with st.sidebar:
    st.markdown("## 📊 Distribusi Normal")
    st.markdown("---")
    page = st.radio(
        "Navigasi",
        ["🏠  Beranda",
         "📖  Konsep Distribusi",
         "🎛️  Eksplorasi Kurva",
         "🍽️  Simulasi Kuliner",
         "👗  Simulasi Busana",
         "🧪  Uji Normalitas",
         "❓  Kuis Interaktif"],
        label_visibility="collapsed"
    )
    st.markdown("---")
    st.markdown("""
    <small style='opacity:0.75;'>
    Statistika Dasar<br>
    Universitas Pendidikan Ganesha<br><br>
    <b>Developed by:</b><br>
    I Nyoman Indhi Wiradika
    </small>
    """, unsafe_allow_html=True)


# ================================================================
# WARNA & HELPER
# ================================================================
COL_PURPLE  = "#764ba2"
COL_KULINER = "#f5576c"
COL_BUSANA  = "#4facfe"

def normal_pdf(x, mu, sigma):
    return (1 / (sigma * np.sqrt(2 * np.pi))) * np.exp(-0.5 * ((x - mu) / sigma) ** 2)

def zscore(x, mu, sigma):
    return (x - mu) / sigma


# ================================================================
# PAGE 1 – BERANDA
# ================================================================
def page_beranda():
    st.markdown("""
    <div class="welcome-banner">
        <h1>🎓 Selamat Datang di Simulator Distribusi Normal</h1>
        <p>Media pembelajaran interaktif Statistika Dasar</p>
        <p><b>Program Studi: Seni Kuliner &amp; Tata Busana</b></p>
        <hr>
        <p class="dev">👤 Developed by <b>I Nyoman Indhi Wiradika</b>
        &nbsp;|&nbsp; Universitas Pendidikan Ganesha</p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        <div class="card-kuliner">
            <h3>🍽️ Seni Kuliner</h3>
            <p>Pelajari distribusi normal melalui contoh:</p>
            <p>• Berat porsi makanan</p>
            <p>• Suhu pembakaran kue</p>
            <p>• Waktu fermentasi adonan</p>
            <p>• Kadar gula dalam minuman</p>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown("""
        <div class="card-busana">
            <h3>👗 Tata Busana</h3>
            <p>Pelajari distribusi normal melalui contoh:</p>
            <p>• Ukuran lingkar pinggang</p>
            <p>• Panjang lengan baju</p>
            <p>• Berat kain per meter</p>
            <p>• Ukuran standar pakaian</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3)
    c1.metric("Topik Bahasan",   "Distribusi Normal")
    c2.metric("Metode",          "Simulasi Interaktif")
    c3.metric("Contoh Kasus",    "Kuliner & Busana")

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("### 📋 Panduan Penggunaan")
    p1, p2, p3, p4 = st.columns(4)
    for col, icon, step, desc in [
        (p1, "📖", "1. Konsep",    "Pelajari teori distribusi normal dan aturan empiris"),
        (p2, "🎛️", "2. Eksplorasi","Ubah parameter μ dan σ, lihat perubahan kurva"),
        (p3, "🧪", "3. Simulasi",  "Simulasi data sesuai program studi Anda"),
        (p4, "❓", "4. Kuis",      "Uji pemahaman dengan kuis interaktif"),
    ]:
        with col:
            st.markdown(f"""
            <div class="card" style="text-align:center;">
                <div style="font-size:32px;">{icon}</div>
                <b>{step}</b><br>
                <small style="color:#666;">{desc}</small>
            </div>
            """, unsafe_allow_html=True)


# ================================================================
# PAGE 2 – KONSEP DISTRIBUSI
# ================================================================
def page_konsep():
    st.markdown('<h2 class="section-title">📖 Konsep Distribusi Normal</h2>', unsafe_allow_html=True)

    st.markdown("""
    <div class="konsep-card">
        <h4>ℹ️ Apa itu Distribusi Normal?</h4>
        <p>Distribusi normal (distribusi Gaussian / kurva lonceng) adalah distribusi probabilitas
        kontinu yang paling banyak digunakan dalam statistika. Berbentuk simetris seperti lonceng
        di sekitar nilai rata-rata (mean).</p>
        <p><b>Dalam kehidupan nyata:</b></p>
        <ul>
            <li><span style="color:#f5576c;"><b>Kuliner:</b></span>
                berat tepung yang ditakar, suhu oven, waktu matang kue</li>
            <li><span style="color:#4facfe;"><b>Busana:</b></span>
                ukuran tubuh manusia, panjang kain yang dipotong, berat bahan</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

    col_rumus, col_sifat = st.columns(2)
    with col_rumus:
        st.markdown("""
        <div class="rumus-box">
            <h4>Rumus Fungsi Kerapatan Probabilitas</h4>
            <p>f(x) = 1/(σ√(2π)) · e<sup>−(x−μ)²/(2σ²)</sup></p>
            <hr style="border-color:rgba(255,255,255,0.3); margin:12px 0;">
            <p style="font-size:14px;"><b>μ</b> = rata-rata (mean) &nbsp;|&nbsp; <b>σ</b> = simpangan baku</p>
        </div>
        """, unsafe_allow_html=True)
    with col_sifat:
        st.markdown("""
        <div class="konsep-card">
            <h4>⭐ Sifat-sifat Distribusi Normal</h4>
            <ol>
                <li>Berbentuk kurva lonceng (<i>bell-shaped</i>)</li>
                <li>Simetris terhadap nilai mean</li>
                <li>Mean = Median = Modus</li>
                <li>Luas total di bawah kurva = 1 (100%)</li>
                <li>Ekor kurva tidak menyentuh sumbu-x</li>
                <li>Ditentukan oleh μ dan σ</li>
            </ol>
        </div>
        """, unsafe_allow_html=True)

    st.markdown('<h3 class="section-title">📏 Aturan Empiris (68–95–99.7)</h3>', unsafe_allow_html=True)

    r1, r2, r3 = st.columns(3)
    with r1:
        st.markdown('<div class="rule68"><h2>68%</h2><p>Data berada dalam</p><b>μ ± 1σ</b></div>',
                    unsafe_allow_html=True)
    with r2:
        st.markdown('<div class="rule95"><h2>95%</h2><p>Data berada dalam</p><b>μ ± 2σ</b></div>',
                    unsafe_allow_html=True)
    with r3:
        st.markdown('<div class="rule997"><h2>99.7%</h2><p>Data berada dalam</p><b>μ ± 3σ</b></div>',
                    unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Plot aturan empiris
    x = np.linspace(-4, 4, 1000)
    y = stats.norm.pdf(x)

    fig = go.Figure()
    # 99.7% layer
    x3 = x[(x >= -3) & (x <= 3)]
    fig.add_trace(go.Scatter(x=np.concatenate([x3, x3[::-1]]),
        y=np.concatenate([stats.norm.pdf(x3), np.zeros(len(x3))]),
        fill="toself", fillcolor="rgba(248,215,218,0.7)",
        line=dict(width=0), name="±3σ (99.7%)", showlegend=True))
    # 95% layer
    x2 = x[(x >= -2) & (x <= 2)]
    fig.add_trace(go.Scatter(x=np.concatenate([x2, x2[::-1]]),
        y=np.concatenate([stats.norm.pdf(x2), np.zeros(len(x2))]),
        fill="toself", fillcolor="rgba(255,243,205,0.8)",
        line=dict(width=0), name="±2σ (95%)", showlegend=True))
    # 68% layer
    x1 = x[(x >= -1) & (x <= 1)]
    fig.add_trace(go.Scatter(x=np.concatenate([x1, x1[::-1]]),
        y=np.concatenate([stats.norm.pdf(x1), np.zeros(len(x1))]),
        fill="toself", fillcolor="rgba(209,236,241,0.9)",
        line=dict(width=0), name="±1σ (68%)", showlegend=True))
    # Kurva
    fig.add_trace(go.Scatter(x=x, y=y, mode="lines",
        line=dict(color=COL_PURPLE, width=2.5), name="Kurva Normal"))
    # Anotasi
    for xv, lbl in [(-3,"-3σ"),(-2,"-2σ"),(-1,"-1σ"),(0,"μ"),(1,"+1σ"),(2,"+2σ"),(3,"+3σ")]:
        fig.add_vline(x=xv, line_dash="dash", line_color="gray", line_width=1)
        fig.add_annotation(x=xv, y=-0.01, text=lbl, showarrow=False, yanchor="top",
                           font=dict(size=11, color="gray"))
    for xt, yt, txt in [(0, 0.22, "68%"), (0, 0.12, "95%"), (0, 0.04, "99.7%")]:
        fig.add_annotation(x=xt, y=yt, text=f"<b>{txt}</b>", showarrow=False,
                           font=dict(size=14, color="#333"))

    fig.update_layout(
        title="Aturan Empiris 68 – 95 – 99.7",
        xaxis_title="Nilai (dalam satuan σ)",
        yaxis_title="Kerapatan Probabilitas",
        plot_bgcolor="white", paper_bgcolor="white",
        height=380, margin=dict(t=50, b=40),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
    )
    st.plotly_chart(fig, use_container_width=True)

    # Z-Score
    st.markdown('<h3 class="section-title">🔄 Distribusi Normal Standar (Z-Score)</h3>',
                unsafe_allow_html=True)
    zc1, zc2 = st.columns(2)
    with zc1:
        st.markdown("""
        <div class="konsep-card">
            <h4>Mengapa Perlu Standardisasi?</h4>
            <p>Agar kita bisa membandingkan data dengan satuan berbeda atau
            menghitung probabilitas menggunakan tabel Z standar.</p>
        </div>
        <div class="rumus-box" style="background:linear-gradient(135deg,#11998e,#38ef7d);">
            <h4>Rumus Z-Score</h4>
            <p>Z = (X − μ) / σ</p>
        </div>
        """, unsafe_allow_html=True)
    with zc2:
        st.markdown("""
        <div class="konsep-card">
            <h4>Contoh Aplikasi</h4>
            <p><span style="color:#f5576c;"><b>🍽️ Kuliner:</b></span>
            Rata-rata berat kue = 250g, σ = 10g. Kue berbobot 270g memiliki
            Z = (270−250)/10 = <b>2</b>. Artinya 2 standar deviasi di atas rata-rata.</p>
            <br>
            <p><span style="color:#4facfe;"><b>👗 Busana:</b></span>
            Rata-rata lingkar pinggang = 70cm, σ = 5cm. Lingkar pinggang 60cm memiliki
            Z = (60−70)/5 = <b>−2</b>.</p>
        </div>
        """, unsafe_allow_html=True)


# ================================================================
# PAGE 3 – EKSPLORASI KURVA
# ================================================================
def page_kurva():
    st.markdown('<h2 class="section-title">🎛️ Eksplorasi Kurva Normal</h2>', unsafe_allow_html=True)

    ctrl, viz = st.columns([1, 2])

    with ctrl:
        st.markdown("#### ⚙️ Atur Parameter")
        mu  = st.slider("Mean (μ)",            min_value=-10.0, max_value=10.0, value=0.0, step=0.5)
        sig = st.slider("Standar Deviasi (σ)", min_value=0.5,  max_value=5.0,  value=1.0, step=0.1)

        st.markdown("#### 🧮 Hitung Probabilitas")
        tipe = st.selectbox("Tipe perhitungan:",
            ["P(X < a)", "P(X > a)", "P(a < X < b)"])

        a = b = None
        if tipe in ["P(X < a)", "P(X > a)"]:
            a = st.number_input("Nilai a:", value=float(mu), step=0.5)
        else:
            a = st.number_input("Nilai a (batas bawah):", value=float(mu - sig), step=0.5)
            b = st.number_input("Nilai b (batas atas):",  value=float(mu + sig), step=0.5)

        hitung = st.button("Hitung Probabilitas", type="primary", use_container_width=True)

        # Hasil probabilitas
        prob = None
        label_prob = ""
        if hitung:
            if tipe == "P(X < a)":
                prob = stats.norm.cdf(a, mu, sig)
                label_prob = f"P(X < {a})"
            elif tipe == "P(X > a)":
                prob = 1 - stats.norm.cdf(a, mu, sig)
                label_prob = f"P(X > {a})"
            else:
                prob = stats.norm.cdf(b, mu, sig) - stats.norm.cdf(a, mu, sig)
                label_prob = f"P({a} < X < {b})"

        if prob is not None:
            st.markdown("#### 📊 Hasil")
            st.metric(label_prob, f"{prob*100:.2f}%",
                      delta=f"= {prob:.4f}")
            st.caption(f"Artinya {prob*100:.2f}% data berada dalam rentang tersebut.")

        st.markdown("---")
        st.metric("Mean (μ)",       mu)
        st.metric("Std Dev (σ)",    sig)
        st.metric("Variansi (σ²)",  round(sig**2, 3))

    with viz:
        xlo = mu - 4 * sig
        xhi = mu + 4 * sig
        x   = np.linspace(xlo, xhi, 1000)
        y   = stats.norm.pdf(x, mu, sig)

        fig = go.Figure()

        # Area probabilitas jika sudah dihitung
        if hitung and prob is not None:
            if tipe == "P(X < a)":
                xsh = x[x <= a]
                col_fill = "rgba(102,126,234,0.45)"
            elif tipe == "P(X > a)":
                xsh = x[x >= a]
                col_fill = "rgba(245,87,108,0.45)"
            else:
                xsh = x[(x >= a) & (x <= b)]
                col_fill = "rgba(56,239,125,0.45)"

            fig.add_trace(go.Scatter(
                x=np.concatenate([xsh, xsh[::-1]]),
                y=np.concatenate([stats.norm.pdf(xsh, mu, sig), np.zeros(len(xsh))]),
                fill="toself", fillcolor=col_fill, line=dict(width=0),
                name=f"Area: {prob*100:.2f}%"
            ))

        # Garis std dev
        for sd_mult, col, dash in [(-1, "orange", "dot"), (1, "orange", "dot"),
                                    (-2, "coral",  "dot"), (2, "coral",  "dot")]:
            fig.add_vline(x=mu + sd_mult * sig, line_color=col, line_dash=dash, line_width=1)

        # Kurva utama
        fig.add_trace(go.Scatter(x=x, y=y, mode="lines",
            line=dict(color=COL_PURPLE, width=2.5), name=f"N(μ={mu}, σ={sig})"))

        # Garis mean
        fig.add_vline(x=mu, line_color="red", line_dash="dash", line_width=2,
                      annotation_text=f"μ = {mu}", annotation_position="top")

        fig.update_layout(
            title=f"Distribusi Normal  N(μ={mu}, σ={sig})",
            xaxis_title="Nilai (X)",
            yaxis_title="Kerapatan Probabilitas f(x)",
            plot_bgcolor="white", paper_bgcolor="white",
            height=460, margin=dict(t=50, b=40)
        )
        st.plotly_chart(fig, use_container_width=True)


# ================================================================
# HELPER: PARAMETER SIMULASI
# ================================================================
KULINER_PARAMS = {
    "Berat Porsi Makanan (gram)":      dict(mean=250, sd=15,  unit="gram",
        desc="Standar berat porsi makanan di restoran umumnya 250g dengan toleransi ±15g."),
    "Suhu Pembakaran Kue (°C)":        dict(mean=180, sd=10,  unit="°C",
        desc="Suhu ideal pembakaran kue bolu berkisar 180°C dengan variasi ±10°C."),
    "Waktu Fermentasi Adonan (menit)": dict(mean=90,  sd=8,   unit="menit",
        desc="Adonan roti idealnya difermentasi selama 90 menit dengan variasi ±8 menit."),
    "Kadar Gula Minuman (g/100ml)":    dict(mean=12,  sd=1.5, unit="g/100ml",
        desc="Kadar gula standar minuman segar adalah 12g per 100ml."),
    "Ketebalan Adonan Pizza (mm)":     dict(mean=8,   sd=0.8, unit="mm",
        desc="Ketebalan adonan pizza thin-crust standar adalah 8mm dengan toleransi ±0.8mm."),
}

BUSANA_PARAMS = {
    "Lingkar Pinggang (cm)": dict(mean=70,  sd=6,   unit="cm",
        desc="Rata-rata lingkar pinggang wanita dewasa Indonesia sekitar 70cm."),
    "Panjang Lengan (cm)":   dict(mean=58,  sd=3,   unit="cm",
        desc="Panjang lengan baju standar untuk wanita dewasa adalah 58cm."),
    "Lebar Bahu (cm)":       dict(mean=38,  sd=2.5, unit="cm",
        desc="Lebar bahu rata-rata wanita dewasa Indonesia sekitar 38cm."),
    "Berat Kain per Meter (g)": dict(mean=200, sd=10, unit="g/m",
        desc="Berat kain katun standar untuk busana adalah 200g/m dengan toleransi ±10g/m."),
    "Lingkar Dada (cm)":     dict(mean=88,  sd=7,   unit="cm",
        desc="Rata-rata lingkar dada wanita dewasa Indonesia sekitar 88cm."),
}


def plot_histogram(data, label, unit, color):
    mn  = np.mean(data)
    sdd = np.std(data, ddof=1)
    x_range = np.linspace(mn - 4*sdd, mn + 4*sdd, 400)

    fig = go.Figure()
    fig.add_trace(go.Histogram(
        x=data, histnorm="probability density", nbinsx=25,
        marker_color=color, opacity=0.7,
        marker_line=dict(color="white", width=0.8),
        name="Data"))
    fig.add_trace(go.Scatter(
        x=x_range, y=stats.norm.pdf(x_range, mn, sdd),
        mode="lines", line=dict(color=COL_PURPLE, width=2.5),
        name="Kurva Normal"))
    fig.add_vline(x=mn, line_color="red", line_dash="dash", line_width=2,
                  annotation_text=f"μ̂={mn:.2f}", annotation_position="top right")
    fig.add_vline(x=mn - sdd, line_color="orange", line_dash="dot", line_width=1.5)
    fig.add_vline(x=mn + sdd, line_color="orange", line_dash="dot", line_width=1.5,
                  annotation_text=f"σ̂={sdd:.2f}", annotation_position="top right")
    fig.update_layout(
        title=f"Distribusi {label} (n={len(data)})",
        xaxis_title=f"{label} ({unit})",
        yaxis_title="Kerapatan Probabilitas",
        plot_bgcolor="white", paper_bgcolor="white",
        height=400, margin=dict(t=50, b=40),
        legend=dict(orientation="h", yanchor="bottom", y=1.02)
    )
    return fig


def plot_qq(data, label, color):
    osm, osr = stats.probplot(data, dist="norm")[:2]
    theoretical_q = osm[0]
    sample_q      = osm[1]
    slope, intercept = osr[0], osr[1]
    line_y = slope * theoretical_q + intercept

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=theoretical_q, y=sample_q, mode="markers",
        marker=dict(color=color, size=6, opacity=0.7), name="Data"))
    fig.add_trace(go.Scatter(x=theoretical_q, y=line_y, mode="lines",
        line=dict(color=COL_PURPLE, width=2), name="Garis Normal"))
    fig.update_layout(
        title=f"Q-Q Plot: {label}",
        xaxis_title="Kuantil Teoritis (Normal)",
        yaxis_title="Kuantil Sampel",
        plot_bgcolor="white", paper_bgcolor="white",
        height=400, margin=dict(t=50, b=40)
    )
    return fig


def show_stats(data, unit):
    mn  = np.mean(data)
    med = np.median(data)
    sdd = np.std(data, ddof=1)
    skw = float(stats.skew(data))
    st.markdown(f"""
    <div class="badge-row">
        <span class="stat-badge">Mean: {mn:.2f} {unit}</span>
        <span class="stat-badge">Median: {med:.2f} {unit}</span>
        <span class="stat-badge">Std Dev: {sdd:.2f} {unit}</span>
        <span class="stat-badge">Skewness: {skw:.3f}</span>
        <span class="stat-badge">Min: {np.min(data):.2f}</span>
        <span class="stat-badge">Q1: {np.percentile(data,25):.2f}</span>
        <span class="stat-badge">Q3: {np.percentile(data,75):.2f}</span>
        <span class="stat-badge">Max: {np.max(data):.2f}</span>
    </div>
    """, unsafe_allow_html=True)


# ================================================================
# PAGE 4 – SIMULASI KULINER
# ================================================================
def page_kuliner():
    st.markdown('<h2 class="section-title">🍽️ Simulasi Data: Seni Kuliner</h2>', unsafe_allow_html=True)

    ctrl, viz = st.columns([1, 2.5])

    with ctrl:
        st.markdown("#### ⚙️ Pengaturan Simulasi")
        var = st.selectbox("Pilih Variabel:", list(KULINER_PARAMS.keys()))
        p   = KULINER_PARAMS[var]

        mu_kul  = st.number_input(f"Rata-rata (μ) [{p['unit']}]:", value=float(p["mean"]), step=1.0)
        sd_kul  = st.number_input(f"Standar Deviasi (σ) [{p['unit']}]:", value=float(p["sd"]),
                                   step=0.1, min_value=0.1)
        n_kul   = st.slider("Jumlah Sampel (n):", 30, 500, 100, 10)

        if st.button("▶ Jalankan Simulasi", type="primary", use_container_width=True):
            st.session_state.kul_data = np.random.normal(mu_kul, sd_kul, n_kul)

        st.markdown(f"""
        <div class="konsep-card" style="margin-top:16px;">
            <h4>ℹ️ Konteks</h4>
            <p style="font-size:13px;">{p['desc']}</p>
        </div>
        """, unsafe_allow_html=True)

    with viz:
        data = st.session_state.kul_data
        if data is None:
            st.info("Tekan **▶ Jalankan Simulasi** untuk memulai.")
            return

        tab1, tab2, tab3, tab4 = st.tabs(
            ["📊 Histogram", "📈 Q-Q Plot", "📋 Statistik & Tabel", "💡 Interpretasi"])

        with tab1:
            st.plotly_chart(plot_histogram(data, var.split("(")[0].strip(),
                                           p["unit"], COL_KULINER), use_container_width=True)

        with tab2:
            st.plotly_chart(plot_qq(data, var.split("(")[0].strip(), COL_KULINER),
                            use_container_width=True)
            st.info("Jika titik-titik mendekati garis diagonal, data mendekati distribusi normal.")

        with tab3:
            show_stats(data, p["unit"])
            st.markdown("<br>", unsafe_allow_html=True)
            mn  = np.mean(data)
            sdd = np.std(data, ddof=1)
            df  = pd.DataFrame({
                "No":      range(1, len(data)+1),
                "Nilai":   np.round(data, 2),
                "Z-Score": np.round((data - mn) / sdd, 3),
            })
            df["Kategori"] = pd.cut(
                np.abs(df["Z-Score"]),
                bins=[-np.inf, 1, 2, np.inf],
                labels=["Normal", "Cukup Normal", "Outlier Potensial"]
            )
            st.dataframe(
                df.style.apply(
                    lambda col: col.map({
                        "Normal":            "background-color: #d4edda",
                        "Cukup Normal":      "background-color: #fff3cd",
                        "Outlier Potensial": "background-color: #f8d7da"
                    }) if col.name == "Kategori" else [""] * len(col),
                    axis=0),
                use_container_width=True, height=360
            )

        with tab4:
            mn   = np.mean(data)
            sdd  = np.std(data, ddof=1)
            n68  = np.sum(np.abs(data - mn) <= sdd) / len(data) * 100
            n95  = np.sum(np.abs(data - mn) <= 2*sdd) / len(data) * 100
            st.markdown(f"""
            <div class="konsep-card">
                <h4>📊 Interpretasi: {var.split("(")[0].strip()}</h4>
                <p>Berdasarkan simulasi <b>{len(data)}</b> data:</p>
                <ul>
                    <li><span style="color:#27ae60;"><b>{n68:.1f}%</b></span>
                        data berada dalam μ ± 1σ (teori: 68%)</li>
                    <li><span style="color:#e67e22;"><b>{n95:.1f}%</b></span>
                        data berada dalam μ ± 2σ (teori: 95%)</li>
                </ul>
                <p>Rata-rata: <b>{mn:.2f} {p['unit']}</b> &nbsp;|&nbsp;
                   Std Dev: <b>{sdd:.2f} {p['unit']}</b></p>
                <hr>
                <p>💡 <b>Implikasi Praktis:</b><br>{p['desc']}<br>
                Dengan memahami distribusi ini, seorang chef atau manajer dapur dapat
                menetapkan standar kualitas yang konsisten dan mendeteksi penyimpangan
                produksi secara dini.</p>
            </div>
            """, unsafe_allow_html=True)


# ================================================================
# PAGE 5 – SIMULASI BUSANA
# ================================================================
def page_busana():
    st.markdown('<h2 class="section-title">👗 Simulasi Data: Tata Busana</h2>', unsafe_allow_html=True)

    ctrl, viz = st.columns([1, 2.5])

    with ctrl:
        st.markdown("#### ⚙️ Pengaturan Simulasi")
        var = st.selectbox("Pilih Variabel:", list(BUSANA_PARAMS.keys()))
        p   = BUSANA_PARAMS[var]

        mu_bus = st.number_input(f"Rata-rata (μ) [{p['unit']}]:", value=float(p["mean"]), step=1.0)
        sd_bus = st.number_input(f"Standar Deviasi (σ) [{p['unit']}]:", value=float(p["sd"]),
                                  step=0.1, min_value=0.1)
        n_bus  = st.slider("Jumlah Sampel (n):", 30, 500, 100, 10)

        if st.button("▶ Jalankan Simulasi", type="primary", use_container_width=True):
            st.session_state.bus_data = np.random.normal(mu_bus, sd_bus, n_bus)

        st.markdown(f"""
        <div class="konsep-card" style="margin-top:16px;">
            <h4>ℹ️ Konteks</h4>
            <p style="font-size:13px;">{p['desc']}</p>
        </div>
        """, unsafe_allow_html=True)

    with viz:
        data = st.session_state.bus_data
        if data is None:
            st.info("Tekan **▶ Jalankan Simulasi** untuk memulai.")
            return

        tab1, tab2, tab3, tab4 = st.tabs(
            ["📊 Histogram", "📈 Q-Q Plot", "📋 Statistik & Tabel", "👗 Segmentasi Ukuran"])

        with tab1:
            st.plotly_chart(plot_histogram(data, var.split("(")[0].strip(),
                                           p["unit"], COL_BUSANA), use_container_width=True)

        with tab2:
            st.plotly_chart(plot_qq(data, var.split("(")[0].strip(), COL_BUSANA),
                            use_container_width=True)
            st.info("Jika titik-titik mendekati garis diagonal, data mendekati distribusi normal.")

        with tab3:
            show_stats(data, p["unit"])
            st.markdown("<br>", unsafe_allow_html=True)
            mn  = np.mean(data)
            sdd = np.std(data, ddof=1)
            df  = pd.DataFrame({
                "No":      range(1, len(data)+1),
                "Nilai":   np.round(data, 2),
                "Z-Score": np.round((data - mn) / sdd, 3),
            })
            df["Kategori"] = pd.cut(
                np.abs(df["Z-Score"]),
                bins=[-np.inf, 1, 2, np.inf],
                labels=["Umum", "Butuh Penyesuaian", "Ukuran Khusus"]
            )
            st.dataframe(
                df.style.apply(
                    lambda col: col.map({
                        "Umum":               "background-color: #d4edda",
                        "Butuh Penyesuaian":  "background-color: #fff3cd",
                        "Ukuran Khusus":      "background-color: #f8d7da"
                    }) if col.name == "Kategori" else [""] * len(col),
                    axis=0),
                use_container_width=True, height=360
            )

        with tab4:
            mn   = np.mean(data)
            sdd  = np.std(data, ddof=1)
            cuts = [(-np.inf,           mn - 1.5*sdd, "XS", "#aed6f1"),
                    (mn - 1.5*sdd, mn - 0.5*sdd, "S",  "#5dade2"),
                    (mn - 0.5*sdd, mn + 0.5*sdd, "M",  "#1a5276"),
                    (mn + 0.5*sdd, mn + 1.5*sdd, "L",  "#5dade2"),
                    (mn + 1.5*sdd,         np.inf, "XL", "#aed6f1")]

            rows = []
            for lo, hi, lbl, col in cuts:
                cnt = np.sum((data >= lo) & (data < hi))
                rows.append({"Ukuran": lbl, "Rentang": f"{lo:.1f} – {hi:.1f}" if lo != -np.inf and hi != np.inf
                              else (f"< {hi:.1f}" if lo == -np.inf else f"> {lo:.1f}"),
                             "Jumlah": cnt, "Proporsi (%)": round(cnt/len(data)*100, 1)})

            seg_df = pd.DataFrame(rows)
            st.dataframe(seg_df, use_container_width=True, hide_index=True)

            # Bar chart segmentasi
            fig_seg = go.Figure(go.Bar(
                x=seg_df["Ukuran"], y=seg_df["Jumlah"],
                marker_color=[c[3] for c in cuts],
                text=seg_df["Jumlah"], textposition="outside"
            ))
            fig_seg.update_layout(
                title=f"Segmentasi Ukuran: {var.split('(')[0].strip()}",
                xaxis_title="Ukuran", yaxis_title="Jumlah",
                plot_bgcolor="white", paper_bgcolor="white",
                height=350, margin=dict(t=50, b=40)
            )
            st.plotly_chart(fig_seg, use_container_width=True)
            st.caption("Segmentasi berbasis distribusi normal (μ ± 0.5σ, ±1.5σ). "
                       "Berguna untuk merencanakan proporsi produksi pakaian.")


# ================================================================
# PAGE 6 – UJI NORMALITAS
# ================================================================
def page_uji():
    st.markdown('<h2 class="section-title">🧪 Uji Normalitas Data</h2>', unsafe_allow_html=True)

    ctrl, viz = st.columns([1, 2])

    with ctrl:
        st.markdown("#### 📥 Sumber Data")
        sumber = st.selectbox("Pilih sumber:",
            ["Data Simulasi Kuliner", "Data Simulasi Busana", "Input Manual"])

        data = None
        if sumber == "Data Simulasi Kuliner":
            data = st.session_state.kul_data
            if data is None:
                st.warning("Belum ada data kuliner. Jalankan simulasi kuliner dulu.")
        elif sumber == "Data Simulasi Busana":
            data = st.session_state.bus_data
            if data is None:
                st.warning("Belum ada data busana. Jalankan simulasi busana dulu.")
        else:
            raw = st.text_area("Masukkan data (pisahkan dengan koma atau baris baru):",
                               height=180, placeholder="Contoh:\n250, 248, 255, 247, 252...")
            if raw.strip():
                try:
                    vals = [float(v.strip()) for v in raw.replace("\n", ",").split(",")
                            if v.strip()]
                    data = np.array(vals)
                    st.success(f"{len(data)} data berhasil dibaca.")
                except Exception:
                    st.error("Format data tidak valid. Gunakan angka dipisah koma.")

        jalankan = st.button("🔬 Lakukan Uji Normalitas", type="primary", use_container_width=True)

        st.markdown("""
        <div class="konsep-card" style="margin-top:16px;">
            <h4>📌 Uji Shapiro-Wilk</h4>
            <p><b>Hipotesis:</b></p>
            <p>H₀: Data berdistribusi normal</p>
            <p>H₁: Data tidak berdistribusi normal</p>
            <hr>
            <p><b>Kriteria keputusan:</b></p>
            <p><span style="color:#27ae60;">p-value &gt; 0.05</span> → Gagal tolak H₀ → Data normal</p>
            <p><span style="color:#e74c3c;">p-value ≤ 0.05</span> → Tolak H₀ → Data tidak normal</p>
        </div>
        """, unsafe_allow_html=True)

    with viz:
        if jalankan:
            if data is None or len(data) < 8:
                st.error("Data minimal 8 nilai." if data is not None else "Tidak ada data.")
                return

            x_use = data[:5000]
            sw    = stats.shapiro(x_use)
            pval  = sw.pvalue
            wstat = sw.statistic
            normal = pval > 0.05

            col_res, col_det = st.columns(2)
            with col_res:
                bg  = "#d4edda" if normal else "#f8d7da"
                col = "#155724" if normal else "#721c24"
                verdict = "✅ Data Berdistribusi Normal" if normal else "❌ Data Tidak Normal"
                st.markdown(f"""
                <div style="background:{bg}; color:{col}; border-radius:10px;
                            padding:24px; text-align:center;">
                    <h3 style="color:{col}; margin:0 0 10px 0;">{verdict}</h3>
                    <h1 style="margin:0; font-size:36px;">{pval:.4f}</h1>
                    <p style="margin:4px 0;">p-value (Shapiro-Wilk)</p>
                </div>
                """, unsafe_allow_html=True)
            with col_det:
                st.markdown(f"""
                <div class="konsep-card">
                    <h4>📋 Detail Hasil Uji</h4>
                    <p>Metode: <b>Shapiro-Wilk</b></p>
                    <p>n: <b>{len(data)}</b></p>
                    <p>W statistik: <b>{wstat:.4f}</b></p>
                    <p>p-value: <b>{pval:.4f}</b></p>
                    <hr>
                    <p>{"✅ <b>Gagal tolak H₀.</b> Data berdistribusi normal (α = 0.05)."
                       if normal else
                       "❌ <b>Tolak H₀.</b> Data tidak berdistribusi normal (α = 0.05)."}</p>
                </div>
                """, unsafe_allow_html=True)

            # Visualisasi
            mn  = np.mean(data)
            sdd = np.std(data, ddof=1)
            fig = make_subplots(rows=1, cols=2,
                                subplot_titles=("Histogram + Kurva Normal", "Q-Q Plot Normal"))

            # Histogram
            fig.add_trace(go.Histogram(x=data, histnorm="probability density", nbinsx=20,
                marker_color=COL_PURPLE, opacity=0.65, name="Data"), row=1, col=1)
            xr = np.linspace(mn - 4*sdd, mn + 4*sdd, 300)
            fig.add_trace(go.Scatter(x=xr, y=stats.norm.pdf(xr, mn, sdd),
                mode="lines", line=dict(color=COL_KULINER, width=2.5), name="Kurva Normal"),
                row=1, col=1)

            # Q-Q Plot
            osm, _ = stats.probplot(data, dist="norm")[:2]
            tq, sq = osm[0], osm[1]
            sl, ic, *_ = stats.linregress(tq, sq)
            fig.add_trace(go.Scatter(x=tq, y=sq, mode="markers",
                marker=dict(color=COL_BUSANA, size=5), name="Data"), row=1, col=2)
            fig.add_trace(go.Scatter(x=tq, y=sl*tq+ic, mode="lines",
                line=dict(color=COL_PURPLE, width=2), name="Garis Normal"), row=1, col=2)

            fig.update_layout(plot_bgcolor="white", paper_bgcolor="white",
                              height=380, showlegend=False, margin=dict(t=50, b=30))
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("Pilih sumber data dan tekan **Lakukan Uji Normalitas**.")


# ================================================================
# PAGE 7 – KUIS
# ================================================================
KUIS_SOAL = [
    dict(
        no=1,
        soal="Berat kue di sebuah bakeri berdistribusi normal dengan rata-rata 300g dan standar deviasi 20g. Berapa persen kue yang beratnya antara 280g dan 320g?",
        pilihan=["50%", "68%", "95%", "99.7%"],
        jawaban="68%",
        solusi="280g = μ − 1σ dan 320g = μ + 1σ. Berdasarkan aturan empiris, 68% data berada dalam μ ± 1σ."
    ),
    dict(
        no=2,
        soal="Seorang desainer busana mengukur lingkar pinggang 100 mahasiswi. Rata-ratanya 68cm dengan σ = 5cm. Berapakah Z-score untuk lingkar pinggang 78cm?",
        pilihan=["Z = −2", "Z = 1", "Z = 2", "Z = −1"],
        jawaban="Z = 2",
        solusi="Z = (X − μ) / σ = (78 − 68) / 5 = 10 / 5 = 2."
    ),
    dict(
        no=3,
        soal="Pada distribusi normal, manakah pernyataan yang BENAR?",
        pilihan=["Mean > Median", "Mean = Median = Modus",
                 "Kurva tidak simetris", "Luas di bawah kurva = 0.5"],
        jawaban="Mean = Median = Modus",
        solusi="Distribusi normal bersifat simetris sempurna: Mean = Median = Modus, dan luas total = 1."
    ),
    dict(
        no=4,
        soal="Waktu fermentasi adonan roti berdistribusi normal dengan μ = 90 menit dan σ = 8 menit. Rentang waktu yang mencakup 95% adonan adalah...",
        pilihan=["74 – 106 menit", "82 – 98 menit", "66 – 114 menit", "80 – 100 menit"],
        jawaban="74 – 106 menit",
        solusi="95% data berada dalam μ ± 2σ = 90 ± 2(8) = 90 ± 16 → 74 hingga 106 menit."
    ),
    dict(
        no=5,
        soal="Ukuran M (medium) mencakup rentang μ ± 0.5σ. Jika μ = 70cm dan σ = 6cm, berapakah rentang ukuran M?",
        pilihan=["64 – 76 cm", "67 – 73 cm", "58 – 82 cm", "61 – 79 cm"],
        jawaban="67 – 73 cm",
        solusi="Rentang M = μ ± 0.5σ = 70 ± 0.5(6) = 70 ± 3 = 67 hingga 73 cm."
    ),
]

def page_kuis():
    st.markdown('<h2 class="section-title">❓ Kuis Interaktif</h2>', unsafe_allow_html=True)

    for s in KUIS_SOAL:
        key_jaw = f"jawab_{s['no']}"
        key_sub = f"submit_{s['no']}"

        submitted = st.session_state.kuis_submitted.get(s["no"], False)
        jawab_user = st.session_state.kuis_jawaban.get(s["no"], None)
        correct    = jawab_user == s["jawaban"] if jawab_user else False

        border_col = "#27ae60" if (submitted and correct) else (
                     "#e74c3c" if (submitted and not correct) else COL_PURPLE)

        with st.container():
            st.markdown(f"""
            <div style="border-left: 5px solid {border_col}; background: white;
                        border-radius: 8px; padding: 16px 20px; margin-bottom: 12px;
                        box-shadow: 0 2px 6px rgba(0,0,0,0.07);">
                <b>Soal {s['no']}:</b> {s['soal']}
            </div>
            """, unsafe_allow_html=True)

            if not submitted:
                jawab = st.radio(f"Pilih jawaban untuk soal {s['no']}:",
                                 s["pilihan"], key=key_jaw, index=None,
                                 label_visibility="collapsed")
                if st.button(f"Jawab Soal {s['no']}", key=key_sub):
                    if jawab:
                        st.session_state.kuis_jawaban[s["no"]]   = jawab
                        st.session_state.kuis_submitted[s["no"]] = True
                        st.rerun()
                    else:
                        st.warning("Pilih salah satu jawaban terlebih dahulu.")
            else:
                css = "kuis-correct" if correct else "kuis-incorrect"
                icon = "✅" if correct else "❌"
                st.markdown(f"""
                <div class="{css}">
                    {icon} <b>Jawaban Anda: {jawab_user}</b><br>
                    💡 <b>Pembahasan:</b> {s['solusi']}
                </div>
                """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

    # Skor
    n_done    = len(st.session_state.kuis_submitted)
    n_correct = sum(
        st.session_state.kuis_jawaban.get(s["no"]) == s["jawaban"]
        for s in KUIS_SOAL
        if st.session_state.kuis_submitted.get(s["no"])
    )

    if n_done > 0:
        pct    = round(n_correct / 5 * 100)
        grade  = "Sangat Baik! 🏆" if pct >= 80 else ("Cukup Baik 👍" if pct >= 60 else "Perlu Belajar Lagi 📚")
        bg     = "#d4edda" if pct >= 80 else ("#fff3cd" if pct >= 60 else "#f8d7da")
        col    = "#155724" if pct >= 80 else ("#856404" if pct >= 60 else "#721c24")
        st.markdown(f"""
        <div style="background:{bg}; color:{col}; border-radius:12px;
                    padding:24px; text-align:center; margin-top:16px;">
            <h2 style="color:{col}; margin:0 0 6px 0;">{n_correct} / 5 Benar ({pct}%)</h2>
            <h3 style="color:{col}; margin:0;">{grade}</h3>
            <p style="margin:6px 0 0 0;">Soal dijawab: {n_done} dari 5</p>
        </div>
        """, unsafe_allow_html=True)

        if n_done == 5:
            if st.button("🔄 Reset Kuis", use_container_width=True):
                st.session_state.kuis_jawaban   = {}
                st.session_state.kuis_submitted = {}
                st.rerun()
    else:
        st.info("Jawab soal-soal di atas untuk melihat skor Anda.")


# ================================================================
# ROUTING UTAMA
# ================================================================
if   "Beranda"        in page: page_beranda()
elif "Konsep"         in page: page_konsep()
elif "Eksplorasi"     in page: page_kurva()
elif "Kuliner"        in page: page_kuliner()
elif "Busana"         in page: page_busana()
elif "Uji"            in page: page_uji()
elif "Kuis"           in page: page_kuis()

# Footer
st.markdown("""
<div class="footer">
    Developed by &nbsp;<b>I Nyoman Indhi Wiradika</b>&nbsp; — &nbsp;
    Statistika Dasar &nbsp;|&nbsp; Universitas Pendidikan Ganesha
</div>
""", unsafe_allow_html=True)
