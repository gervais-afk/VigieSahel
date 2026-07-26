import streamlit as st
import folium
from streamlit_folium import st_folium
import pandas as pd
import sys
import os
from pathlib import Path

# Résolution des imports locaux
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

st.set_page_config(page_title="VigieSahel | Vue Générale", page_icon="🌍", layout="wide")

# Injection du CSS + Helpers
try:
    from utils.style import inject_custom_css, page_header, page_footer, metric_card_html, status_badge
    inject_custom_css()
except ImportError:
    page_header = page_footer = metric_card_html = status_badge = None

ASSETS_DIR = Path(__file__).resolve().parent.parent / "assets"
icon_path = ASSETS_DIR / "icon_map.jpeg"

# --- Header ---
if page_header:
    page_header(icon_path, "🌍 Tableau de Bord & Synthèse Géospatiale",
                "Vue globale des risques sanitaires et des opportunités agricoles à travers la région du Sahel.")
else:
    st.title("🌍 Tableau de Bord VigieSahel")

# --- KPIs ---
try:
    from utils.data_loader import get_cities_list, load_processed_data
    df = load_processed_data()
    villes = len(get_cities_list(df)) if not df.empty else 42
    alertes = 2 if not df.empty else 3
except Exception:
    villes = 42
    alertes = 3

st.markdown("<br>", unsafe_allow_html=True)

if metric_card_html:
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown(metric_card_html("📍", "Villes & Régions", f"{villes}", "#2D6A4F"), unsafe_allow_html=True)
    with col2:
        st.markdown(metric_card_html("🤖", "Modèles IA Actifs", "3 (Agro, PM2.5, J+2)", "#1E40AF", link_target="/Modeles"), unsafe_allow_html=True)
    with col3:
        st.markdown(metric_card_html("🚨", "Alertes Villes", f"{alertes} Zones", "#991B1B", link_target="/Alertes_Sante"), unsafe_allow_html=True)
    with col4:
        st.markdown(metric_card_html("🌱", "Status Semis", "85% Optimal", "#D4A843", link_target="/Agriculture"), unsafe_allow_html=True)
else:
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("📍 Villes surveillées", f"{villes}")
    with col2:
        st.metric("🤖 Modèles IA actifs", "3 (Agro, PM2.5, J+2)")
    with col3:
        st.metric("🚨 Alertes actives", f"{alertes}", delta="2 Nouvelles", delta_color="inverse")

st.markdown("<br>", unsafe_allow_html=True)

# --- Main Content: Summary + Map ---
col_info, col_map = st.columns([1.1, 2.4])

with col_info:
    with st.container(border=True):
        st.markdown("""
            <div style="display: flex; align-items: center; gap: 0.6rem; margin-bottom: 1rem;">
                <div style="
                    background: linear-gradient(135deg, #E8F5E9, #C8E6C9);
                    border-radius: 12px; width: 40px; height: 40px;
                    display: flex; align-items: center; justify-content: center; font-size: 1.3rem;
                ">📊</div>
                <h3 style="margin: 0 !important; font-size: 1.1rem !important;">Synthèse VigieSahel</h3>
            </div>
        """, unsafe_allow_html=True)
        st.markdown("""
        La plateforme **VigieSahel** fusionne l'apprentissage automatique et l'observation satellitaire pour :

        - 🌾 **Optimiser** les calendriers de semis du coton et des cultures vivrières.
        - 🫁 **Prévenir** les flambées d'Infections Respiratoires Aiguës (IRA).
        - 🌡️ **Anticiper** les épidémies de Méningite grâce aux indicateurs bioclimatiques.

        *Surveillance temps réel & prévisions précoce T+48h.*
        """)
        st.markdown("<br>", unsafe_allow_html=True)
        st.button("📄 Exporter le Rapport Régional PDF", use_container_width=True, type="primary")

with col_map:
    with st.container(border=True):
        st.markdown("""
            <div style="display: flex; align-items: center; justify-content: space-between; margin-bottom: 1rem;">
                <div style="display: flex; align-items: center; gap: 0.6rem;">
                    <div style="
                        background: linear-gradient(135deg, #E0F2FE, #BAE6FD);
                        border-radius: 12px; width: 40px; height: 40px;
                        display: flex; align-items: center; justify-content: center; font-size: 1.3rem;
                    ">🗺️</div>
                    <h3 style="margin: 0 !important; font-size: 1.1rem !important;">Cartographie Interactive des Zones Sensibles</h3>
                </div>
            </div>
        """, unsafe_allow_html=True)

        m = folium.Map(location=[9.3014, 13.3986], zoom_start=6, tiles="CartoDB positron")

        agri_zones = [
            {"ville": "Garoua", "lat": 9.3014, "lon": 13.3986, "risk": "Semis Favorable", "icon": "leaf", "color": "green"},
            {"ville": "Guider", "lat": 9.9333, "lon": 13.9500, "risk": "Vigilance Modérée", "icon": "leaf", "color": "orange"},
            {"ville": "Poli", "lat": 8.4833, "lon": 13.2333, "risk": "Semis Favorable", "icon": "leaf", "color": "green"},
        ]
        sante_zones = [
            {"ville": "Maroua", "lat": 10.5953, "lon": 14.3157, "risk": "Alerte PM2.5 Critique", "icon": "medkit", "color": "red"},
            {"ville": "Ngaoundéré", "lat": 7.3167, "lon": 13.5833, "risk": "Vigilance Sanitaire", "icon": "medkit", "color": "blue"},
            {"ville": "Mokolo", "lat": 10.7400, "lon": 13.8022, "risk": "Risque Méningite", "icon": "medkit", "color": "orange"},
        ]

        for zone in agri_zones:
            folium.Marker(
                [zone["lat"], zone["lon"]],
                popup=f"🌾 {zone['ville']} : {zone['risk']}",
                tooltip=f"{zone['ville']} (Agro)",
                icon=folium.Icon(color=zone["color"], icon=zone["icon"], prefix="fa")
            ).add_to(m)

        for zone in sante_zones:
            folium.Marker(
                [zone["lat"], zone["lon"]],
                popup=f"🫁 {zone['ville']} : {zone['risk']}",
                tooltip=f"{zone['ville']} (Santé)",
                icon=folium.Icon(color=zone["color"], icon=zone["icon"], prefix="fa")
            ).add_to(m)

        st_folium(m, width="100%", height=440, returned_objects=[])

# --- Footer ---
if page_footer:
    page_footer()
