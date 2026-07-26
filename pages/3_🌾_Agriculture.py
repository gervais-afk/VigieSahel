import streamlit as st
import pandas as pd
import numpy as np
import sys
import os
from pathlib import Path
import plotly.express as px

# Résolution des imports locaux
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

st.set_page_config(page_title="Agriculture | VigieSahel", page_icon="🌾", layout="wide")

# Injection du CSS + Helpers
try:
    from utils.style import inject_custom_css, page_header, page_footer, apply_plotly_theme, render_alert_box
    inject_custom_css()
except ImportError:
    page_header = page_footer = apply_plotly_theme = render_alert_box = None

ASSETS_DIR = Path(__file__).resolve().parent.parent / "assets"
icon_path = ASSETS_DIR / "icon_agri.png"

# --- Header ---
if page_header:
    page_header(icon_path, "🌾 Précision Agricole & Fenêtre de Semis",
                "Recommandations prédictives pour la culture du coton et la prévention du stress hydrique.")
else:
    st.title("🌾 Tableau de Bord Agriculture")

try:
    from utils.data_loader import load_processed_data, get_cities_list
    from utils.predictor import load_models, predict_cotton_season
    from utils.db import save_agri_prediction

    df = load_processed_data()
    models = load_models()
    model_agri = models.get("agri")

    if df.empty:
        st.markdown("""
            <div style="
                background: linear-gradient(135deg, #DCFCE7, #BBF7D0);
                border-radius: 16px; padding: 2.5rem; text-align: center;
                border: 1px solid #86EFAC;
            ">
                <div style="font-size: 3rem; margin-bottom: 0.5rem;">🌱</div>
                <h3 style="color: #166534; margin-bottom: 0.5rem;">Modules Agricoles en Préparation</h3>
                <p style="color: #15803D; font-size: 0.95rem;">
                    Chargement du modèle de prédiction du coton...
                </p>
            </div>
        """, unsafe_allow_html=True)
    else:
        cities = get_cities_list(df)
        selected_city = st.selectbox("📍 Sélectionner le bassin agricole :", cities)

        if selected_city:
            city_data = df[df["ville"] == selected_city].copy()
            recent_data = city_data.sort_values(by="date", ascending=False).head(1)

            if not recent_data.empty:
                st.markdown("<br>", unsafe_allow_html=True)
                
                # --- Interactive Simulator Control ---
                with st.expander("🎛️ Simulateur Interactif de Conditions Climatiques (Hackathon Demo)", expanded=True):
                    st.markdown("Ajustez les paramètres ci-dessous pour tester l'impact d'une variation météo sur l'indice de risque agricole :")
                    
                    base_temp = float(recent_data["temp_max"].values[0]) if "temp_max" in recent_data.columns else 32.0
                    base_pluie = float(recent_data["precipitation"].values[0]) if "precipitation" in recent_data.columns else 15.0

                    sim_col1, sim_col2 = st.columns(2)
                    with sim_col1:
                        sim_temp = st.slider("🌡️ Température Max. (°C)", min_value=20.0, max_value=48.0, value=base_temp, step=0.5)
                    with sim_col2:
                        sim_pluie = st.slider("🌧️ Précipitations (mm)", min_value=0.0, max_value=150.0, value=base_pluie, step=1.0)

                    # Update recent data copy with simulated inputs
                    sim_data = recent_data.copy()
                    if "temp_max" in sim_data.columns:
                        sim_data["temp_max"] = sim_temp
                    if "precipitation" in sim_data.columns:
                        sim_data["precipitation"] = sim_pluie

                preds = predict_cotton_season(sim_data, model_agri)

                st.markdown("<br>", unsafe_allow_html=True)

                col1, col2, col3 = st.columns(3)

                with col1:
                    with st.container(border=True):
                        st.markdown("""
                            <div style="text-align: center; margin-bottom: 0.3rem;">
                                <span style="font-size: 1.8rem;">🌡️</span>
                            </div>
                        """, unsafe_allow_html=True)
                        st.metric("Température Simulée", f"{sim_temp:.1f} °C", delta=f"{sim_temp - base_temp:+.1f} °C" if sim_temp != base_temp else None)

                with col2:
                    with st.container(border=True):
                        st.markdown("""
                            <div style="text-align: center; margin-bottom: 0.3rem;">
                                <span style="font-size: 1.8rem;">🌧️</span>
                            </div>
                        """, unsafe_allow_html=True)
                        st.metric("Précipitations Simulées", f"{sim_pluie:.1f} mm", delta=f"{sim_pluie - base_pluie:+.1f} mm" if sim_pluie != base_pluie else None)

                with col3:
                    with st.container(border=True):
                        st.markdown("""
                            <div style="text-align: center; margin-bottom: 0.3rem;">
                                <span style="font-size: 1.8rem;">📊</span>
                            </div>
                        """, unsafe_allow_html=True)
                        if "agri_risk" in preds:
                            agri_risk = float(preds["agri_risk"][0])
                            st.metric("Indice Risque Agricole", f"{agri_risk:.2f} / 1.00")
                        else:
                            agri_risk = 0.5
                            st.metric("Indice Risque Agricole", "N/A")

                # Recommendation box
                if "agri_risk" in preds:
                    if agri_risk < 0.3:
                        render_alert_box("Fenêtre de Semis Opérationnelle (Favorable)", "Les conditions hydriques et thermiques favorisent une germination rapide du coton.", "#DCFCE7", "#166534", "✅")
                    elif agri_risk < 0.6:
                        render_alert_box("Vigilance Modérée", "Risque de dessèchement précoce des jeunes pousses. Irrégularité des pluies.", "#FEF3C7", "#854D0E", "⚠️")
                    else:
                        render_alert_box("Semis Déconseillé (Risque Élevé)", "Stress thermique critique ou déficit d'eau sévère compromettant la levée.", "#FEE2E2", "#991B1B", "❌")

                st.markdown("<br>", unsafe_allow_html=True)

                col_btn, col_space = st.columns([1.5, 3])
                with col_btn:
                    if st.button("💾 Archiver cette simulation agricole", key="save_agri", use_container_width=True, type="primary"):
                        data_to_save = {
                            "ville": selected_city,
                            "date_prediction": pd.Timestamp.now().strftime("%Y-%m-%d %H:%M:%S"),
                            "temp_max": sim_temp,
                            "precipitation": sim_pluie,
                            "agri_risk": float(preds.get("agri_risk", [np.nan])[0]) if "agri_risk" in preds else np.nan,
                        }
                        if save_agri_prediction(data_to_save):
                            st.success("✅ Simulation enregistrée avec succès dans PostgreSQL !")

                # --- Historical Chart ---
                st.markdown("<br>", unsafe_allow_html=True)
                with st.container(border=True):
                    st.markdown("### 📈 Chronologie Agro-Climatique (30 derniers jours)")
                    chart_data = city_data.set_index("date").sort_index().tail(30)
                    if "temp_max" in chart_data.columns and "precipitation" in chart_data.columns:
                        fig_line = px.line(chart_data.reset_index(), x="date", y=["temp_max", "precipitation"],
                                           labels={"value": "Valeur", "variable": "Métrique", "date": "Date"},
                                           color_discrete_map={"temp_max": "#D4A843", "precipitation": "#2D6A4F"})
                        if apply_plotly_theme:
                            fig_line = apply_plotly_theme(fig_line)
                        st.plotly_chart(fig_line, use_container_width=True)

except Exception as e:
    st.error(f"Erreur d'analyse agricole : {e}")

if page_footer:
    page_footer()
