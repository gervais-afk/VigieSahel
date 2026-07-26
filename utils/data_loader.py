import pandas as pd
import json
import streamlit as st
from pathlib import Path

# Répertoire racine calculé de manière absolue, indépendant du répertoire de lancement.
_BASE_DIR = Path(__file__).resolve().parent.parent
_PROCESSED_DIR = _BASE_DIR / "data" / "processed"


@st.cache_data
def load_processed_data() -> pd.DataFrame:
    """Charge les données traitées depuis le fichier Parquet."""
    path = _PROCESSED_DIR / "dataset_final_cameroon.parquet"
    if path.exists():
        return pd.read_parquet(path)
    # Retourne un DataFrame vide si le fichier n'existe pas encore
    return pd.DataFrame()


@st.cache_data
def get_cities_list(df: pd.DataFrame = None) -> list:
    """Retourne la liste triée des villes uniques."""
    if df is not None and not df.empty and "ville" in df.columns:
        return sorted(df["ville"].dropna().unique().tolist())
    return []


@st.cache_data
def load_dashboard_config() -> dict:
    """Charge la configuration du dashboard générée par le notebook."""
    path = _PROCESSED_DIR / "dashboard_config.json"
    if path.exists():
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}
