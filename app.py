import io
import json
import urllib.parse
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import streamlit as st
import streamlit.components.v1 as components


# =====================================================================
# TAHAP 1: KONFIGURASI HALAMAN, GAYA TAMPILAN, ASET & INISIALISASI STATE
# =====================================================================
SVG_LOGO_MINERALYTICS = (
    '<svg width="78" height="78" viewBox="0 0 88 88" fill="none" xmlns="http://www.w3.org/2000/svg">'
    '<rect x="4" y="4" width="80" height="80" rx="22" fill="url(#logoGrad)" stroke="#F472B6" stroke-width="1.6"/>'
    '<polygon points="44,16 17,65 71,65" fill="rgba(255,255,255,0.08)" stroke="#FBCFE8" stroke-width="2.2" stroke-linejoin="round"/>'
    '<line x1="28" y1="45" x2="60" y2="45" stroke="#E9D5FF" stroke-width="1.4" stroke-dasharray="3 2.5"/>'
    '<line x1="44" y1="16" x2="38" y2="65" stroke="#F472B6" stroke-width="1.3" stroke-dasharray="2.5 2.5"/>'
    '<circle cx="44" cy="16" r="4.2" fill="#FFFFFF"/>'
    '<circle cx="17" cy="65" r="4.2" fill="#F472B6"/>'
    '<circle cx="71" cy="65" r="4.2" fill="#C084FC"/>'
    '<circle cx="47" cy="48" r="5" fill="#FBBF24" stroke="#1A102B" stroke-width="1.4"/>'
    '<defs><linearGradient id="logoGrad" x1="4" y1="4" x2="84" y2="84" gradientUnits="userSpaceOnUse">'
    '<stop offset="0%" stop-color="#3B1663"/><stop offset="100%" stop-color="#701A56"/>'
    "</linearGradient></defs></svg>"
)
FAVICON_DATA_URI = "data:image/svg+xml," + urllib.parse.quote(SVG_LOGO_MINERALYTICS)

st.set_page_config(
    page_title="Mineralytics",
    page_icon=FAVICON_DATA_URI,
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap');

        html, body, [class*="css"] {
            font-family: 'Plus Jakarta Sans', 'Segoe UI', Arial, sans-serif;
        }

        h1, h2, h3, h4, .display-font, div.stButton > button, [data-testid="stMetricValue"] {
            font-family: 'Plus Jakarta Sans', 'Segoe UI', Arial, sans-serif !important;
            letter-spacing: -0.01em;
        }

        .stApp {
            background: radial-gradient(circle at 15% 10%, #2C154A 0%, #120B1E 54%, #090510 100%);
            color: #FDF8FF;
        }

        .main .block-container {
            padding-top: 1.2rem;
            padding-bottom: 2.8rem;
            max-width: 1280px;
        }

        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        header[data-testid="stHeader"] {
            background: rgba(18, 11, 30, 0.72);
        }

        .home-hero {
            padding: 4px 0 14px 0;
            margin-bottom: 12px;
        }

        .home-hero-top {
            display: flex;
            align-items: center;
            gap: 18px;
        }

        .home-logo-plain {
            flex: 0 0 auto;
            display: flex;
            align-items: center;
            justify-content: center;
        }

        .home-heading-col {
            display: flex;
            flex-direction: column;
            gap: 6px;
        }

        .home-kicker {
            display: inline-block;
            width: fit-content;
            font-size: 0.72rem;
            font-weight: 700;
            letter-spacing: 0.08em;
            text-transform: uppercase;
            color: #FBCFE8;
            background: rgba(236, 72, 153, 0.20);
            border: 1px solid rgba(249, 168, 212, 0.40);
            padding: 4px 12px;
            border-radius: 999px;
        }

        .home-title {
            font-size: 2.1rem;
            font-weight: 700;
            line-height: 1.15;
            margin: 0;
            background: linear-gradient(90deg, #FFFFFF 0%, #FBCFE8 55%, #E9D5FF 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }

        .home-sub {
            font-size: 0.94rem;
            color: #F3E8FF;
            margin: 14px 0 0 0;
            line-height: 1.58;
            max-width: 820px;
        }

        .stat-highlight {
            background: linear-gradient(155deg, rgba(46, 21, 77, 0.95) 0%, rgba(28, 14, 48, 0.95) 100%);
            border: 1.5px solid rgba(244, 114, 182, 0.45);
            border-top: 4px solid #F472B6;
            border-radius: 18px;
            padding: 16px 18px;
            margin-bottom: 14px;
            box-shadow: 0 12px 26px rgba(236, 72, 153, 0.12);
        }

        .stat-label {
            font-size: 0.72rem;
            font-weight: 700;
            letter-spacing: 0.08em;
            text-transform: uppercase;
            color: #F9A8D4;
            margin-bottom: 6px;
        }

        .stat-main {
            font-size: 1.45rem;
            font-weight: 700;
            color: #FFFFFF;
            line-height: 1.2;
        }

        .stat-sub {
            font-size: 0.8rem;
            font-weight: 600;
            color: #E9D5FF;
            margin-top: 6px;
        }

        .menu-choice-card {
            background: linear-gradient(160deg, rgba(36, 17, 62, 0.95) 0%, rgba(20, 10, 35, 0.95) 100%);
            border: 1.5px solid rgba(192, 132, 252, 0.35);
            border-left: 5px solid #EC4899;
            border-radius: 20px;
            padding: 18px 20px 14px 20px;
            margin-bottom: 10px;
            min-height: 220px;
        }

        .menu-art-wrap {
            background: rgba(14, 7, 25, 0.75);
            border: 1px solid rgba(244, 114, 182, 0.22);
            border-radius: 14px;
            padding: 10px;
            margin-bottom: 12px;
            display: flex;
            align-items: center;
            justify-content: center;
            height: 84px;
        }

        .menu-choice-title {
            font-size: 1.1rem;
            font-weight: 700;
            color: #FFFFFF;
            margin: 0 0 6px 0;
        }

        .menu-choice-desc {
            font-size: 0.84rem;
            color: #DFCFFB;
            margin: 0;
            line-height: 1.48;
        }

        .view-banner {
            background: linear-gradient(120deg, #271242 0%, #3F195E 62%, #682158 100%);
            border: 1px solid rgba(244, 114, 182, 0.34);
            border-radius: 22px;
            padding: 20px 24px;
            margin-bottom: 18px;
            box-shadow: 0 14px 30px rgba(0, 0, 0, 0.4);
        }

        .view-title {
            font-size: 1.5rem;
            font-weight: 700;
            color: #FFFFFF;
            margin: 0;
            line-height: 1.25;
        }

        .view-desc {
            font-size: 0.88rem;
            color: #F3E8FF;
            margin: 6px 0 0 0;
            line-height: 1.5;
        }

        .geo-callout {
            background: linear-gradient(145deg, rgba(64, 24, 92, 0.96) 0%, rgba(33, 14, 56, 0.96) 100%);
            border: 1.5px solid rgba(249, 168, 212, 0.55);
            border-left: 6px solid #F472B6;
            border-radius: 18px;
            padding: 18px 22px;
            margin-top: 14px;
            margin-bottom: 12px;
        }

        .geo-callout-badge {
            display: inline-block;
            font-size: 0.74rem;
            font-weight: 700;
            letter-spacing: 0.08em;
            text-transform: uppercase;
            color: #FDF2F8;
            background: rgba(219, 39, 119, 0.35);
            border: 1px solid rgba(249, 168, 212, 0.5);
            padding: 3px 10px;
            border-radius: 999px;
            margin-bottom: 10px;
        }

        .geo-callout-title {
            font-size: 1.12rem;
            font-weight: 700;
            color: #FFFFFF;
            margin: 0 0 8px 0;
        }

        .geo-callout-body {
            font-size: 1.0rem;
            font-weight: 500;
            color: #FCE7F3;
            line-height: 1.65;
            margin: 0;
        }

        .sample-card {
            background: linear-gradient(160deg, rgba(36, 17, 62, 0.95) 0%, rgba(20, 10, 35, 0.96) 100%);
            border: 1.5px solid rgba(192, 132, 252, 0.35);
            border-radius: 18px;
            padding: 16px 20px;
            margin-top: 10px;
        }

        [data-testid="stDataFrame"] {
            background: linear-gradient(160deg, rgba(34, 17, 58, 0.94) 0%, rgba(19, 10, 34, 0.96) 100%);
            border: 1.5px solid rgba(244, 114, 182, 0.32);
            border-radius: 18px;
            padding: 6px;
            overflow: hidden;
        }

        [data-testid="stDataFrame"] [role="columnheader"] {
            background: linear-gradient(180deg, #4B1D6E 0%, #371552 100%) !important;
            color: #FCE7F3 !important;
            font-weight: 700 !important;
            font-size: 0.82rem !important;
            border-bottom: 1.5px solid rgba(244, 114, 182, 0.45) !important;
        }

        [data-testid="stDataFrame"] [role="gridcell"] {
            font-size: 0.85rem !important;
            color: #F8F4FF !important;
            border-color: rgba(192, 132, 252, 0.14) !important;
        }

        div.stButton > button {
            border-radius: 14px;
            font-weight: 700;
            font-size: 0.88rem;
            padding: 0.65rem 1.0rem;
            min-height: 46px;
            white-space: nowrap;
        }

        div.stButton > button[kind="primary"] {
            background: linear-gradient(135deg, #DB2777 0%, #9333EA 100%);
            border: 1px solid rgba(249, 168, 212, 0.55);
            color: #FFFFFF;
        }

        div.stButton > button[kind="secondary"] {
            border: 1px solid rgba(192, 132, 252, 0.35);
            background-color: #211238;
            color: #F8F4FF;
        }

        div.stButton > button[kind="secondary"]:hover {
            border-color: #F472B6;
            background-color: #2D174C;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

plt.rcParams.update(
    {
        "font.sans-serif": "DejaVu Sans",
        "figure.facecolor": "#1A102B",
        "axes.facecolor": "#1A102B",
        "axes.edgecolor": "#7E57B0",
        "text.color": "#F8F4FF",
        "xtick.color": "#E9D5FF",
        "ytick.color": "#E9D5FF",
    }
)

# Ilustrasi vektor SVG lengkap untuk seluruh kartu menu di halaman Home
SVG_MENU = {
    "terner": (
        '<svg width="144" height="66" viewBox="0 0 144 66" fill="none">'
        '<polygon points="72,6 22,58 122,58" fill="rgba(192,132,252,0.16)" stroke="#F472B6" stroke-width="2.1" stroke-linejoin="round"/>'
        '<line x1="48" y1="32" x2="96" y2="32" stroke="#E9D5FF" stroke-width="1.2" stroke-dasharray="3 2"/>'
        '<line x1="72" y1="6" x2="62" y2="58" stroke="#C084FC" stroke-width="1.2" stroke-dasharray="2.5 2.5"/>'
        '<circle cx="72" cy="6" r="4" fill="#FFFFFF"/><circle cx="22" cy="58" r="4" fill="#F472B6"/><circle cx="122" cy="58" r="4" fill="#C084FC"/>'
        '<circle cx="67" cy="36" r="4.8" fill="#FBBF24" stroke="#181028" stroke-width="1.2"/>'
        '<circle cx="84" cy="46" r="4.2" fill="#38BDF8" stroke="#181028" stroke-width="1.2"/></svg>'
    ),
    "zona": (
        '<svg width="144" height="66" viewBox="0 0 144 66" fill="none">'
        '<line x1="22" y1="56" x2="122" y2="56" stroke="#C084FC" stroke-width="1.5"/>'
        '<rect x="30" y="28" width="20" height="28" rx="4" fill="#9333EA"/>'
        '<rect x="62" y="14" width="20" height="42" rx="4" fill="#DB2777"/>'
        '<rect x="94" y="22" width="20" height="34" rx="4" fill="#F472B6"/>'
        '<polyline points="40,24 72,10 104,18" stroke="#FBCFE8" stroke-width="1.6" fill="none"/></svg>'
    ),
    "inspektur": (
        '<svg width="144" height="66" viewBox="0 0 144 66" fill="none">'
        '<polygon points="72,10 98,23 98,43 72,56 46,43 46,23" fill="rgba(147,51,234,0.18)" stroke="#F472B6" stroke-width="2"/>'
        '<polyline points="46,23 72,35 98,23" stroke="#E9D5FF" stroke-width="1.4" fill="none"/>'
        '<line x1="72" y1="35" x2="72" y2="56" stroke="#C084FC" stroke-width="1.4"/>'
        '<circle cx="72" cy="24" r="3.5" fill="#F8FAFC"/><circle cx="62" cy="40" r="3.5" fill="#F472B6"/><circle cx="82" cy="40" r="3.5" fill="#93C5FD"/></svg>'
    ),
    "kelas_mafik": (
        '<svg width="144" height="66" viewBox="0 0 144 66" fill="none">'
        '<rect x="24" y="34" width="28" height="20" rx="4" fill="#9333EA"/>'
        '<rect x="58" y="20" width="28" height="34" rx="4" fill="#DB2777"/>'
        '<rect x="92" y="10" width="28" height="44" rx="4" fill="#F472B6"/>'
        '<circle cx="38" cy="26" r="3" fill="#FBCFE8"/><circle cx="72" cy="13" r="3" fill="#FFFFFF"/></svg>'
    ),
    "outliers": (
        '<svg width="144" height="66" viewBox="0 0 144 66" fill="none">'
        '<line x1="22" y1="54" x2="122" y2="54" stroke="#C084FC" stroke-width="1.4"/>'
        '<circle cx="38" cy="42" r="4.5" fill="#C084FC"/><circle cx="56" cy="38" r="4.5" fill="#C084FC"/>'
        '<circle cx="72" cy="44" r="4.5" fill="#9333EA"/><circle cx="84" cy="36" r="4.5" fill="#C084FC"/>'
        '<circle cx="108" cy="14" r="7.5" fill="#F472B6" stroke="#FFFFFF" stroke-width="1.6"/>'
        '<line x1="108" y1="22" x2="108" y2="54" stroke="#F472B6" stroke-width="1.2" stroke-dasharray="2.5 2.5"/></svg>'
    ),
    "tabel": (
        '<svg width="144" height="66" viewBox="0 0 144 66" fill="none">'
        '<rect x="24" y="10" width="96" height="46" rx="6" fill="rgba(24,12,42,0.8)" stroke="#C084FC" stroke-width="1.7"/>'
        '<line x1="24" y1="23" x2="120" y2="23" stroke="#F472B6" stroke-width="1.5"/>'
        '<line x1="24" y1="39" x2="120" y2="39" stroke="#C084FC" stroke-width="1.1" stroke-dasharray="2 2"/>'
        '<line x1="56" y1="10" x2="56" y2="56" stroke="#C084FC" stroke-width="1.2"/>'
        '<line x1="88" y1="10" x2="88" y2="56" stroke="#C084FC" stroke-width="1.2"/></svg>'
    ),
    "cleaning": (
        '<svg width="144" height="66" viewBox="0 0 144 66" fill="none">'
        '<rect x="26" y="11" width="92" height="44" rx="8" fill="rgba(24,12,42,0.8)" stroke="#F472B6" stroke-width="1.7"/>'
        '<polyline points="37,25 42,30 51,20" stroke="#4ADE80" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round" fill="none"/>'
        '<line x1="60" y1="25" x2="106" y2="25" stroke="#E9D5FF" stroke-width="1.6"/>'
        '<polyline points="37,42 42,47 51,37" stroke="#F472B6" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round" fill="none"/>'
        '<line x1="60" y1="42" x2="96" y2="42" stroke="#C084FC" stroke-width="1.6"/></svg>'
    ),
    "panduan": (
        '<svg width="144" height="66" viewBox="0 0 144 66" fill="none">'
        '<path d="M28 14 C44 12, 58 14, 72 18 C86 14, 100 12, 116 14 L116 52 C100 50, 86 52, 72 56 C58 52, 44 50, 28 52 Z" fill="rgba(147,51,234,0.16)" stroke="#F472B6" stroke-width="1.8"/>'
        '<line x1="72" y1="18" x2="72" y2="56" stroke="#E9D5FF" stroke-width="1.5"/>'
        '<line x1="38" y1="26" x2="62" y2="25" stroke="#C084FC" stroke-width="1.3"/>'
        '<line x1="82" y1="25" x2="106" y2="26" stroke="#C084FC" stroke-width="1.3"/></svg>'
    ),
}


def picu_scroll_ke_atas():
    """Menandai perpindahan halaman agar tampilan bergeser ke paling atas."""
    st.session_state.scroll_seq = st.session_state.get("scroll_seq", 0) + 1
    st.session_state.perlu_scroll_atas = True


def render_scroll_ke_atas_jika_perlu():
    """Menggeser anchor paling atas ke dalam viewport saat berpindah halaman."""
    st.markdown('<div id="top-anchor"></div>', unsafe_allow_html=True)
    if st.session_state.get("perlu_scroll_atas"):
        seq = st.session_state.get("scroll_seq", 0)
        st.session_state.perlu_scroll_atas = False
        components.html(
            f"""
            <script>
              (function() {{
                const runScroll = () => {{
                  try {{
                    const pDoc = window.parent.document;
                    const anchor = pDoc.getElementById("top-anchor");
                    if (anchor) anchor.scrollIntoView({{ behavior: "instant", block: "start" }});
                    const appView = pDoc.querySelector('[data-testid="stAppViewContainer"]');
                    const mainEl = pDoc.querySelector('section.main');
                    if (appView) appView.scrollTop = 0;
                    if (mainEl) mainEl.scrollTop = 0;
                    window.parent.scrollTo(0, 0);
                  }} catch (e) {{
                    window.scrollTo(0, 0);
                  }}
                }};
                runScroll();
                requestAnimationFrame(runScroll);
                setTimeout(runScroll, 80);
                setTimeout(runScroll, 220);
              }})(); // seq:{seq}
            </script>
            """,
            height=0,
        )


def klasifikasi_qapf_nilai(q_norm: float, p_ap: float) -> str:
    """Mengklasifikasikan batuan plutonik Streckeisen QAPF dari Q_norm (%) dan rasio P/(A+P)."""
    if q_norm >= 60:
        return "Quartzolite"
    if q_norm >= 20:
        if p_ap < 0.10:
            return "Alkali Feldspar Granite"
        if p_ap < 0.65:
            return "Granite"
        if p_ap < 0.90:
            return "Granodiorite"
        return "Tonalite"
    if q_norm >= 5:
        if p_ap < 0.10:
            return "Quartz Alkali Feldspar Syenite"
        if p_ap < 0.65:
            return "Quartz Syenite / Quartz Monzonite"
        if p_ap < 0.90:
            return "Quartz Monzodiorite / Quartz Monzogabbro"
        return "Quartz Diorite / Quartz Gabbro"
    if p_ap < 0.10:
        return "Alkali Feldspar Syenite"
    if p_ap < 0.65:
        return "Syenite / Monzonite"
    if p_ap < 0.90:
        return "Monzodiorite / Monzogabbro"
    return "Diorite / Gabbro"


def gaya_matriks_korelasi(df_corr: pd.DataFrame):
    """Memberikan warna latar lembut dan teks kontras tinggi pada matriks korelasi."""
    def _warnai_sel(val):
        if pd.isna(val):
            return "background-color: #24133B; color: #D8B4FE;"
        v = float(val)
        if v >= 0.6:
            return "background-color: #831843; color: #FDF2F8; font-weight: 700;"
        if v >= 0.2:
            return "background-color: #581C87; color: #F3E8FF; font-weight: 600;"
        if v <= -0.6:
            return "background-color: #312E81; color: #E0E7FF; font-weight: 700;"
        if v <= -0.2:
            return "background-color: #3B0764; color: #EDE9FE; font-weight: 600;"
        return "background-color: #1E1133; color: #E9D5FF;"

    return df_corr.round(2).style.map(_warnai_sel).format("{:.2f}", na_rep="-")


def buat_interpretasi_geosains(df_sub: pd.DataFrame) -> str:
    """Menyusun ringkasan interpretasi petrologi batuan beku plutonik dari data aktif."""
    q_m = df_sub["Q_norm"].mean()
    rap_m = df_sub["Rasio_P_AP"].mean()
    kelas_top = df_sub["Kelas_QAPF"].mode()[0]
    m_vals = df_sub["M_Mafik"].dropna()
    m_teks = f"Indeks warna mafik rata-rata {m_vals.mean():.1f}%." if not m_vals.empty else ""

    if q_m >= 20 and rap_m < 0.65:
        tren = (
            f"Didominasi bidang {kelas_top} (Q_norm rata-rata {q_m:.1f}%, rasio P/(A+P) {rap_m:.2f}), "
            f"mencirikan komposisi felsik hingga granitoid yang umumnya terbentuk pada diferensiasi magma lanjut."
        )
    elif q_m >= 20 and rap_m >= 0.65:
        tren = (
            f"Didominasi bidang {kelas_top} (Q_norm rata-rata {q_m:.1f}%, rasio P/(A+P) {rap_m:.2f}), "
            f"menunjukkan kuarsa signifikan dengan dominasi plagioklas dibanding alkali feldspar."
        )
    elif q_m < 20 and rap_m >= 0.65:
        tren = (
            f"Cenderung ke bidang {kelas_top} (Q_norm rata-rata {q_m:.1f}%, rasio P/(A+P) {rap_m:.2f}), "
            f"menandakan karakter lebih intermediet-mafik dengan kelimpahan plagioklas dan kuarsa rendah."
        )
    else:
        tren = (
            f"Berada pada rentang transisi sekitar {kelas_top} (Q_norm rata-rata {q_m:.1f}%, rasio P/(A+P) {rap_m:.2f}), "
            f"mengindikasikan variasi komposisi lokal antar-sampel atau antar-zona intrusi."
        )
    return f"{tren} {m_teks}".strip()


def tampilkan_viewer_batuan_3d(kelas_nama: str, q_norm: float, a_norm: float, p_norm: float, m_val: float = 15.0):
    """Menampilkan blok kristal 3D dengan bentuk kristal berbeda per mineral & proporsi responsif Q/A/P/M."""
    payload = {
        "kelas": str(kelas_nama),
        "q": float(q_norm),
        "a": float(a_norm),
        "p": float(p_norm),
        "m": float(m_val) if not np.isnan(m_val) else 15.0,
    }
    html_3d = f"""
    <!DOCTYPE html><html><head><style>
      body {{ margin:0; padding:0; background:transparent; font-family:'Plus Jakarta Sans','Segoe UI',sans-serif; color:#FDF8FF; }}
      .rock3d-box {{ background:linear-gradient(155deg,rgba(35,17,60,0.96),rgba(17,9,30,0.98)); border:1.5px solid rgba(244,114,182,0.45); border-radius:18px; padding:12px 14px; }}
      .rock3d-top {{ display:flex; justify-content:space-between; align-items:center; gap:8px; margin-bottom:8px; }}
      .rock3d-title {{ font-size:0.95rem; font-weight:700; }}
      .rock3d-badge {{ font-size:0.73rem; font-weight:700; color:#FBCFE8; background:rgba(219,39,119,0.28); padding:3px 10px; border-radius:999px; white-space:nowrap; }}
      canvas {{ width:100%; height:205px; border-radius:14px; background:radial-gradient(circle at 50% 42%,#2D164E 0%,#120920 100%); cursor:grab; display:block; }}
      .rock3d-controls {{ display:flex; justify-content:space-between; align-items:center; margin-top:8px; gap:8px; flex-wrap:wrap; }}
      button {{ background:rgba(147,51,234,0.28); color:#FDF8FF; border:1px solid rgba(244,114,182,0.45); border-radius:8px; padding:5px 10px; font-size:0.74rem; font-weight:600; cursor:pointer; }}
      button:hover {{ background:rgba(219,39,119,0.38); }}
    </style></head><body>
      <div class="rock3d-box">
        <div class="rock3d-top">
          <div class="rock3d-title" id="rockTitle">Blok Kristal 3D</div>
          <div class="rock3d-badge" id="rockBadge">QAPF 3D</div>
        </div>
        <canvas id="rockCanvas" width="540" height="205"></canvas>
        <div class="rock3d-controls">
          <span style="font-size:0.74rem;color:#E9D5FF;">Drag untuk memutar • Heksagon Putih: Quartz (Q), Prismatik Pink: Alkali Feldspar (A), Lath Biru: Plagioclase (P), Belah Ketupat Gelap: Mafik (M)</span>
          <div>
            <button id="toggleSpin" type="button">Auto-Putar: ON</button>
            <button id="resetView" type="button">Reset Sudut</button>
          </div>
        </div>
      </div>
      <script>
        const cfg = {json.dumps(payload)};
        const canvas = document.getElementById("rockCanvas");
        const ctx = canvas.getContext("2d");
        document.getElementById("rockTitle").textContent = "Blok Kristal 3D — " + cfg.kelas;
        document.getElementById("rockBadge").textContent = "Q " + cfg.q.toFixed(0) + "% • A " + cfg.a.toFixed(0) + "% • P " + cfg.p.toFixed(0) + "%";

        let rotX = -0.36, rotY = 0.62, autoSpin = true, isDragging = false, lastX = 0, lastY = 0, seed = 17;
        for (let i = 0; i < cfg.kelas.length; i++) seed = (seed * 131 + cfg.kelas.charCodeAt(i)) % 1000000007;
        const rand = () => ((seed = (seed * 1664525 + 1013904223) % 4294967296) / 4294967296);

        const tot = Math.max(1, cfg.q + cfg.a + cfg.p);
        const fQ = cfg.q / tot, fA = cfg.a / tot;
        const effM = Math.min(0.42, Math.max(0.06, (cfg.m / 100.0) * 0.55 + (1 - fQ) * (cfg.p / tot) * 0.25));

        const crystals = Array.from({{length: 52}}, () => {{
          const r = rand();
          const type = r < effM ? "M" : (r < effM + fQ * (1 - effM) ? "Q" : (r < effM + (fQ + fA) * (1 - effM) ? "A" : "P"));
          const rad = 0.22 + Math.cbrt(rand()) * 0.56;
          const u = rand() * 2 - 1;
          const th = rand() * Math.PI * 2;
          const s = Math.sqrt(Math.max(0, 1 - u * u)) * rad;
          return {{
            x: s * Math.cos(th),
            y: u * rad * 0.78,
            z: s * Math.sin(th),
            w: type === "P" ? 13 + rand() * 5 : 10 + rand() * 5,
            h: type === "P" ? 6 + rand() * 2.5 : 8 + rand() * 4,
            type,
            tilt: (rand() - 0.5) * 0.9
          }};
        }});

        function rot3D(vx, vy, vz) {{
          let x1 = vx * Math.cos(rotY) + vz * Math.sin(rotY);
          let z1 = -vx * Math.sin(rotY) + vz * Math.cos(rotY);
          return {{
            x: x1,
            y: vy * Math.cos(rotX) - z1 * Math.sin(rotX),
            z: vy * Math.sin(rotX) + z1 * Math.cos(rotX)
          }};
        }}
const boxCorners = [
          [-0.72, -0.58, -0.72], [0.72, -0.58, -0.72],
          [0.72,  0.58, -0.72], [-0.72,  0.58, -0.72],
          [-0.72, -0.58,  0.72], [0.72, -0.58,  0.72],
          [0.72,  0.58,  0.72], [-0.72,  0.58,  0.72]
        ];
        const boxEdges = [
          [0, 1], [1, 2], [2, 3], [3, 0],
          [4, 5], [5, 6], [6, 7], [7, 4],
          [0, 4], [1, 5], [2, 6], [3, 7]
        ];

   const rockVertices = [
          [ 0.18, -0.92,  0.24], [ 0.94, -0.52,  0.42], [ 0.78,  0.38,  0.76],
          [ 0.12,  0.88,  0.48], [-0.84,  0.56,  0.58], [-0.92, -0.44,  0.28],
          [-0.24, -0.84, -0.56], [ 0.72, -0.50, -0.68], [ 0.76,  0.46, -0.62],
          [-0.10,  0.84, -0.70], [-0.82,  0.44, -0.54], [-0.78, -0.56, -0.58]
        ];
        const rockFaces = [
          [0, 1, 2, 3, 4, 5],
          [6, 11, 10, 9, 8, 7],
          [0, 6, 7, 1],
          [1, 7, 8, 2],
          [2, 8, 9, 3],
          [3, 9, 10, 4],
          [4, 10, 11, 5],
          [5, 11, 6, 0]
        ];
        const rockEdges = [
          [0, 1], [1, 2], [2, 3], [3, 4], [4, 5], [5, 0],
          [6, 7], [7, 8], [8, 9], [9, 10], [10, 11], [11, 6],
          [0, 6], [1, 7], [2, 8], [3, 9], [4, 10], [5, 11]
        ];

        function draw() {{
          ctx.clearRect(0, 0, canvas.width, canvas.height);
          const cx = canvas.width / 2, cy = canvas.height / 2, scale = 58;

          const projVerts = rockVertices.map(([vx, vy, vz]) => {{
            const r = rot3D(vx, vy, vz);
            return {{ x: cx + r.x * scale, y: cy + r.y * scale, z: r.z }};
          }});

          // 1. Gambar shading transparan pada sisi/faset belakang dan tengah
          const sortedFaces = rockFaces
            .map(idxList => {{
              const pts = idxList.map(i => projVerts[i]);
              const avgZ = pts.reduce((acc, p) => acc + p.z, 0) / pts.length;
              return {{ pts, avgZ }};
            }})
            .sort((a, b) => a.avgZ - b.avgZ);

          ctx.save();
          sortedFaces.forEach(({{ pts, avgZ }}) => {{
            const shade = Math.max(0.05, Math.min(0.24, (avgZ + 0.85) * 0.14));
            ctx.beginPath();
            pts.forEach((p, idx) => {{
              if (idx === 0) ctx.moveTo(p.x, p.y);
              else ctx.lineTo(p.x, p.y);
            }});
            ctx.closePath();
            ctx.fillStyle = avgZ >= 0
              ? `rgba(244, 114, 182, ${{shade.toFixed(3)}})`
              : `rgba(168, 85, 247, ${{(shade * 0.75).toFixed(3)}})`;
            ctx.fill();
          }});
          ctx.restore();

          // 2. Gambar rusuk/kerangka bongkahan batu 3D
          ctx.save();
          ctx.lineJoin = "miter";
          ctx.lineCap = "square";
          rockEdges.forEach(([i, j]) => {{
            const p1 = projVerts[i], p2 = projVerts[j];
            const avgZ = (p1.z + p2.z) * 0.5;
            ctx.beginPath();
            ctx.setLineDash(avgZ < -0.15 ? [4, 4] : []);
            ctx.strokeStyle = avgZ < -0.15
              ? "rgba(192, 132, 252, 0.30)"
              : "rgba(244, 114, 182, 0.68)";
            ctx.lineWidth = avgZ < -0.15 ? 1.0 : 1.65;
            ctx.moveTo(p1.x, p1.y);
            ctx.lineTo(p2.x, p2.y);
            ctx.stroke();
          }});
          ctx.setLineDash([]);
          ctx.restore();

          // 3. Gambar butiran kristal mineral di dalam bongkahan
          crystals
            .map(c => ({{...c, ...rot3D(c.x, c.y, c.z)}}))
            .sort((a, b) => a.z - b.z)
            .forEach(item => {{
              if (item.z < -0.68) return;
              const depthAlpha = Math.max(0.35, Math.min(1.0, (item.z + 0.85) / 1.65));
              ctx.save();
              ctx.globalAlpha = depthAlpha;
              ctx.translate(cx + item.x * scale, cy + item.y * scale);
              ctx.rotate(item.tilt);
              ctx.beginPath();
              if (item.type === "Q") {{
                for (let k = 0; k < 6; k++) {{
                  const ang = (k / 6) * Math.PI * 2;
                  ctx.lineTo(Math.cos(ang) * item.w * 0.54, Math.sin(ang) * item.h * 0.54);
                }}
                ctx.closePath();
                ctx.fillStyle = "#F8FAFC";
              }} else if (item.type === "A") {{
                ctx.rect(-item.w * 0.55, -item.h * 0.45, item.w * 1.1, item.h * 0.9);
                ctx.fillStyle = "#F472B6";
              }} else if (item.type === "P") {{
                ctx.rect(-item.w * 0.62, -item.h * 0.34, item.w * 1.24, item.h * 0.68);
                ctx.fillStyle = "#93C5FD";
              }} else {{
                ctx.moveTo(0, -item.h * 0.58);
                ctx.lineTo(item.w * 0.58, 0);
                ctx.lineTo(0, item.h * 0.58);
                ctx.lineTo(-item.w * 0.58, 0);
                ctx.closePath();
                ctx.fillStyle = "#181129";
              }}
              ctx.fill();
              ctx.strokeStyle = "#E9D5FF";
              ctx.lineWidth = 0.95;
              ctx.stroke();
              ctx.restore();
            }});

          if (autoSpin && !isDragging) rotY += 0.01;
          requestAnimationFrame(draw);
        }}

        canvas.addEventListener("mousedown", e => {{ isDragging = true; lastX = e.clientX; lastY = e.clientY; }});
        window.addEventListener("mouseup", () => isDragging = false);
        window.addEventListener("mousemove", e => {{
          if (!isDragging) return;
          rotY += (e.clientX - lastX) * 0.012;
          rotX = Math.max(-1.15, Math.min(1.15, rotX + (e.clientY - lastY) * 0.012));
          lastX = e.clientX;
          lastY = e.clientY;
        }});
        document.getElementById("toggleSpin").addEventListener("click", function() {{
          autoSpin = !autoSpin;
          this.textContent = "Auto-Putar: " + (autoSpin ? "ON" : "OFF");
        }});
        document.getElementById("resetView").addEventListener("click", () => {{ rotX = -0.36; rotY = 0.62; }});
        draw();
      </script></body></html>
    """
    components.html(html_3d, height=295)


def buat_dataset_sintetis() -> pd.DataFrame:
    """Membuat dataset sintetis komposisi modal (%) batuan plutonik beserta baris anomali."""
    rng = np.random.default_rng(42)
    rows = []
    profil_zona = {
        "Zona Utara (Granitoid)": (36, 26, 22, 15),
        "Zona Tengah (Intermediet)": (16, 14, 44, 26),
        "Zona Selatan (Gabbroik)": (4, 4, 54, 38),
    }
    idx = 1
    for zona, (q_b, a_b, p_b, m_b) in profil_zona.items():
        for _ in range(10):
            rows.append(
                {
                    "Sample_ID": f"IG-{idx:02d}",
                    "Zona_Intrusi": zona,
                    "Q": max(0.0, round(float(q_b + rng.normal(0, 5.0)), 1)),
                    "A": max(0.0, round(float(a_b + rng.normal(0, 4.0)), 1)),
                    "P": max(1.0, round(float(p_b + rng.normal(0, 4.5)), 1)),
                    "M_Mafik": max(2.0, round(float(m_b + rng.normal(0, 4.0)), 1)),
                }
            )
            idx += 1
    df = pd.DataFrame(rows)
    df.loc[2, "Q"] = np.nan
    df.loc[13, "P"] = -4.5
    df.loc[22, ["Q", "A", "P"]] = [0.0, 0.0, 0.0]
    return df


for k, v in [
    ("halaman_aktif", "home"),
    ("perlu_scroll_atas", False),
    ("preset_zona", "Semua"),
    ("idx_sampel", 0),
    ("sim_q", 32.0),
    ("sim_a", 26.0),
    ("sim_p", 24.0),
]:
    if k not in st.session_state:
        st.session_state[k] = v

render_scroll_ke_atas_jika_perlu()


# =====================================================================
# TAHAP 2: PEMBERSIHAN DATA, VALIDASI & KLASIFIKASI STRECKEISEN QAPF
# =====================================================================
def proses_cleaning_dan_klasifikasi(df: pd.DataFrame):
    """Membersihkan baris anomali Q/A/P, menormalisasi ke 100%, dan menetapkan kelas QAPF."""
    if df is None or df.empty:
        return None, None, "Dataset kosong atau tidak memiliki baris data."
    required_cols = {"Sample_ID", "Q", "A", "P"}
    if not required_cols.issubset(set(df.columns)):
        missing = ", ".join(sorted(required_cols - set(df.columns)))
        return None, None, f"Kolom wajib belum lengkap. Hilang: {missing}"

    work = df.copy()
    work["Sample_ID"] = work["Sample_ID"].astype(str).str.strip()
    work["Zona_Intrusi"] = (
        work["Zona_Intrusi"].fillna("Zona Tidak Diketahui").astype(str).str.strip()
        if "Zona_Intrusi" in work.columns
        else "Zona Utama"
    )
    if "M_Mafik" not in work.columns:
        work["M_Mafik"] = np.nan
    for col in ["Q", "A", "P", "M_Mafik"]:
        work[col] = pd.to_numeric(work[col], errors="coerce")

    reasons = []
    for _, r in work.iterrows():
        masalah = []
        if not r["Sample_ID"] or r["Sample_ID"].lower() == "nan":
            masalah.append("Sample_ID kosong")
        if r[["Q", "A", "P"]].isna().any():
            masalah.append("Nilai Q/A/P kosong atau bukan angka")
        if (r[["Q", "A", "P"]] < 0).any():
            masalah.append("Nilai Q/A/P negatif")
        if r[["Q", "A", "P"]].notna().all() and (r["Q"] + r["A"] + r["P"]) <= 0:
            masalah.append("Total Q + A + P <= 0")
        reasons.append("; ".join(masalah) if masalah else "")

    work["Alasan_Invalid"] = reasons
    df_invalid = work[work["Alasan_Invalid"] != ""].copy()
    df_valid = work[work["Alasan_Invalid"] == ""].drop(columns=["Alasan_Invalid"]).copy()
    if df_valid.empty:
        return df_valid, df_invalid, "Seluruh baris tidak valid setelah proses pembersihan."

    total_qap = df_valid["Q"] + df_valid["A"] + df_valid["P"]
    df_valid["Q_norm"] = (df_valid["Q"] / total_qap) * 100.0
    df_valid["A_norm"] = (df_valid["A"] / total_qap) * 100.0
    df_valid["P_norm"] = (df_valid["P"] / total_qap) * 100.0
    df_valid["Rasio_P_AP"] = np.where(
        (df_valid["A_norm"] + df_valid["P_norm"]) > 0,
        df_valid["P_norm"] / (df_valid["A_norm"] + df_valid["P_norm"]),
        0.0,
    )
    df_valid["Kelas_QAPF"] = [
        klasifikasi_qapf_nilai(q_v, p_ap_v)
        for q_v, p_ap_v in zip(df_valid["Q_norm"], df_valid["Rasio_P_AP"])
    ]
    return df_valid, df_invalid, None


def konversi_ke_xy_terner(q_series, a_series, p_series):
    """Mengonversi nilai Q, A, P ternormalisasi ke koordinat (x, y) segitiga sama sisi."""
    q_f = np.asarray(q_series, dtype=float) / 100.0
    p_f = np.asarray(p_series, dtype=float) / 100.0
    h = np.sqrt(3.0) / 2.0
    return p_f + 0.5 * q_f, h * q_f


if st.session_state.halaman_aktif == "home":
    st.markdown(
        f'<div class="home-hero"><div class="home-hero-top"><div class="home-logo-plain">{SVG_LOGO_MINERALYTICS}</div>'
        f'<div class="home-heading-col"><div class="home-kicker">Igneous Petrology • Streckeisen QAPF</div>'
        f'<div class="home-title">Mineralytics</div></div></div>'
        f'<p class="home-sub">Klasifikasi modal batuan beku plutonik, validasi kualitas data, '
        f'analisis statistik &amp; korelasi zona intrusi, serta inspeksi komposisi sampel.</p></div>',
        unsafe_allow_html=True,
    )
    up_col, rst_col = st.columns([3.0, 1.0])
    with up_col:
        uploaded_file = st.file_uploader("Unggah CSV (Sample_ID, Q, A, P)", type=["csv"], label_visibility="collapsed")
    with rst_col:
        if st.button("Reset Data Sample", type="secondary", use_container_width=True):
            st.session_state.preset_zona = "Semua"
            st.session_state.idx_sampel = 0
            st.session_state["pakai_custom"] = False
            st.rerun()
    if uploaded_file is not None:
        try:
            raw_bytes = uploaded_file.getvalue().decode("utf-8-sig", errors="replace")
            sep_detected = (
                ";"
                if raw_bytes.splitlines()[:1]
                and ";" in raw_bytes.splitlines()[0]
                and "," not in raw_bytes.splitlines()[0]
                else ","
            )
            st.session_state["df_raw_custom"] = pd.read_csv(io.StringIO(raw_bytes), sep=sep_detected)
            st.session_state["pakai_custom"] = True
        except Exception as exc:
            st.error(f"Gagal membaca file CSV: {exc}")
            st.stop()

df_raw = (
    st.session_state["df_raw_custom"]
    if (st.session_state.get("pakai_custom") and "df_raw_custom" in st.session_state)
    else buat_dataset_sintetis()
)
df_clean, df_invalid, err_msg = proses_cleaning_dan_klasifikasi(df_raw)
if err_msg:
    st.error(err_msg)
    if df_invalid is not None and not df_invalid.empty:
        st.dataframe(df_invalid, use_container_width=True)
    st.stop()

zona_list = sorted(df_clean["Zona_Intrusi"].unique())
df_view = (
    df_clean.copy()
    if (st.session_state.preset_zona == "Semua" or st.session_state.preset_zona not in zona_list)
    else df_clean[df_clean["Zona_Intrusi"] == st.session_state.preset_zona].copy()
)
rata_q, rata_a, rata_p = df_view["Q_norm"].mean(), df_view["A_norm"].mean(), df_view["P_norm"].mean()
rata_p_ap, kelas_dominan = df_view["Rasio_P_AP"].mean(), df_view["Kelas_QAPF"].mode()[0]
rata_mafik = df_view["M_Mafik"].mean() if df_view["M_Mafik"].notna().any() else np.nan
teks_mafik = f"{rata_mafik:.1f}%" if not np.isnan(rata_mafik) else "N/A"
interpretasi_aktif = buat_interpretasi_geosains(df_view)


# =====================================================================
# TAHAP 3: HALAMAN HOME (METRIK UTAMA, FILTER ZONA & KARTU MENU)
# =====================================================================
if st.session_state.halaman_aktif == "home":
    m1, m2, m3, m4 = st.columns(4)
    for col_m, lbl, val, sub in [
        (m1, "Sampel Valid", f"{len(df_view)} / {len(df_clean)}", f"{len(df_invalid)} anomali tersaring"),
        (m2, "Kelas Dominan", kelas_dominan, f"Q_norm rata-rata {rata_q:.1f}%"),
        (m3, "Rasio P / (A + P)", f"{rata_p_ap:.2f}", f"A {rata_a:.1f}% • P {rata_p:.1f}%"),
        (m4, "Indeks Mafik (M)", teks_mafik, "Rata-rata komposisi mafik"),
    ]:
        with col_m:
            st.markdown(
                f'<div class="stat-highlight"><div class="stat-label">{lbl}</div><div class="stat-main">{val}</div><div class="stat-sub">{sub}</div></div>',
                unsafe_allow_html=True,
            )

    st.markdown("#### Pilih Zona Intrusi")
    z_cols = st.columns(len(zona_list) + 1)
    with z_cols[0]:
        if st.button(
            "Semua Zona (Aktif)" if st.session_state.preset_zona == "Semua" else "Semua Zona",
            type="primary" if st.session_state.preset_zona == "Semua" else "secondary",
            use_container_width=True,
        ):
            st.session_state.preset_zona = "Semua"
            st.session_state.idx_sampel = 0
            st.rerun()
    for idx_z, nama_z in enumerate(zona_list, start=1):
        with z_cols[idx_z]:
            aktif_z = st.session_state.preset_zona == nama_z
            if st.button(
                f"{nama_z} (Aktif)" if aktif_z else nama_z,
                type="primary" if aktif_z else "secondary",
                use_container_width=True,
            ):
                st.session_state.preset_zona = nama_z
                st.session_state.idx_sampel = 0
                st.rerun()

    st.markdown("#### Klik Pilihan Menu")
    daftar_menu = [
        ("terner", "Diagram Terner Q-A-P", "Plot komposisi modal pada diagram segitiga Streckeisen.", "Buka Diagram Terner"),
        ("zona", "Statistik, Korelasi & Zona", "Bandingkan rata-rata zona, korelasi antar-variabel, dan tren geologi.", "Buka Statistik & Korelasi"),
        ("inspektur", "Inspektur Sampel & Simulasi", "Uji komposisi modal dengan blok kristal 3D dan telusuri sampel.", "Buka Inspektur & Simulasi"),
        ("kelas_mafik", "Distribusi Kelas & Mafik", "Sebaran kelas batuan QAPF dan indeks mafik per zona intrusi.", "Buka Kelas & Mafik"),
        ("outliers", "Sampel Ekstrem & Outliers", "Identifikasi sampel tertinggi atau terendah pada metrik terpilih.", "Buka Sampel Ekstrem"),
        ("tabel", "Tabel Data & Ekspor CSV", "Saring data berdasarkan kelas batuan QAPF dan unduh hasil CSV.", "Buka Tabel & Ekspor"),
        ("cleaning", "Log Pembersihan & Validasi", "Periksa baris anomali yang dipisahkan saat pembersihan data.", "Buka Log Cleaning"),
        ("panduan", "Panduan QAPF & Format CSV", "Acuan batas Streckeisen QAPF, kalkulator batas, dan contoh CSV.", "Buka Panduan QAPF"),
    ]
    for start_i in range(0, len(daftar_menu), 3):
        cols_row = st.columns(len(daftar_menu[start_i : start_i + 3]))
        for col_m, (key_m, judul_m, desk_m, lbl_btn) in zip(cols_row, daftar_menu[start_i : start_i + 3]):
            with col_m:
                st.markdown(
                    f'<div class="menu-choice-card"><div class="menu-art-wrap">{SVG_MENU[key_m]}</div>'
                    f'<div class="menu-choice-title">{judul_m}</div><p class="menu-choice-desc">{desk_m}</p></div>',
                    unsafe_allow_html=True,
                )
                if st.button(lbl_btn, key=f"go_{key_m}", type="primary", use_container_width=True):
                    st.session_state.halaman_aktif = key_m
                    picu_scroll_ke_atas()
                    st.rerun()


# =====================================================================
# TAHAP 4: HALAMAN MENU ANALISIS & INTERAKSI
# =====================================================================
else:
    if st.session_state.halaman_aktif == "terner":
        st.markdown(
            '<div class="view-banner"><div class="view-title">Diagram Terner Streckeisen Q - A - P</div>'
            '<p class="view-desc">Atur sorotan zona, ukuran titik, label ID, dan garis batas QAPF.</p></div>',
            unsafe_allow_html=True,
        )
        kiri, kanan = st.columns([1.0, 1.55])
        with kiri:
            sorot_zona = st.selectbox("Sorot Zona Intrusi", options=["Semua Zona"] + zona_list)
            ukuran_pt = st.slider("Ukuran Titik", 45, 160, 85, 5)
            show_labels = st.checkbox("Tampilkan label Sample_ID", value=False)
            show_grid_qapf = st.checkbox("Tampilkan garis batas QAPF", value=True)
            st.markdown(
                f'<div class="geo-callout"><div class="geo-callout-badge">Analisis Geosains</div>'
                f'<div class="geo-callout-title">Interpretasi Geologi</div><p class="geo-callout-body">{interpretasi_aktif}</p></div>',
                unsafe_allow_html=True,
            )
        with kanan:
            fig, ax = plt.subplots(figsize=(6.0, 5.2))
            h = np.sqrt(3.0) / 2.0
            ax.add_patch(
                plt.Polygon(
                    [[0.0, 0.0], [1.0, 0.0], [0.5, h]],
                    closed=True,
                    facecolor="#24143B",
                    edgecolor="#F472B6",
                    linewidth=1.5,
                )
            )
            if show_grid_qapf:
                for q_lvl in [20.0, 60.0]:
                    qf, yq = q_lvl / 100.0, h * (q_lvl / 100.0)
                    ax.plot([0.5 * qf, 1.0 - 0.5 * qf], [yq, yq], linestyle="--", color="#C084FC", linewidth=0.95)
                for ratio in [0.10, 0.65, 0.90]:
                    ax.plot([0.5, ratio], [h, 0.0], linestyle=":", color="#A855F7", linewidth=0.9)
            palet_up = ["#F472B6", "#C084FC", "#FBBF24", "#38BDF8"]
            for i, (zona, grp) in enumerate(df_view.groupby("Zona_Intrusi")):
                xs, ys = konversi_ke_xy_terner(grp["Q_norm"], grp["A_norm"], grp["P_norm"])
                is_sorot = (sorot_zona == "Semua Zona") or (sorot_zona == zona)
                ax.scatter(
                    xs,
                    ys,
                    label=zona,
                    s=ukuran_pt if is_sorot else max(30, ukuran_pt // 2),
                    color=palet_up[i % len(palet_up)],
                    edgecolors="#120B1E",
                    alpha=0.95 if is_sorot else 0.22,
                )
                if show_labels and is_sorot:
                    for sid, xp, yp in zip(grp["Sample_ID"], xs, ys):
                        ax.annotate(sid, (xp, yp), textcoords="offset points", xytext=(0, 6), ha="center", fontsize=7, fontweight="bold")
            ax.text(0.5, h + 0.035, "Q (Quartz)", ha="center", va="bottom", fontsize=9.5, fontweight="bold")
            ax.text(-0.02, -0.035, "A (Alkali Feldspar)", ha="right", va="top", fontsize=8.5, fontweight="bold")
            ax.text(1.02, -0.035, "P (Plagioclase)", ha="left", va="top", fontsize=8.5, fontweight="bold")
            ax.set_xlim(-0.22, 1.22)
            ax.set_ylim(-0.13, h + 0.13)
            ax.set_aspect("equal")
            ax.axis("off")
            ax.legend(loc="upper right", fontsize=7.5, facecolor="#1D1230", edgecolor="#F472B6")
            plt.tight_layout()
            st.pyplot(fig)

    elif st.session_state.halaman_aktif == "zona":
        st.markdown(
            '<div class="view-banner"><div class="view-title">Perbandingan Zona, Statistik &amp; Analisis Korelasi</div>'
            '<p class="view-desc">Bandingkan rata-rata zona, korelasi antar-variabel modal/mafik, dan interpretasi geosains.</p></div>',
            unsafe_allow_html=True,
        )
        metrik_pilihan = st.selectbox("Pilih Metrik Perbandingan Zona", options=["Q_norm", "A_norm", "P_norm", "Rasio_P_AP", "M_Mafik"])
        fig3, ax3 = plt.subplots(figsize=(7.2, 2.7))
        z_series = df_view.groupby("Zona_Intrusi")[metrik_pilihan].mean()
        ax3.bar(z_series.index, z_series.values, color="#F472B6", width=0.45)
        ax3.set_ylabel(metrik_pilihan, fontsize=8.5)
        ax3.spines["top"].set_visible(False)
        ax3.spines["right"].set_visible(False)
        plt.tight_layout()
        st.pyplot(fig3)
        kol_num = ["Q_norm", "A_norm", "P_norm", "Rasio_P_AP", "M_Mafik"]
        st.dataframe(gaya_matriks_korelasi(df_view[kol_num].corr()), use_container_width=True)
        st.dataframe(df_view[kol_num].describe().round(2), use_container_width=True)
        st.markdown(
            f'<div class="geo-callout"><div class="geo-callout-badge">Analisis Geosains</div>'
            f'<div class="geo-callout-title">Interpretasi Geologi</div><p class="geo-callout-body">{interpretasi_aktif}</p></div>',
            unsafe_allow_html=True,
        )

    elif st.session_state.halaman_aktif == "inspektur":
        st.markdown(
            '<div class="view-banner"><div class="view-title">Simulator Modal &amp; Inspektur Sampel</div>'
            '<p class="view-desc">Uji preset atau slider Q-A-P, lihat blok kristal 3D, dan telusuri sampel.</p></div>',
            unsafe_allow_html=True,
        )
        left_s, right_s = st.columns([1.05, 1.15])
        with left_s:
            p1, p2, p3 = st.columns(3)
            with p1:
                if st.button("Preset Granit", type="secondary", use_container_width=True):
                    st.session_state.sim_q, st.session_state.sim_a, st.session_state.sim_p = 38.0, 28.0, 20.0
            with p2:
                if st.button("Preset Granodiorit", type="secondary", use_container_width=True):
                    st.session_state.sim_q, st.session_state.sim_a, st.session_state.sim_p = 28.0, 12.0, 42.0
            with p3:
                if st.button("Preset Diorit/Gabbro", type="secondary", use_container_width=True):
                    st.session_state.sim_q, st.session_state.sim_a, st.session_state.sim_p = 2.0, 5.0, 58.0
            sim_q = st.slider("Quartz (Q)", 0.0, 100.0, float(st.session_state.sim_q), 0.5)
            sim_a = st.slider("Alkali Feldspar (A)", 0.0, 100.0, float(st.session_state.sim_a), 0.5)
            sim_p = st.slider("Plagioclase (P)", 0.0, 100.0, float(st.session_state.sim_p), 0.5)
            st.session_state.sim_q, st.session_state.sim_a, st.session_state.sim_p = sim_q, sim_a, sim_p
            tot_s = sim_q + sim_a + sim_p
            qn_s, an_s, pn_s = (
                ((sim_q / tot_s) * 100.0, (sim_a / tot_s) * 100.0, (sim_p / tot_s) * 100.0)
                if tot_s > 0
                else (0.0, 0.0, 0.0)
            )
            rap_s = pn_s / (an_s + pn_s) if (an_s + pn_s) > 0 else 0.0
            kelas_sim = klasifikasi_qapf_nilai(qn_s, rap_s) if tot_s > 0 else "Tidak Terdefinisi"
            st.success(f"Kelas Simulasi: {kelas_sim}")
            st.markdown(
                f'<div class="geo-callout"><div class="geo-callout-badge">Analisis Geosains</div>'
                f'<div class="geo-callout-title">Interpretasi Geologi</div><p class="geo-callout-body">{interpretasi_aktif}</p></div>',
                unsafe_allow_html=True,
            )
        with right_s:
            tampilkan_viewer_batuan_3d(kelas_sim, qn_s, an_s, pn_s, rata_mafik if not np.isnan(rata_mafik) else 15.0)
            ids_tersedia = df_view["Sample_ID"].tolist()
            st.session_state.idx_sampel = min(st.session_state.idx_sampel, len(ids_tersedia) - 1)
            nav_p, nav_t, nav_n = st.columns([1.0, 1.2, 1.0])
            with nav_p:
                if st.button("Sebelumnya", type="secondary", use_container_width=True):
                    st.session_state.idx_sampel = (st.session_state.idx_sampel - 1) % len(ids_tersedia)
                    st.rerun()
            with nav_t:
                st.markdown(
                    f'<div style="text-align:center;padding-top:11px;font-weight:700;color:#F9A8D4;">{st.session_state.idx_sampel + 1} / {len(ids_tersedia)}</div>',
                    unsafe_allow_html=True,
                )
            with nav_n:
                if st.button("Berikutnya", type="secondary", use_container_width=True):
                    st.session_state.idx_sampel = (st.session_state.idx_sampel + 1) % len(ids_tersedia)
                    st.rerun()
            baris = df_view[df_view["Sample_ID"] == ids_tersedia[st.session_state.idx_sampel]].iloc[0]
            st.markdown(
                f'<div class="sample-card"><h3 style="margin:0 0 4px 0;">{baris["Sample_ID"]} — {baris["Kelas_QAPF"]}</h3>'
                f'<div>Zona: {baris["Zona_Intrusi"]} • Q_norm={baris["Q_norm"]:.1f}% | A_norm={baris["A_norm"]:.1f}% | P_norm={baris["P_norm"]:.1f}%</div></div>',
                unsafe_allow_html=True,
            )

    elif st.session_state.halaman_aktif == "kelas_mafik":
        st.markdown(
            '<div class="view-banner"><div class="view-title">Distribusi Kelas Batuan QAPF &amp; Indeks Mafik</div>'
            '<p class="view-desc">Sebaran kelas batuan dan indeks mafik per zona intrusi.</p></div>',
            unsafe_allow_html=True,
        )
        vc = df_view["Kelas_QAPF"].value_counts()
        fig_k, ax_k = plt.subplots(figsize=(7.6, 3.0))
        ax_k.barh(vc.index[::-1], vc.values[::-1], color="#F472B6", height=0.55)
        ax_k.spines["top"].set_visible(False)
        ax_k.spines["right"].set_visible(False)
        plt.tight_layout()
        st.pyplot(fig_k)
        st.dataframe(
            df_view.groupby(["Zona_Intrusi", "Kelas_QAPF"], as_index=False)
            .agg(Jumlah=("Sample_ID", "count"), Rata_Q_norm=("Q_norm", "mean"), Rata_Mafik=("M_Mafik", "mean"))
            .round(2),
            use_container_width=True,
        )

    elif st.session_state.halaman_aktif == "outliers":
        st.markdown(
            '<div class="view-banner"><div class="view-title">Sampel Ekstrem &amp; Analisis Outliers</div>'
            '<p class="view-desc">Sampel dengan nilai tertinggi atau terendah pada metrik terpilih.</p></div>',
            unsafe_allow_html=True,
        )
        o1, o2, o3 = st.columns([1.2, 1.0, 1.0])
        with o1:
            metrik_ext = st.selectbox("Metrik Ekstrem", options=["Q_norm", "P_norm", "Rasio_P_AP", "M_Mafik"])
        with o2:
            arah_ext = st.selectbox("Urutan", options=["Tertinggi", "Terendah"])
        with o3:
            top_n = st.slider("Jumlah Sampel", 3, 12, 5, 1)
        df_ext_src = df_view.dropna(subset=[metrik_ext]).sort_values(by=metrik_ext, ascending=(arah_ext == "Terendah")).head(top_n)
        st.dataframe(
            df_ext_src[["Sample_ID", "Zona_Intrusi", "Kelas_QAPF", "Q_norm", "A_norm", "P_norm", "Rasio_P_AP", "M_Mafik"]].round(2),
            use_container_width=True,
        )

    elif st.session_state.halaman_aktif == "tabel":
        st.markdown(
            '<div class="view-banner"><div class="view-title">Tabel Sampel Terklasifikasi &amp; Ekspor CSV</div>'
            '<p class="view-desc">Saring berdasarkan kelas batuan QAPF dan unduh hasil klasifikasi.</p></div>',
            unsafe_allow_html=True,
        )
        kelas_pilih = st.selectbox("Saring Kelas Batuan", options=["Semua Kelas"] + sorted(df_view["Kelas_QAPF"].unique()))
        df_tbl = df_view if kelas_pilih == "Semua Kelas" else df_view[df_view["Kelas_QAPF"] == kelas_pilih]
        kol_tampil = ["Sample_ID", "Zona_Intrusi", "Q", "A", "P", "M_Mafik", "Q_norm", "A_norm", "P_norm", "Rasio_P_AP", "Kelas_QAPF"]
        st.dataframe(df_tbl[kol_tampil].round(2), use_container_width=True, height=340)
        st.download_button(
            "Unduh Hasil Klasifikasi (CSV)",
            df_tbl[kol_tampil].round(4).to_csv(index=False),
            "mineralytics_klasifikasi.csv",
            "text/csv",
        )

    elif st.session_state.halaman_aktif == "cleaning":
        st.markdown(
            '<div class="view-banner"><div class="view-title">Log Pembersihan &amp; Validasi Data</div>'
            '<p class="view-desc">Daftar baris anomali yang dipisahkan saat pembersihan data.</p></div>',
            unsafe_allow_html=True,
        )
        if df_invalid.empty:
            st.success("Seluruh baris lolos validasi tanpa anomali.")
        else:
            st.dataframe(df_invalid, use_container_width=True)

    else:
        st.markdown(
            '<div class="view-banner"><div class="view-title">Panduan Streckeisen QAPF &amp; Format CSV</div>'
            '<p class="view-desc">Acuan klasifikasi batuan plutonik dan contoh template CSV.</p></div>',
            unsafe_allow_html=True,
        )
        q_uji = st.slider("Uji Q_norm (%)", 0.0, 100.0, 28.0, 1.0)
        rap_uji = st.slider("Uji Rasio P / (A + P)", 0.0, 1.0, 0.45, 0.01)
        st.success(f"Hasil Klasifikasi Acuan: {klasifikasi_qapf_nilai(q_uji, rap_uji)}")

    st.divider()
    _, btm_col, _ = st.columns([1.0, 1.4, 1.0])
    with btm_col:
        if st.button("Kembali ke Home", key="btn_kembali_bawah", type="primary", use_container_width=True):
            st.session_state.halaman_aktif = "home"
            picu_scroll_ke_atas()
            st.rerun()