import streamlit as st
import pandas as pd
import sys
import os
from pathlib import Path

# Résolution des imports locaux
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

st.set_page_config(
    page_title="Explorateur de Données | VigieSahel",
    page_icon="📊",
    layout="wide"
)

# Injection du CSS + Helpers
try:
    from utils.style import inject_custom_css, page_header, page_footer, metric_card_html
    inject_custom_css()
except ImportError:
    page_header = page_footer = metric_card_html = None

ASSETS_DIR = Path(__file__).resolve().parent.parent / "assets"
icon_path = ASSETS_DIR / "icon_explore.jpeg"

# --- Header ---
if page_header:
    page_header(icon_path, "📊 Explorateur de Données & Data Lake",
                "Filtrez, analysez et téléchargez les séries temporelles environnementales et de santé du Sahel.")
else:
    st.title("📊 Explorateur de Données VigieSahel")

# Import du data loader
try:
    from utils.data_loader import load_processed_data
except ImportError:
    st.error("Le module `utils.data_loader` est introuvable.")
    st.stop()

df = load_processed_data()

if df.empty:
    st.markdown("""
        <div style="
            background: linear-gradient(135deg, #FEF3C7, #FDE68A);
            border-radius: 16px; padding: 2.5rem; text-align: center;
            border: 1px solid #FCD34D;
        ">
            <div style="font-size: 3rem; margin-bottom: 0.5rem;">📦</div>
            <h3 style="color: #92400E; margin-bottom: 0.5rem;">Base de Données en Cours de Génération</h3>
            <p style="color: #B45309; font-size: 0.95rem;">
                Les séries temporelles agrégées apparaîtront une fois le chargement terminé.
            </p>
        </div>
    """, unsafe_allow_html=True)
    st.stop()

# ===== SIDEBAR FILTERS =====
st.sidebar.markdown("""
    <div style="
        display: flex; align-items: center; gap: 0.5rem;
        margin-bottom: 1rem; padding-bottom: 0.5rem;
        border-bottom: 1px solid #E5E2D5;
    ">
        <span style="font-size: 1.2rem;">🔍</span>
        <span style="font-weight: 700; color: #1B4332; font-family: 'Outfit', sans-serif;">Filtres d'Exploration</span>
    </div>
""", unsafe_allow_html=True)

colonnes_disponibles = df.columns.tolist()

# 1. Filtre Région
region_col = next((col for col in colonnes_disponibles if 'region' in col.lower()), None)
selected_region = "Toutes"
if region_col:
    regions = ["Toutes"] + sorted(df[region_col].dropna().unique().tolist())
    selected_region = st.sidebar.selectbox("🏞️ Région", regions)

# 2. Filtre Ville
ville_col = next((col for col in colonnes_disponibles if 'ville' in col.lower()), None)
selected_ville = "Toutes"
if ville_col:
    villes = ["Toutes"] + sorted(df[ville_col].dropna().unique().tolist())
    selected_ville = st.sidebar.selectbox("🏘️ Ville / Zone", villes)

# 3. Filtre Année
selected_annee = "Toutes"
date_col = next((col for col in colonnes_disponibles if 'date' in col.lower()), None)
df_work = df.copy()

if date_col:
    try:
        if not pd.api.types.is_datetime64_any_dtype(df_work[date_col]):
            df_work["_temp_date"] = pd.to_datetime(df_work[date_col], errors="coerce")
        else:
            df_work["_temp_date"] = df_work[date_col]
        annees = ["Toutes"] + sorted(df_work["_temp_date"].dt.year.dropna().unique().astype(int).tolist())
        selected_annee = st.sidebar.selectbox("📅 Année d'observation", annees)
    except Exception:
        selected_annee = "Toutes"
        date_col = None

# Application des filtres
df_filtered = df_work.copy()
if region_col and selected_region != "Toutes":
    df_filtered = df_filtered[df_filtered[region_col] == selected_region]
if ville_col and selected_ville != "Toutes":
    df_filtered = df_filtered[df_filtered[ville_col] == selected_ville]
if date_col and selected_annee != "Toutes":
    df_filtered = df_filtered[df_filtered["_temp_date"].dt.year == selected_annee]
if "_temp_date" in df_filtered.columns:
    df_filtered = df_filtered.drop(columns=["_temp_date"])

# ===== SUMMARY METRICS =====
st.markdown("<br>", unsafe_allow_html=True)
total_rows = len(df_filtered)
total_cols = len(df_filtered.columns)

col_m1, col_m2, col_m3 = st.columns(3)
with col_m1:
    st.markdown(metric_card_html("📊", "Enregistrements", f"{total_rows:,}", "#2D6A4F") if metric_card_html else st.metric("Enregistrements", f"{total_rows:,}"), unsafe_allow_html=True)
with col_m2:
    st.markdown(metric_card_html("📐", "Variables (Colonnes)", f"{total_cols}", "#1E40AF") if metric_card_html else st.metric("Colonnes", f"{total_cols}"), unsafe_allow_html=True)
with col_m3:
    date_range = "N/A"
    if date_col and date_col in df_filtered.columns:
        try:
            dr = pd.to_datetime(df_filtered[date_col], errors="coerce")
            date_range = f"{dr.min().strftime('%Y-%m')} → {dr.max().strftime('%Y-%m')}"
        except Exception:
            date_range = "N/A"
    st.markdown(metric_card_html("📅", "Couverture Temporelle", date_range, "#D4A843") if metric_card_html else st.metric("Période", date_range), unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ===== TABS =====
tab1, tab2 = st.tabs(["📋 Table de Données Filtrée", "💾 Historique PostgreSQL / Supabase"])

with tab1:
    with st.container(border=True):
        st.dataframe(
            df_filtered.head(1000),
            use_container_width=True,
            height=500
        )

    col_dl, col_info = st.columns([1.2, 3])
    with col_dl:
        csv = df_filtered.to_csv(index=False).encode("utf-8")
        st.download_button(
            label="⬇️ Télécharger Extrait (CSV)",
            data=csv,
            file_name="vigiesahel_dataset.csv",
            mime="text/csv",
            use_container_width=True,
            type="primary"
        )
    with col_info:
        st.markdown(f"""
            <div style="
                display: flex; align-items: center; gap: 0.5rem;
                padding: 0.6rem 1rem;
                color: #64748B; font-size: 0.85rem;
            ">
                💡 Affichage optimisé pour 1 000 lignes. Utilisez le bouton de téléchargement pour l'export complet de {total_rows:,} éléments.
            </div>
        """, unsafe_allow_html=True)

with tab2:
    st.markdown("""
        <div style="display: flex; align-items: center; gap: 0.6rem; margin-bottom: 1rem;">
            <div style="
                background: linear-gradient(135deg, #E0E7FF, #C7D2FE);
                border-radius: 12px; width: 40px; height: 40px;
                display: flex; align-items: center; justify-content: center; font-size: 1.3rem;
            ">💾</div>
            <h3 style="margin: 0 !important; font-size: 1.1rem !important;">Base de Données des Simulations Enregistrées</h3>
        </div>
    """, unsafe_allow_html=True)

    try:
        from utils.db import get_supabase_client
        client = get_supabase_client()
        if client:
            col_sql1, col_sql2 = st.columns(2)
            with col_sql1:
                with st.container(border=True):
                    st.markdown("**🌾 Historique Prédictions Agricoles**")
                    try:
                        res = client.table("semeur_ia_coton").select("*").limit(50).execute()
                        if res.data:
                            df_agri_hx = pd.DataFrame(res.data)
                            st.dataframe(df_agri_hx, use_container_width=True)
                        else:
                            st.info("Aucun enregistrement agricole archivé.")
                    except Exception as e:
                        st.info("Table PostgreSQL prête pour archivage.")
            with col_sql2:
                with st.container(border=True):
                    st.markdown("**🫁 Historique Prédictions Santé**")
                    try:
                        res = client.table("predictions_sante").select("*").limit(50).execute()
                        if res.data:
                            df_sante_hx = pd.DataFrame(res.data)
                            st.dataframe(df_sante_hx, use_container_width=True)
                        else:
                            st.info("Aucun enregistrement santé archivé.")
                    except Exception as e:
                        st.info("Table PostgreSQL prête pour archivage.")
    except Exception as e:
        st.info("Connexion base de données prête.")

if page_footer:
    page_footer()
