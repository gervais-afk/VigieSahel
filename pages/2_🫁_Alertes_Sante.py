import streamlit as st
import pandas as pd
import numpy as np
import sys
import os
from pathlib import Path
import plotly.express as px
import plotly.graph_objects as go

# Résolution des imports locaux
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

st.set_page_config(page_title="Alertes Santé | VigieSahel", page_icon="🫁", layout="wide")

# Injection du CSS + Helpers
try:
    from utils.style import inject_custom_css, page_header, page_footer, status_badge, render_alert_box, apply_plotly_theme
    inject_custom_css()
except ImportError:
    page_header = page_footer = status_badge = render_alert_box = apply_plotly_theme = None

ASSETS_DIR = Path(__file__).resolve().parent.parent / "assets"
icon_path = ASSETS_DIR / "icon_health.jpeg"

# --- Header ---
if page_header:
    page_header(icon_path, "🫁 Veille & Alertes Sanitaires",
                "Surveillance continue de la qualité de l'air (PM2.5) et prévision des épidémies d'IRA et Méningite.")
else:
    st.title("🫁 Alertes Santé")

try:
    from utils.data_loader import load_processed_data, get_cities_list
    from utils.predictor import load_models, predict_health_risk
    from utils.db import save_health_prediction, subscribe_user

    df = load_processed_data()
    models = load_models()
    model_pm25 = models.get("pm25")
    model_alerte48h = models.get("alerte48h")

    if df.empty:
        st.markdown("""
            <div style="
                background: linear-gradient(135deg, #EBF5FF, #E0F2FE);
                border-radius: 16px; padding: 2.5rem; text-align: center;
                border: 1px solid #BAE6FD;
            ">
                <div style="font-size: 3rem; margin-bottom: 0.5rem;">🩺</div>
                <h3 style="color: #0369A1; margin-bottom: 0.5rem;">Initialisation des Modèles et Données Santé</h3>
                <p style="color: #0284C7; font-size: 0.95rem;">
                    Chargement du flux d'observation sanitaire en cours...
                </p>
            </div>
        """, unsafe_allow_html=True)
    else:
        cities = get_cities_list(df)
        col_sel1, col_sel2 = st.columns([2, 1])
        with col_sel1:
            selected_city = st.selectbox("📍 Sélectionner la zone / ville sous surveillance :", cities)
        with col_sel2:
            st.markdown("<br>", unsafe_allow_html=True)
            st.markdown(status_badge("Capteurs En Ligne", "success") if status_badge else "", unsafe_allow_html=True)

        if selected_city:
            city_data = df[df["ville"] == selected_city].copy()
            recent_data = city_data.sort_values(by="date", ascending=False).head(1)

            if not recent_data.empty:
                st.markdown("<br>", unsafe_allow_html=True)

                # --- Inscription aux Alertes ---
                with st.expander("🔔 S'abonner aux notifications d'alerte urgente par Email"):
                    with st.form("form_abonnement"):
                        st.markdown(f"Recevez des alertes automatiques dès que l'indice de l'air dépasse le seuil de tolérance à **{selected_city}**.")
                        col_form1, col_form2 = st.columns(2)
                        with col_form1:
                            sub_nom = st.text_input("Nom complet")
                        with col_form2:
                            sub_email = st.text_input("Adresse Email")
                        submit_sub = st.form_submit_button("Valider l'abonnement ✅", type="primary")
                        if submit_sub:
                            if sub_nom and sub_email:
                                if subscribe_user(sub_nom, sub_email, selected_city):
                                    st.success(f"🎉 Abonnement activé avec succès pour {selected_city} !")
                            else:
                                st.warning("Veuillez renseigner un nom et un email valides.")

                preds = predict_health_risk(recent_data, model_pm25, model_alerte48h)

                col1, col2 = st.columns(2)

                with col1:
                    with st.container(border=True):
                        st.markdown("""
                            <div style="display: flex; align-items: center; gap: 0.6rem; margin-bottom: 0.75rem;">
                                <div style="
                                    background: linear-gradient(135deg, #FEF3C7, #FDE68A);
                                    border-radius: 12px; width: 40px; height: 40px;
                                    display: flex; align-items: center; justify-content: center; font-size: 1.3rem;
                                ">💨</div>
                                <h3 style="margin: 0 !important; font-size: 1.1rem !important;">Qualité de l'Air (PM2.5 Actuel)</h3>
                            </div>
                        """, unsafe_allow_html=True)

                        if "pm25" in preds:
                            pm25_val = float(preds["pm25"][0])
                            
                            # Modern Gauge Chart using Plotly
                            fig_gauge = go.Figure(go.Indicator(
                                mode="gauge+number",
                                value=pm25_val,
                                domain={'x': [0, 1], 'y': [0, 1]},
                                number={'suffix': " µg/m³", 'font': {'size': 24, 'color': '#1B4332', 'family': 'Outfit'}},
                                gauge={
                                    'axis': {'range': [None, 120], 'tickwidth': 1, 'tickcolor': "#64748B"},
                                    'bar': {'color': "#2D6A4F"},
                                    'bgcolor': "white",
                                    'borderwidth': 2,
                                    'bordercolor': "#E5E2D5",
                                    'steps': [
                                        {'range': [0, 35], 'color': '#E8F5E9'},
                                        {'range': [35, 55], 'color': '#FEF3C7'},
                                        {'range': [55, 120], 'color': '#FEE2E2'}
                                    ],
                                }
                            ))
                            fig_gauge.update_layout(height=200, margin=dict(l=20, r=20, t=10, b=10), paper_bgcolor="rgba(0,0,0,0)")
                            st.plotly_chart(fig_gauge, use_container_width=True)

                            if pm25_val > 55:
                                render_alert_box("Niveau Critique (Rouge)", "Risque très élevé d'Infections Respiratoires Aiguës. Masque préconisé.", "#FEE2E2", "#991B1B", "🔴")
                            elif pm25_val > 35:
                                render_alert_box("Qualité Dégradée (Orange)", "Vigilance renforcée pour enfants et personnes vulnérables.", "#FEF3C7", "#854D0E", "🟠")
                            else:
                                render_alert_box("Qualité Satisfaisante (Vert)", "L'air ambiant respecte les seuils de tolérance habituels.", "#E8F5E9", "#1B4332", "🟢")

                            if st.button("🚀 Déclencher alerte test (Email / SMS)", use_container_width=True):
                                try:
                                    from scripts.notification_job import trigger_alerts_for_city
                                    from utils.db import get_supabase_client
                                    with st.spinner("Diffusion de l'alerte en cours..."):
                                        cli = get_supabase_client()
                                        n_sent = trigger_alerts_for_city(cli, selected_city, pm25_val)
                                        if n_sent > 0:
                                            st.success(f"✅ {n_sent} alerte(s) transmise(s) avec succès !")
                                        else:
                                            st.info("Aucun abonné enregistré sur cette zone.")
                                except Exception as e:
                                    st.error(f"Erreur : {e}")

                with col2:
                    with st.container(border=True):
                        st.markdown("""
                            <div style="display: flex; align-items: center; gap: 0.6rem; margin-bottom: 0.75rem;">
                                <div style="
                                    background: linear-gradient(135deg, #E0E7FF, #C7D2FE);
                                    border-radius: 12px; width: 40px; height: 40px;
                                    display: flex; align-items: center; justify-content: center; font-size: 1.3rem;
                                ">⏱️</div>
                                <h3 style="margin: 0 !important; font-size: 1.1rem !important;">Prévision Tendance J+2 (Horizon 48h)</h3>
                            </div>
                        """, unsafe_allow_html=True)
                        if "alerte48h" in preds:
                            alerte_val = float(preds["alerte48h"][0])
                            st.metric("Concentration PM2.5 Prévue à 48h", f"{alerte_val:.1f} µg/m³")
                            
                            # Dynamic Trend indicator
                            delta_val = alerte_val - (pm25_val if 'pm25_val' in locals() else alerte_val)
                            if delta_val > 5:
                                st.warning(f"⚠️ Augmentation prévue de +{delta_val:.1f} µg/m³ d'ici 48 heures.")
                            elif delta_val < -5:
                                st.success(f"📉 Amélioration prévue de {delta_val:.1f} µg/m³ d'ici 48 heures.")
                            else:
                                st.info("➡️ Tendance stable sur les prochaines 48 heures.")

                            if alerte_val > 55:
                                render_alert_box("Alerte Anticipée", "Déploiement recommandé des mesures de protection sanitaires.", "#FEE2E2", "#991B1B", "🚨")
                            else:
                                render_alert_box("Tendance sous contrôle", "Niveau prévisionnel conforme aux objectifs.", "#E8F5E9", "#1B4332", "✅")

                st.markdown("<br>", unsafe_allow_html=True)

                # --- Méningite ---
                with st.container(border=True):
                    st.markdown("""
                        <div style="display: flex; align-items: center; gap: 0.6rem; margin-bottom: 0.75rem;">
                            <div style="
                                background: linear-gradient(135deg, #FCE7F3, #FBCFE8);
                                border-radius: 12px; width: 40px; height: 40px;
                                display: flex; align-items: center; justify-content: center; font-size: 1.3rem;
                            ">🌡️</div>
                            <h3 style="margin: 0 !important; font-size: 1.1rem !important;">Indice Bioclimatique Méningite</h3>
                        </div>
                    """, unsafe_allow_html=True)

                    score_col = "meningite_risk_score"
                    if score_col in recent_data.columns:
                        mening_score = float(recent_data[score_col].values[0])
                        st.progress(min(max(mening_score, 0.0), 1.0), text=f"Indice de Risque Bioclimatique : {mening_score:.2f} / 1.00")
                        
                        if mening_score > 0.6:
                            render_alert_box("Risque Épidémique Élevé", "Vents secs et forte chaleur favorisant la transmission.", "#FEE2E2", "#991B1B", "🌡️")
                        elif mening_score > 0.3:
                            render_alert_box("Risque Modéré", "Surveillance recommandée des centres de santé locaux.", "#FEF3C7", "#854D0E", "⚠️")
                        else:
                            render_alert_box("Risque Faible", "Climat non propice à la prolifération épidémique.", "#E8F5E9", "#1B4332", "✅")

                # --- Visualisations Graphiques ---
                if "pm25_cams" in city_data.columns and "date" in city_data.columns:
                    st.markdown("<br>", unsafe_allow_html=True)
                    st.markdown("### 📊 Évolution & Corrélations Multi-Variables")
                    
                    df_viz = city_data.copy()
                    df_viz["date"] = pd.to_datetime(df_viz["date"])
                    
                    col_v1, col_v2 = st.columns(2)
                    
                    with col_v1:
                        with st.container(border=True):
                            st.markdown("#### 🔥 Densité de la Pollution PM2.5")
                            fig_hm = px.density_heatmap(
                                df_viz, x="date", y="pm25_cams",
                                color_continuous_scale="Viridis",
                                labels={"date": "Date", "pm25_cams": "PM2.5 (µg/m³)"}
                            )
                            if apply_plotly_theme:
                                fig_hm = apply_plotly_theme(fig_hm)
                            st.plotly_chart(fig_hm, use_container_width=True)
                            
                    with col_v2:
                        with st.container(border=True):
                            st.markdown("#### 🌤️ Relation Température vs PM2.5")
                            if "temp_mean" in df_viz.columns:
                                fig_scatter = px.scatter(
                                    df_viz, x="temp_mean", y="pm25_cams", 
                                    color="pm25_cams", color_continuous_scale="Reds",
                                    size="pm25_cams",
                                    labels={"temp_mean": "Température (°C)", "pm25_cams": "PM2.5 (µg/m³)"}
                                )
                                if apply_plotly_theme:
                                    fig_scatter = apply_plotly_theme(fig_scatter)
                                st.plotly_chart(fig_scatter, use_container_width=True)

except Exception as e:
    st.error(f"Erreur lors du traitement des données sanitaires : {e}")

if page_footer:
    page_footer()
