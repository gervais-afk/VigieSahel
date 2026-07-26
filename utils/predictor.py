import joblib
import pandas as pd
import numpy as np
import streamlit as st
from pathlib import Path

# Répertoire racine du projet, calculé de manière absolue quel que soit
# le répertoire depuis lequel Streamlit est lancé.
_BASE_DIR = Path(__file__).resolve().parent.parent
_PROCESSED_DIR = _BASE_DIR / "data" / "processed"


@st.cache_resource
def load_models():
    """Charge tous les modèles ML entraînés avec joblib."""
    models = {
        "pm25": None,
        "alerte48h": None,
        "agri": None
    }

    model_paths = {
        "pm25":      _PROCESSED_DIR / "model_pm25.pkl",
        "alerte48h": _PROCESSED_DIR / "model_alerte48h.pkl",
        "agri":      _PROCESSED_DIR / "model_agri.pkl",
    }

    for name, path in model_paths.items():
        if path.exists():
            try:
                models[name] = joblib.load(path)
            except Exception as e:
                st.warning(f"Impossible de charger le modèle '{name}' : {e}")

    return models


def _prepare_features(df, model, model_name: str):
    """
    Nettoie et aligne les colonnes du DataFrame pour correspondre exactement
    aux features attendues par le modèle.
    """
    df_clean = df.copy()

    # 1. Obtenir la liste exacte des features attendues
    expected_features = None
    if hasattr(model, "feature_names_in_"):
        expected_features = list(model.feature_names_in_)
    else:
        # Fallback : lire le fichier features_XXX.csv (chemin absolu)
        feat_file = _PROCESSED_DIR / f"features_{model_name}.csv"
        if feat_file.exists():
            try:
                expected_features = pd.read_csv(feat_file)["feature"].tolist()
            except Exception:
                pass

    if expected_features:
        # 2. Ajouter les colonnes manquantes avec des NaN
        for col in expected_features:
            if col not in df_clean.columns:
                df_clean[col] = np.nan
        # 3. Conserver uniquement les colonnes attendues dans le bon ordre
        df_clean = df_clean[expected_features]
    else:
        # Option de repli : suppression basique des metadata et colonnes datetime
        cols_to_drop = [c for c in df_clean.columns if c.lower() in ["date", "time", "ville", "region"]]
        df_clean = df_clean.drop(columns=cols_to_drop, errors="ignore")
        df_clean = df_clean.select_dtypes(exclude=["datetime", "datetime64[ns]"])

    # 4. Gérer les types pour XGBoost / LightGBM
    for col in df_clean.columns:
        if df_clean[col].dtype == "object" or pd.api.types.is_string_dtype(df_clean[col]):
            df_clean[col] = df_clean[col].astype("category")

    # 5. Supprimer toute colonne datetime résiduelle
    dt_cols = df_clean.select_dtypes(include=["datetime", "datetime64[ns]", "timedelta"]).columns
    df_clean = df_clean.drop(columns=dt_cols)

    return df_clean


def predict_health_risk(features_df, model_pm25, model_alerte48h):
    """Effectue des prédictions sur les risques de santé (PM2.5, alerte 48h)."""
    predictions = {}
    if model_pm25 is not None and not features_df.empty:
        try:
            X_clean = _prepare_features(features_df, model_pm25, "pm25")
            predictions["pm25"] = model_pm25.predict(X_clean)
        except Exception as e:
            predictions["pm25_error"] = str(e)

    if model_alerte48h is not None and not features_df.empty:
        try:
            X_clean = _prepare_features(features_df, model_alerte48h, "alerte48h")
            predictions["alerte48h"] = model_alerte48h.predict(X_clean)
        except Exception as e:
            predictions["alerte48h_error"] = str(e)

    return predictions


def predict_cotton_season(features_df, model_agri):
    """Prédit le risque agricole ou le rendement pour le coton."""
    predictions = {}
    if model_agri is not None and not features_df.empty:
        try:
            X_clean = _prepare_features(features_df, model_agri, "agri")
            predictions["agri_risk"] = model_agri.predict(X_clean)
        except Exception as e:
            predictions["agri_error"] = str(e)

    return predictions
