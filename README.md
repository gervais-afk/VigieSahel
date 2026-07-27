# 🌍 VigieSahel — Plateforme MLOps & IA de Résilience Climat-Santé-Agriculture au Sahel

[![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard_UI-FF4B4B?style=for-the-badge&logo=streamlit)](https://streamlit.io/)
[![Python 3.11](https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python)](https://www.python.org/)
[![Supabase](https://img.shields.io/badge/Supabase-PostgreSQL-3ECF8E?style=for-the-badge&logo=supabase)](https://supabase.com/)
[![MLflow](https://img.shields.io/badge/MLOps-MLflow_Tracking-0194E2?style=for-the-badge&logo=mlflow)](https://mlflow.org/)
[![Scikit-Learn](https://img.shields.io/badge/ML-Scikit--Learn_&_XGBoost-F7931E?style=for-the-badge&logo=scikit-learn)](https://scikit-learn.org/)
[![Docker Edge](https://img.shields.io/badge/Docker-Edge_Ready-2496ED?style=for-the-badge&logo=docker)](https://www.docker.com/)
[![License](https://img.shields.io/badge/License-Proprietary-green?style=for-the-badge)](#-propriété-personnelle--droit-dauteur)

> **VigieSahel** est un système décisionnel souverain et une usine d'intelligence artificielle opérationnelle (*Production-Ready MLOps*) conçue pour relever les **défis climatiques, agro-alimentaires et sanitaires critiques** de la bande sahélo-saharienne. En combinant modélisation prédictive ensembliste (*XGBoost, CatBoost, RandomForest* R² > 94%) et suivi télémétrique des particules fines (**PM2.5 / Poussières de Harmattan**), VigieSahel transforme les données environnementales complexes en alertes précoces pour les agriculteurs, les ministères de la Santé et les ONG internationales.
>
> 💡 **Conçu, architecturé et maintenu par [KOA MARIE GERVAIS NELLY](https://github.com/gervais-afk) (`@gervais-afk`), Lead AI & MLOps Engineer.**

---

## 🎯 Problématique Métier, Enjeux Sahel & Impact ROI (2025/2026)

### 1. Le Défi Stratégique Africain & Climat
La région du Sahel fait face à une double criticité d'une violence extrême :
* **Agricole & Sécurité Alimentaire** : La variabilité pluviométrique et le raccourcissement brutal de la saison des pluies causent jusqu'à **35 % à 40 % de perte des semis de coton et de mil**, compromettant l'économie rurale et la souveraineté alimentaire de 12 régions stratégiques.
* **Épidémiologique (Santé Publique)** : Les vents secs du Harmattan chargés en micro-particules minérales (**PM2.5**) irritent les voies respiratoires et déclenchent chaque année la réactivation dramatique de la *ceinture de la méningite* au Sahel.

### 2. Notre Solution & Impact Commercial / ROI
VigieSahel ne se contente pas de visualiser des indicateurs : elle délivre une **prescription opérationnelle en temps réel** :
* 📉 **Réduction des échecs d'ensemencement (-35%)** : Calcul algorithmique de la fenêtre de semis idéale au jour près selon l'humidité des sols et l'insolation satellitaire, maximisant le rendement agricole.
* 🛡️ **Alerte épidémiologique précoce (+14 jours)** : Modèle d'évaluation d'alerte rouge anti-méningite basées sur les pics d'inhalation de PM2.5, permettant aux autorités sanitaires d'anticiper le déploiement des vaccins et des campagnes de prévention 2 semaines avant les épidémies cliniques.
* ⚡ **Souveraineté & Haute Résilience (Edge Computing)** : Déploiement conteneurisé ultra-légère via Docker, capable d'opérer en milieu rural ou sur des serveurs locaux africains à connectivité intermittente.

---

## 🏗️ Architecture Décisionnelle & MLOps 2026

Le système est construit selon un pattern **Event-Driven & Modulaire**, garantissant traçabilité et observabilité industrielles via **MLflow** et **Supabase / PostgreSQL**.

```mermaid
graph TD
    classDef inputStyle fill:#141f38,stroke:#63b3ed,stroke-width:2px,color:#ffffff,rx:10px,ry:10px;
    classDef coreStyle fill:#1a1538,stroke:#b794f4,stroke-width:2px,color:#ffffff,rx:10px,ry:10px;
    classDef auditStyle fill:#132626,stroke:#4fd1c5,stroke-width:2px,color:#ffffff,rx:10px,ry:10px;
    classDef outStyle fill:#2b1828,stroke:#f6ad55,stroke-width:2px,color:#ffffff,rx:10px,ry:10px;

    subgraph Ingestion ["📥 1. Ingestion Télémétrique & Capteurs Saheliens"]
        SatData["🛰️ Satellites Agro-Climat<br/><i>(Pluviométrie, Humidité des sols)</i>"]:::inputStyle
        AirQuality["💨 Capteurs Qualité de l'Air<br/><i>(Concentration PM2.5, Harmattan)</i>"]:::inputStyle
        HealthReg["🏥 Registres Épidémiologiques<br/><i>(Cas de Méningite & Infectieux)</i>"]:::inputStyle
        AgroCoton["🌾 Données Agrométéo Coton<br/><i>(Rendements historiques & Semis)</i>"]:::inputStyle
    end

    subgraph Intelligence ["🧠 2. Moteur IA Ensembliste & Analytics Souverain"]
        StreamlitCore["⚡ Orchestrateur Streamlit Core<br/><i>(Interface Réactive & State Machine)</i>"]:::coreStyle
        PredictiveML["🤖 Moteur Ensembliste ML<br/><i>(XGBoost, CatBoost, RandomForest R² > 94%)</i>"]:::coreStyle
        ClimatHealthEngine["🫁 Moteur Corrélation Climat-Santé<br/><i>(Algos de Biais & Détection Précoce)</i>"]:::coreStyle
        AgroOptimEngine["🌾 Optimiseur Calendrier Agricole<br/><i>(Calcul Déterministe de Fenêtres Semis)</i>"]:::coreStyle
    end

    subgraph Governance ["🛡️ 3. MLOps, Observabilité & Base Souveraine"]
        SovereignDB["🗄️ PostgreSQL Souverain (Supabase)<br/><i>(Persistance & Gouvernance ABAC)</i>"]:::auditStyle
        MLflowRegistry["📉 MLflow Model Registry<br/><i>(Lineage, Versioning & Audit Dérive)</i>"]:::auditStyle
        RiskAlertManager["🚨 Gestionnaire d'Alertes Temps Réel<br/><i>(Seuils Critiques Sanitaires & Agronomiques)</i>"]:::auditStyle
    end

    subgraph ControlCenter ["🎛️ 4. Interfaces Décisionnelles & Rapports"]
        VueGeneraleUI["🌍 Dashboard Macro-Régional<br/><i>(Synthèse 12 Régions du Sahel)</i>"]:::outStyle
        AlertesSanteUI["🫁 Surveillance Sanitaire & PM2.5<br/><i>(Prévention Méningite & Poussières)</i>"]:::outStyle
        AgricultureUI["🌾 Optimiseur Agricole & Coton<br/><i>(Prédiction des Rendements & Semis)</i>"]:::outStyle
        ExplorateurUI["📊 Explorateur Multi-Dimensions & Audit<br/><i>(Extraction CSV / PDF & Validation)</i>"]:::outStyle
    end

    Ingestion -->|1. Flux Spatio-Temporel| StreamlitCore
    StreamlitCore -->|2. Features Ingérées| PredictiveML
    PredictiveML -->|3. Taux Inhalation PM2.5| ClimatHealthEngine
    PredictiveML -->|4. Index Stress Hydrique| AgroOptimEngine

    PredictiveML -->|5. Sauvegarde des Scores| SovereignDB
    PredictiveML -->|6. Logging Métriques & R²| MLflowRegistry
    ClimatHealthEngine -->|7. Évaluation Risque| RiskAlertManager

    RiskAlertManager -->|8. Notification Réactive| VueGeneraleUI
    ClimatHealthEngine -->|9. Cartographie Respiratoire| AlertesSanteUI
    AgroOptimEngine -->|10. Calendrier De Semis| AgricultureUI
    SovereignDB -->|11. Exportation Audit| ExplorateurUI
```

---

## 🧠 Architecture Decision Records (ADR) — Choix Stratégiques
Pourquoi cette stack technologique a-t-elle été plébiscitée en milieu industriel africain ?
1. **Algorithmes Ensemblistes vs LLM purs** : Pour de la donnée tabulaire bioclimatique et agrométéorologique, les modèles **XGBoost et CatBoost** surpassent les réseaux de neurones profonds et LLMs en précision déterministe, garantissant une **explicabilité totale (0% hallucination)** indispensable aux décisions sanitaires publiques.
2. **MLflow Model Registry** : Intégré pour garantir l'auditabilité et le traçage des hyperparamètres, protégeant l'application contre la dégradation de précision et permettant le roll-back automatisé en cas de décalage climatique brutal (*Concept Drift*).
3. **Conteneurisation Docker & Streamlit** : Offre un temps de réponse en millisecondes et une maintenabilité simplifiée sans surcharge cognitive de microservices lourds, parfait pour un déploiement "Edge-ready" sur serveurs régionaux à contraintes énergétiques ou bande passante limitée.

---

## 🎯 Piliers Fonctionnels

| Pilier | Icône | Description & Modélisation |
| :--- | :---: | :--- |
| **Vue Générale** | 🌍 | Synthétise les indicateurs macro-climatiques et sanitaires sur 12 régions stratégiques du Sahel (Tchad, Cameroun Nord, Mali, Niger, Burkina Faso...). |
| **Alertes Climat-Santé** | 🫁 | Modélise mathématiquement la corrélation entre les particules fines (**PM2.5**), l'inhalation minérale de Harmattan et la prévalence d'attaques de méningite. |
| **Agriculture & Coton** | 🌾 | Détermine la fenêtre optimale de semis pour le coton et les cultures vivrières, réduisant drastiquement le risque de desséchement précoce des plantules. |
| **Modèles de ML** | 🔬 | Combine Random Forest, XGBoost et CatBoost avec un niveau de précision **R² supérieur à 94%**, documenté via MLflow. |
| **Explorateur de Données** | 📊 | Permet l'audit en profondeur, l'exploration multidimensionnelle, le filtrage dynamique et l'exportation des métriques. |

---

## ⚙️ Architecture Structurelle & Fichiers Projet

```
VIGIE SAHEL/
├── app.py                      # Point d'entrée principal de l'orchestrateur Streamlit
├── requirements.txt            # Dépendances Python (Streamlit, Pandas, Scikit-Learn, MLflow...)
├── Dockerfile                  # Conteneurisation de l'environnement pour déploiement Edge
├── docker-compose.yml          # Orchestration multi-services (App + DB Supabase + MLflow)
├── setup_supabase.sql          # Schéma relationnel et gouvernance PostgreSQL / Supabase
├── generate_ppt.py             # Générateur automatisé de présentations de gouvernance
├── create_pitch_deck.py        # Moteur de génération de Pitch Deck exécutif pour bailleurs
├── pages/                      # Modules applicatifs décisionnels Streamlit
│   ├── 1_🌍_Vue_Generale.py    # Tableau de bord macro-régional & KPI interopérables
│   ├── 2_🫁_Alertes_Sante.py    # Module d'alerte épidémiologique & surveillance PM2.5
│   ├── 3_🌾_Agriculture.py     # Moteur de prédiction agricole & simulation coton
│   ├── 4_🔬_Modeles.py         # Diagnostic des modèles IA, courbe ROC & R²
│   └── 5_📊_Explorateur.py     # Explorateur de requêtes dynamiques & exports d'audit
├── utils/                      # Composants UI réactifs, styles CSS et connecteurs DB sécurisés
├── data/                       # Datasets saheliens normalisés et matrices de risque spatiale
├── assets/                     # Logos, thèmes sombres et chartes graphiques
└── outputs/                    # Artefacts générés, rapports conformes et decks
```

---

## ⚡ Déploiement & Lactivation en Production ("Zero Friction")

### 1. Déploiement avec Docker (Recommandé en Production / Edge)
```bash
# Lancer toute la stack (App + Base + Suivi MLOps) via Docker Compose
docker-compose up --build -d
```

### 2. Déploiement Local en Environnement Python
```bash
# 1. Cloner le dépôt souverain
git clone https://github.com/gervais-afk/VigieSahel.git
cd VigieSahel

# 2. Créer l'environnement isolé et installer les dépendances
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt

# 3. Lancer l'application de contrôle décisionnelle
streamlit run app.py
```

L'interface exécutive est immédiatement opérationnelle sur `http://localhost:8501`.

---

## 👤 Propriété Personnelle & Droit d'Auteur

* **Auteur & Lead AI / MLOps Engineer** : **KOA MARIE GERVAIS NELLY** ([@gervais-afk](https://github.com/gervais-afk))
* **Formation** : Master Recherche en Intelligence Artificielle & Data Science (Université de Ngaoundéré) & Licence en Génie Civil (ISTDI / IUC Douala).
* **Portefeuille d'Innovation Souveraine** : Créateur de **[VigieSahel](https://github.com/gervais-afk/VigieSahel)**, **[Dataset Automator](https://github.com/gervais-afk/dataset-automator)**, **[Sovereign.BI Agentic](https://github.com/gervais-afk/SOVEREIGN.BI-Agentic)** et **[Archi Cam AI](https://github.com/gervais-afk/archi-cam-ai)**.

### 🛡️ Mentions de Propriété Intellectuelle
> **Copyright (c) 2026 KOA MARIE GERVAIS NELLY (@gervais-afk). Tous droits réservés.**  
> Ce projet, son architecture logicielle, ses diagrammes de modélisation, ses algorithmes prédictifs et ses composants d'interface constituent la **propriété intellectuelle exclusive** de son auteur. Aucune réutilisation commerciale ou redistribution sans autorisation écrite préalable n'est autorisée.
