import os
import streamlit as st
import psycopg2
import pandas as pd
from sqlalchemy import create_engine, text
from sqlalchemy.exc import SQLAlchemyError
from supabase import create_client, Client
from dotenv import load_dotenv

# Charger les variables d'environnement si on est hors Streamlit (ex: Docker)
load_dotenv()


def _get_secret(key: str, env_default: str = "") -> str:
    """
    Lit d'abord depuis st.secrets (secrets.toml), puis les variables d'environnement.
    Ne contient AUCUN identifiant en dur dans le code source.
    """
    try:
        return st.secrets[key]
    except (KeyError, FileNotFoundError):
        return os.environ.get(key, env_default)


# Configuration de la base de données — aucun identifiant hardcodé.
# Les valeurs viennent de .streamlit/secrets.toml (local) ou de variables d'environnement (prod).
DB_HOST = _get_secret("DB_HOST", "localhost")
DB_PORT = _get_secret("DB_PORT", "5432")
DB_NAME = _get_secret("DB_NAME", "sante_db")
DB_USER = _get_secret("DB_USER", "postgres")
DB_PASSWORD = _get_secret("DB_PASSWORD")  # Pas de valeur par défaut — échec explicite si absent

# Configuration Supabase
SUPABASE_URL = _get_secret("SUPABASE_URL")
SUPABASE_KEY = _get_secret("SUPABASE_KEY")


@st.cache_resource
def get_supabase_client() -> Client:
    """Initialise et retourne le client Supabase."""
    if not SUPABASE_URL or not SUPABASE_KEY:
        st.error(
            "⚠️ Configuration Supabase manquante. "
            "Ajoutez `SUPABASE_URL` et `SUPABASE_KEY` dans vos secrets ou variables d'environnement."
        )
        return None
    try:
        return create_client(SUPABASE_URL, SUPABASE_KEY)
    except Exception as e:
        st.error(f"Erreur d'initialisation Supabase : {e}")
        return None


@st.cache_resource
def get_db_engine():
    """
    OBSOLÈTE : N'utilisez plus SQLAlchemy pour contourner le blocage IPv4 de Supabase.
    Utilisez get_supabase_client() à la place.
    """
    return None


def save_agri_prediction(data_dict: dict) -> bool:
    """Sauvegarde une prédiction agricole dans la table semeur_ia_coton via l'API REST."""
    return save_to_supabase("semeur_ia_coton", data_dict)


def save_health_prediction(data_dict: dict) -> bool:
    """Sauvegarde une prédiction santé dans la table predictions_sante via l'API REST."""
    return save_to_supabase("predictions_sante", data_dict)


def subscribe_user(nom: str, email: str, ville: str) -> bool:
    """Inscrit un utilisateur pour recevoir des alertes météo/santé pour sa ville."""
    data = {
        "nom": nom,
        "email_ou_tel": email,
        "ville": ville,
        "actif": True
    }
    return save_to_supabase("abonnements_alertes", data)


def save_to_supabase(table_name: str, data_dict: dict) -> bool:
    """
    Envoie une donnée directement à une table Supabase.
    C'est la méthode recommandée pour le Hackathon pour assurer la persistence cloud.
    """
    client = get_supabase_client()
    if client is None:
        return False
    try:
        response = client.table(table_name).insert(data_dict).execute()
        return True
    except Exception as e:
        st.error(f"Erreur d'envoi à Supabase ({table_name}) : {e}")
        return False
