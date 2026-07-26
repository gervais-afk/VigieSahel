# 🌍 VigieSahel — Plateforme d'Intelligence Artificielle & Résilience Climat-Santé au Sahel

[![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard_UI-FF4B4B?style=for-the-badge&logo=streamlit)](https://streamlit.io/)
[![Python 3.11](https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python)](https://www.python.org/)
[![Supabase](https://img.shields.io/badge/Supabase-PostgreSQL-3ECF8E?style=for-the-badge&logo=supabase)](https://supabase.com/)
[![MLflow](https://img.shields.io/badge/MLOps-MLflow_Tracking-0194E2?style=for-the-badge&logo=mlflow)](https://mlflow.org/)
[![Scikit-Learn](https://img.shields.io/badge/ML-Scikit--Learn_&_XGBoost-F7931E?style=for-the-badge&logo=scikit-learn)](https://scikit-learn.org/)
[![License](https://img.shields.io/badge/License-Proprietary-green?style=for-the-badge)](#-propri%C3%A9t%C3%A9-personnelle--droit-dauteur)

> **VigieSahel** est une plateforme d'intelligence artificielle de pointe et d'analyse décisionnelle dédiée à la **résilience climat-santé** et à la **sécurité alimentaire** dans la bande sahélo-saharienne. Elle combine l'apprentissage automatique (Machine Learning), le suivi épidémiologique (PM2.5, méningite, affections respiratoires) et l'optimisation agro-climatique (fenêtres de semis du coton). Conçue, développée et maintenue par **KOA MARIE GERVAIS NELLY** (`@gervais-afk`).

---

## 🌟 Architecture Globale & Flux de Données

```mermaid
graph TD
    classDef inputStyle fill:#141f38,stroke:#63b3ed,stroke-width:2px,color:#ffffff,rx:10px,ry:10px;
    classDef coreStyle fill:#1a1538,stroke:#b794f4,stroke-width:2px,color:#ffffff,rx:10px,ry:10px;
    classDef auditStyle fill:#132626,stroke:#4fd1c5,stroke-width:2px,color:#ffffff,rx:10px,ry:10px;
    classDef outStyle fill:#2b1828,stroke:#f6ad55,stroke-width:2px,color:#ffffff,rx:10px,ry:10px;

    subgraph Ingestion ["📥 1. Ingestion Multi-Source & Capteurs Saheliens"]
        SatData["🛰️ Données Satellites Agro-Climat<br/><i>(Pluviométrie, Température, Humidité)</i>"]:::inputStyle
        AirQuality["💨 Capteurs Qualité de l'Air<br/><i>(Concentration PM2.5, Poussières Harmattan)</i>"]:::inputStyle
        HealthReg["🏥 Registres Épidémiologiques<br/><i>(Cas de Méningite & Infectieux)</i>"]:::inputStyle
        AgroCoton["🌾 Données Agrométéo Coton<br/><i>(Rendements historiques & Fenêtres de Semis)</i>"]:::inputStyle
    end

    subgraph Intelligence ["🧠 2. Moteur IA Dual & Analytics Souverain"]
        StreamlitCore["⚡ Orchestrateur Streamlit Core<br/><i>(Interface Réactive & Moteur de Navigation)</i>"]:::coreStyle
        PredictiveML["🤖 Algorithmes ML Prédictifs<br/><i>(RandomForest, XGBoost, CatBoost R² > 94%)</i>"]:::coreStyle
        ClimatHealthEngine["🫁 Moteur de Corrélation Climat-Santé<br/><i>(Détection Précoce de Risques)</i>"]:::coreStyle
        AgroOptimEngine["🌾 Optimiseur Calendrier Agricole<br/><i>(Calcul des Fenêtres de Semis Optimales)</i>"]:::coreStyle
    end

    subgraph Governance ["🛡️ 3. Stockage, Sécurité & Tracking MLOps"]
        SovereignDB["🗄️ Base Souveraine Supabase / Postgres<br/><i>(Historique & Métriques Sécurisées)</i>"]:::auditStyle
        MLflowRegistry["📉 MLflow Tracking & Lineage<br/><i>(Suivi des Expérimentations & Artefacts)</i>"]:::auditStyle
        RiskAlertManager["🚨 Gestionnaire de Seuils & Alertes<br/><i>(Alertes Précoces Sanitaires & Climatiques)</i>"]:::auditStyle
    end

    subgraph ControlCenter ["🎛️ 4. Centre de Contrôle & Dashboard Décisionnel"]
        VueGeneraleUI["🌍 Vue Générale Interrégionale<br/><i>(Synthèse 12 Régions du Sahel)</i>"]:::outStyle
        AlertesSanteUI["🫁 Surveillance Sanitaire & PM2.5<br/><i>(Prévention Méningite & Poussières)</i>"]:::outStyle
        AgricultureUI["🌾 Dashboard Agricole & Coton<br/><i>(Prédiction des Rendements & Semis)</i>"]:::outStyle
        ExplorateurUI["📊 Explorateur Multi-Dimensions & Modèles<br/><i>(Audit & Visualisation des Données)</i>"]:::outStyle
    end

    Ingestion -->|1. Flux Spatio-Temporel| StreamlitCore
    StreamlitCore -->|2. Variables Explicatives| PredictiveML
    PredictiveML -->|3. Alertes Poussière & PM2.5| ClimatHealthEngine
    PredictiveML -->|4. Analyse Stress Hydrique| AgroOptimEngine

    PredictiveML -->|5. Sauvegarde Prédictions| SovereignDB
    PredictiveML -->|6. Logging Métriques R²| MLflowRegistry
    ClimatHealthEngine -->|7. Évaluation Des Risques| RiskAlertManager

    RiskAlertManager -->|8. Visualisation Temps Réel| VueGeneraleUI
    ClimatHealthEngine -->|9. Indicateurs Respiratoires| AlertesSanteUI
    AgroOptimEngine -->|10. Calendrier De Semis| AgricultureUI
    SovereignDB -->|11. Extraction & Filtrage| ExplorateurUI
```

---

## 🎯 Piliers Fonctionnels de VigieSahel

| Pilier | Icône | Description & Modélisation |
| :--- | :---: | :--- |
| **Vue Générale** | 🌍 | Synthetise les indicateurs macro-climatiques et sanitaires sur 12 régions stratégiques du Sahel. |
| **Alertes Climat-Santé** | 🫁 | Modélise la corrélation entre les particules fines (**PM2.5**), les poussières de Harmattan et la prévalence de la méningite. |
| **Agriculture & Coton** | 🌾 | Détermine la fenêtre optimale de semis pour le coton et les cultures vivrières, prévenant les échecs de levée. |
| **Modèles de ML** | 🔬 | Combine Random Forest, XGBoost et CatBoost avec un niveau de précision R² supérieur à 94%. |
| **Explorateur de Données** | 📊 | Permet l'analyse interactive, le filtrage dynamique et l'exportation des données souveraines. |

---

## ⚙️ Architecture Technologique & Fichiers Projet

```
VIGIE SAHEL/
├── app.py                      # Point d'entrée principal Streamlit
├── requirements.txt            # Dépendances Python (Streamlit, Pandas, Scikit-learn, etc.)
├── Dockerfile                  # Conteneurisation pour déploiement edge
├── docker-compose.yml          # Orchestration multi-services (App + DB)
├── setup_supabase.sql          # Schéma de base de données PostgreSQL / Supabase
├── generate_ppt.py             # Générateur automatisé de présentations exécutives
├── create_pitch_deck.py        # Moteur de génération du Pitch Deck
├── pages/                      # Modules applicatifs Streamlit
│   ├── 1_🌍_Vue_Generale.py    # Tableau de bord macro-régional
│   ├── 2_🫁_Alertes_Sante.py    # Module d'alerte épidémiologique & PM2.5
│   ├── 3_🌾_Agriculture.py     # Module de prédiction agricole & coton
│   ├── 4_🔬_Modeles.py         # Diagnostic des modèles IA & métriques
│   └── 5_📊_Explorateur.py     # Explorateur dynamique de données
├── utils/                      # Composants UI, styles CSS et connecteurs DB
├── data/                       # Datasets locaux et matrices de risque
├── assets/                     # Logos, thèmes et chartes graphiques
└── outputs/                    # Artefacts générés, rapports et decks
```

---

## ⚡ Lancement Rapide

```bash
# 1. Cloner le dépôt
git clone https://github.com/gervais-afk/VigieSahel.git
cd VigieSahel

# 2. Créer un environnement virtuel et installer les dépendances
python -m venv .venv
source .venv/bin/activate  # Sur Windows: .venv\Scripts\activate
pip install -r requirements.txt

# 3. Lancer l'application Streamlit
streamlit run app.py
```

L'application sera accessible sur `http://localhost:8501`.

---

## 👤 Propriété Personnelle & Droit d'Auteur

* **Auteur & Ingénieur Concepteur Principal** : **KOA MARIE GERVAIS NELLY** ([@gervais-afk](https://github.com/gervais-afk))
* **Formation** : Master Recherche en Intelligence Artificielle & Data Science (Université de Ngaoundéré) & Licence en Génie Civil (ISTDI / IUC Douala).
* **Portefeuille d'Innovation Souveraine** : Créateur de **VigieSahel**, **[Dataset Automator](https://github.com/gervais-afk/dataset-automator)** et **[Archi Cam AI](https://github.com/gervais-afk/archi-cam-ai)**.

### 🛡️ Mentions de Propriété Intellectuelle
> **Copyright (c) 2026 KOA MARIE GERVAIS NELLY (@gervais-afk). Tous droits réservés.**  
> Ce projet, son architecture logicielle, ses diagrammes de modélisation, ses algorithmes prédictifs et ses composants d'interface constituent la **propriété intellectuelle exclusive** de son auteur. Aucune réutilisation commerciale ou redistribution sans autorisation écrite préalable n'est autorisée.
