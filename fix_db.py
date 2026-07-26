import os
from sqlalchemy import create_engine, text
from sqlalchemy.exc import SQLAlchemyError
from utils.db import DB_HOST, DB_PORT, DB_NAME, DB_USER, DB_PASSWORD

def fix_database():
    print("Tentative de connexion à la base de données PostgreSQL...")
    db_url = f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    
    try:
        engine = create_engine(db_url)
        with engine.begin() as conn:
            print("Modification de la table semeur_ia_coton...")
            conn.execute(text("ALTER TABLE semeur_ia_coton ADD COLUMN IF NOT EXISTS ville VARCHAR(255);"))
            conn.execute(text("ALTER TABLE semeur_ia_coton ADD COLUMN IF NOT EXISTS date_prediction TIMESTAMP;"))
            conn.execute(text("ALTER TABLE semeur_ia_coton ADD COLUMN IF NOT EXISTS temp_max FLOAT;"))
            conn.execute(text("ALTER TABLE semeur_ia_coton ADD COLUMN IF NOT EXISTS precipitation FLOAT;"))
            conn.execute(text("ALTER TABLE semeur_ia_coton ADD COLUMN IF NOT EXISTS agri_risk FLOAT;"))
            
            print("Modification de la table predictions_sante...")
            conn.execute(text("ALTER TABLE predictions_sante ADD COLUMN IF NOT EXISTS ville VARCHAR(255);"))
            conn.execute(text("ALTER TABLE predictions_sante ADD COLUMN IF NOT EXISTS date_prediction TIMESTAMP;"))
            conn.execute(text("ALTER TABLE predictions_sante ADD COLUMN IF NOT EXISTS pm25_estime FLOAT;"))
            conn.execute(text("ALTER TABLE predictions_sante ADD COLUMN IF NOT EXISTS alerte_48h FLOAT;"))
            conn.execute(text("ALTER TABLE predictions_sante ADD COLUMN IF NOT EXISTS meningite_risk_score FLOAT;"))
            
        print("✅ Base de données mise à jour avec succès. Toutes les colonnes (ville, dates, prédictions) ont été ajoutées.")
    except SQLAlchemyError as e:
        print(f"❌ Erreur lors de la mise à jour de la base de données : {e}")

if __name__ == "__main__":
    fix_database()
