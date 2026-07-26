-- Table pour les prédictions agricoles
CREATE TABLE IF NOT EXISTS semeur_ia_coton (
    id SERIAL PRIMARY KEY,
    region VARCHAR(255),
    ville VARCHAR(255),
    date_prediction TIMESTAMP,
    temp_max FLOAT,
    precipitation FLOAT,
    agri_risk FLOAT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Table pour les prédictions santé
CREATE TABLE IF NOT EXISTS predictions_sante (
    id SERIAL PRIMARY KEY,
    region VARCHAR(255),
    ville VARCHAR(255),
    date_prediction TIMESTAMP,
    pm25_estime FLOAT,
    alerte_48h FLOAT,
    meningite_risk_score FLOAT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Table pour les abonnements aux alertes Puits/Air (Phase 2 Hackathon)
CREATE TABLE IF NOT EXISTS abonnements_alertes (
    id SERIAL PRIMARY KEY,
    nom VARCHAR(255) NOT NULL,
    email_ou_tel VARCHAR(255) NOT NULL,
    ville VARCHAR(255) NOT NULL,
    actif BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
