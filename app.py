import streamlit as st
import sys
import os
from pathlib import Path

# Résolution des imports locaux
sys.path.append(os.path.abspath(os.path.dirname(__file__)))

ASSETS_DIR = Path(__file__).resolve().parent / "assets"
logo_path = ASSETS_DIR / "logo.png"

# Configuration initiale Streamlit
st.set_page_config(
    page_title="VigieSahel | Plateforme d'Intelligence Artificielle",
    page_icon=str(logo_path) if logo_path.exists() else "🌍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Injection du CSS & fonctions d'affichage
try:
    from utils.style import (
        inject_custom_css,
        render_hero_section,
        render_quick_nav,
        page_footer,
        metric_card_html,
        status_badge
    )
except ImportError:
    st.error("Module utils/style.py introuvable.")
    st.stop()

# Application des styles globaux
inject_custom_css()

# --- Sidebar Branding ---
if logo_path.exists():
    st.sidebar.image(str(logo_path), use_container_width=True)

st.sidebar.markdown("""
    <div style="
        text-align: center;
        padding: 0.75rem 0 1rem 0;
        border-bottom: 1px solid #E5E2D5;
        margin-bottom: 1.25rem;
    ">
        <span style="
            font-family: 'Outfit', sans-serif;
            font-weight: 800;
            font-size: 1.25rem;
            color: #1B4332;
            letter-spacing: -0.02em;
        ">VigieSahel</span>
        <br>
        <span style="
            font-size: 0.75rem;
            color: #64748B;
            font-weight: 500;
        ">IA & Résilience Climat-Santé</span>
    </div>
""", unsafe_allow_html=True)

# ===== HERO SECTION =====
render_hero_section()

# ===== METRIQUES EN DIRECT =====
st.markdown("<h3 style='margin-bottom: 1rem;'>📊 Indicateurs d'Activité Globale</h3>", unsafe_allow_html=True)
kpi1, kpi2, kpi3, kpi4 = st.columns(4)

with kpi1:
    st.markdown(metric_card_html("🌾", "Zones Suivies", "12 Régions", "#2D6A4F", "/Vue_Generale"), unsafe_allow_html=True)
with kpi2:
    st.markdown(metric_card_html("🫁", "Qualité Air Moy.", "78 PM2.5", "#D4A843", "/Alertes_Sante"), unsafe_allow_html=True)
with kpi3:
    st.markdown(metric_card_html("🌧️", "Fenêtre Semis", "Optimale", "#1B4332", "/Agriculture"), unsafe_allow_html=True)
with kpi4:
    st.markdown(metric_card_html("🔬", "Précision Modèles", "94.2% R²", "#2563EB", "/Modeles"), unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ===== PILIERS DE LA PLATEFORME =====
st.markdown("<h3>🎯 Piliers d'Intervention</h3>", unsafe_allow_html=True)
col1, col2 = st.columns(2)

with col1:
    st.markdown("""
        <div style="
            background: #FFFFFF;
            border: 1px solid #E5E2D5;
            border-radius: 16px;
            padding: 1.85rem;
            height: 100%;
            box-shadow: 0 4px 12px rgba(27,67,50,0.04);
            transition: all 0.28s cubic-bezier(0.4, 0, 0.2, 1);
        ">
            <div style="display: flex; align-items: center; justify-content: space-between; margin-bottom: 1.2rem;">
                <div style="display: flex; align-items: center; gap: 0.85rem;">
                    <div style="
                        background: linear-gradient(135deg, #E8F5E9, #C8E6C9);
                        border-radius: 12px;
                        width: 52px; height: 52px;
                        display: flex; align-items: center; justify-content: center;
                        font-size: 1.7rem;
                    ">🌾</div>
                    <div>
                        <h3 style="margin: 0 !important; color: #1B4332 !important; font-size: 1.2rem !important;">
                            Prédiction & Rendement Agricole
                        </h3>
                        <span style="font-size: 0.78rem; color: #64748B;">Coton & Cultures vivrières</span>
                    </div>
                </div>
            </div>
            <p style="color: #475569; font-size: 0.95rem; line-height: 1.6; margin-bottom: 1.5rem;">
                Optimisation calendaire des dates de semis du coton et anticipation des anomalies agro-climatiques (sécheresses, stress hydrique) via des algorithmes de Machine Learning guidés par les données satellites.
            </p>
            <a href="/Agriculture" target="_self" style="text-decoration: none;">
                <button style="
                    background: #2D6A4F;
                    color: white;
                    border: none;
                    padding: 0.6rem 1.2rem;
                    border-radius: 8px;
                    font-weight: 600;
                    font-size: 0.85rem;
                    cursor: pointer;
                    width: 100%;
                    transition: all 0.2s;
                ">Explorer le Module Agriculture →</button>
            </a>
        </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
        <div style="
            background: #FFFFFF;
            border: 1px solid #E5E2D5;
            border-radius: 16px;
            padding: 1.85rem;
            height: 100%;
            box-shadow: 0 4px 12px rgba(27,67,50,0.04);
            transition: all 0.28s cubic-bezier(0.4, 0, 0.2, 1);
        ">
            <div style="display: flex; align-items: center; justify-content: space-between; margin-bottom: 1.2rem;">
                <div style="display: flex; align-items: center; gap: 0.85rem;">
                    <div style="
                        background: linear-gradient(135deg, #FEF3C7, #FDE68A);
                        border-radius: 12px;
                        width: 52px; height: 52px;
                        display: flex; align-items: center; justify-content: center;
                        font-size: 1.7rem;
                    ">🫁</div>
                    <div>
                        <h3 style="margin: 0 !important; color: #1B4332 !important; font-size: 1.2rem !important;">
                            Veille & Prévention Sanitaire
                        </h3>
                        <span style="font-size: 0.78rem; color: #64748B;">Qualité de l'air & Épidémies</span>
                    </div>
                </div>
            </div>
            <p style="color: #475569; font-size: 0.95rem; line-height: 1.6; margin-bottom: 1.5rem;">
                Surveillance prédictive de la poussée des particules en suspension (PM2.5, vents de Harmattan) et alerte précoce contre la méningite bactérienne et les crises respiratoires aiguës.
            </p>
            <a href="/Alertes_Sante" target="_self" style="text-decoration: none;">
                <button style="
                    background: #D4A843;
                    color: white;
                    border: none;
                    padding: 0.6rem 1.2rem;
                    border-radius: 8px;
                    font-weight: 600;
                    font-size: 0.85rem;
                    cursor: pointer;
                    width: 100%;
                    transition: all 0.2s;
                ">Accéder aux Alertes Sanitaires →</button>
            </a>
        </div>
    """, unsafe_allow_html=True)

st.markdown("<br><br>", unsafe_allow_html=True)

# ===== NAVIGATION RAPIDE =====
render_quick_nav()

# ===== FOOTER =====
page_footer()
