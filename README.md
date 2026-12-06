<div align="center">

# VigieSahel

**Air-quality, health and farming risk for 31 Cameroonian cities, forecast from daily weather data.**

*Hackathon prototype: a Streamlit dashboard backed by gradient-boosting models and a Supabase database.*

![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=flat-square&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-dashboard-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)
![XGBoost](https://img.shields.io/badge/XGBoost_·_LightGBM-models-337AB7?style=flat-square)
![Supabase](https://img.shields.io/badge/Supabase-PostgreSQL-3ECF8E?style=flat-square&logo=supabase&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-ready-2496ED?style=flat-square&logo=docker&logoColor=white)

</div>

<p align="center">
  <img src="docs/screenshots/vigie-home.webp" alt="VigieSahel dashboard home screen" width="100%">
  <br><sub>Real home screen, run locally on 6 December 2026.</sub>
</p>

---

## The problem

In northern Cameroon and across the Sahel, the dry **Harmattan** wind carries fine dust (PM2.5) for months. Dust peaks come with more respiratory infections and are linked to the meningitis season. The same weather swings decide when farmers can safely sow.

Most of this risk can be read from weather data a few days ahead. VigieSahel turns that data into simple per-city alerts.

## What it does

| Screen | Purpose |
|---|---|
| 🌍 **Overview** | Map and key indicators for the 31 cities |
| 🫁 **Health alerts** | PM2.5 forecast, respiratory-risk level, and email alert sign-up |
| 🌾 **Agriculture** | Farming risk score and a sowing simulator you can save |
| 🔬 **Models** | Test metrics of the three models |
| 📊 **Explorer** | Filter, compare and export the data |

## Data and models

- **Data:** daily weather for **31 cities in Cameroon, 2020–2025** (temperature, rain, wind, humidity, radiation…), with the PM2.5 target taken from the **CAMS** atmospheric reanalysis.
- **Features:** 82 to 91 per model: calendar, a Harmattan flag, a stagnation index, and 7/14/30-day rolling windows.
- **Models** (scores on the held-out test split, from `data/processed/metadata_*.json`):

| Model | Target | Algorithm | R² | MAE |
|---|---|---|---|---|
| Air quality | PM2.5 of the day | XGBoost | 0.985 | 1.9 µg/m³ |
| 48 h alert | PM2.5 two days ahead | LightGBM | 0.909 | 4.6 µg/m³ |
| Farming risk | Agricultural risk score | LightGBM | 0.9996 | 0.025 |

> The farming score is computed from the same weather variables the model sees, so its near-perfect R² mostly shows that the model learned that formula. It is not a yield forecast. The PM2.5 scores are measured against CAMS reanalysis, not against ground sensors.

`data/processed/predictions_test.csv` holds about 22,000 test predictions (real vs predicted PM2.5, error, alert level) that you can inspect directly.

## Architecture

```mermaid
flowchart LR
    W[Daily weather<br/>31 cities · 2020–2025] --> F[Feature engineering<br/>rolling windows · Harmattan flag]
    F --> M[XGBoost · LightGBM<br/>3 models]
    M --> A[Streamlit dashboard<br/>5 pages · Folium maps]
    A <--> S[(Supabase<br/>simulations · predictions · subscriptions)]
    S --> E[Email alerts<br/>Resend]
```

## Quickstart

```bash
git clone https://github.com/gervais-afk/VigieSahel.git
cd VigieSahel
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

Open <http://localhost:8501>, or use Docker: `docker-compose up --build`.

**Optional settings** go in `.streamlit/secrets.toml` (never committed): `SUPABASE_URL` and `SUPABASE_KEY` to save simulations and alert subscriptions (schema in `setup_supabase.sql`), and `RESEND_API_KEY` to send alert emails. Without them, the dashboard still opens; the saving features show a configuration warning.

> The full training table (`dataset_final_cameroon.parquet`) is not in the repository. Some charts stay empty without it; the model metadata and test predictions are included.

<details>
<summary><b>Project layout</b></summary>

```
app.py                   Streamlit entry point
pages/                   The five dashboard pages
utils/                   Data loading, predictor, database client, styles
data/processed/          Model metadata, feature lists, test predictions
scripts/                 Email alert job
setup_supabase.sql       Database schema (3 tables)
prepa hackaton.ipynb     Data preparation and model training notebook
Dockerfile, docker-compose.yml
```

</details>

## Honest scope

- Built for a hackathon. It is a decision-support prototype, not a validated public-health tool.
- Health and farming risk levels are rules on top of the forecasts. They have not been checked against hospital or harvest records.
- No live data feed yet: the dashboard reads the processed files.

## Author

**KOA Marie Gervais Nelly**, AI engineer (Master's in Applied AI, University of Ngaoundéré, in progress).

[Portfolio](https://portfolio-gervais.vercel.app/?lang=en) · [LinkedIn](https://www.linkedin.com/in/marie-gervais-koa) · [GitHub](https://github.com/gervais-afk)

<details>
<summary><b>🇫🇷 En français</b></summary>

<br>

**VigieSahel** prévoit la qualité de l'air (PM2.5), le risque respiratoire et le risque agricole pour 31 villes du Cameroun, à partir de données météo quotidiennes (2020–2025).

- Trois modèles : XGBoost pour les PM2.5 du jour (R² 0,985), LightGBM pour l'alerte à 48 h (R² 0,909) et pour le score de risque agricole.
- Tableau de bord Streamlit en 5 pages, base Supabase et alertes par e-mail.
- Prototype de hackathon : les niveaux de risque n'ont pas été vérifiés sur des données d'hôpitaux ou de récoltes.

</details>

## License

No license file yet: all rights reserved by the author. © 2026 KOA Marie Gervais Nelly.
