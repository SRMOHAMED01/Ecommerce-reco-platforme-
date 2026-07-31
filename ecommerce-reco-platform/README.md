# Ecommerce Reco Platform — Recommandation + prévision de demande

Plateforme e-commerce démo : pipeline de données orchestré (Airflow +
dbt) construit un modèle en étoile à partir du dataset Olist, un moteur
de recommandation (collaborative filtering ALS) et un modèle de
prévision de demande (Prophet/XGBoost) sont exposés via une API FastAPI,
consommée par un frontend React avec dashboard admin.

C'est le projet **"systems engineering"** — profondeur infrastructure
(pipeline batch, orchestration, modèle en étoile, MLOps) plutôt que
profondeur algorithmique pure (voir le projet complémentaire
`streaming-reco-lab` pour ça).

---

## 1. Architecture

```
Olist CSV ──► load_ecommerce_raw.py ──► raw.* (DuckDB)
                                            │
                                    dbt : staging → intermediate → mart
                                            │
                              int_user_item_interactions (PIVOT)
                                            │
                                   fact_interactions
                                            │
                        ┌───────────────────┴────────────────────┐
                        ▼                                        ▼
          ml/recommendation/train.py               ml/forecasting/train.py
          (lit fact_interactions)          (lit int_product_sales_daily)
                        │                                        │
                        ▼                                        ▼
          ml/models/reco_ecommerce.pkl        ml/models/forecast_{id}.pkl
                        │                                        │
                        └───────────────────┬────────────────────┘
                                            ▼
                      backend/app (FastAPI, port 8000)
              recommendations.py / forecast.py / products.py / admin.py
                                            │
                                            ▼
                          frontend (React, port 5173)
              Home / ProductDetail / Cart / AdminDashboard
```

---

## 2. Structure et rôle de chaque dossier

```
ecommerce-reco-platform/
├── data/raw/                     # CSV Olist (non versionnés)
├── data_pipeline/
│   ├── ingestion/load_ecommerce_raw.py
│   ├── dags/ecommerce_etl_pipeline.py
│   └── dbt_project/models/
│       ├── staging/              # 5 fichiers, 1 par table brute
│       ├── intermediate/         # int_user_item_interactions (PIVOT)
│       │                         # int_product_sales_daily
│       └── mart/                 # dim_customer/product/date, fact_sales,
│                                  # fact_interactions
├── warehouse/                    # ecommerce.duckdb — fichier central
├── ml/
│   ├── recommendation/           # collaborative_filtering.py, train.py, serve.py
│   └── forecasting/              # demand_forecast.py, train.py
├── backend/app/                  # FastAPI : main, database, routers/
├── frontend/src/                 # React : pages/, components/, api/
├── infra/                        # Docker, CI/CD
├── tests/
└── README.md
```

---

## 3. Relation entre les fichiers — la chaîne complète

| Étape | Fichier | Lit | Écrit / Alimente |
|---|---|---|---|
| 1 | `load_ecommerce_raw.py` | CSV Olist | `raw.*` (5 tables) |
| 2 | `stg_*.sql` (5 fichiers) | `raw.*` | vues `staging.stg_*` |
| 3 | **`int_user_item_interactions.sql`** | tous les `stg_*` | table pivot — **fichier le plus important du projet** |
| 3b | `int_product_sales_daily.sql` | `stg_order_items`, `stg_orders` | agrégat quotidien pour le forecasting |
| 4 | `fact_interactions.sql` | `int_user_item_interactions` | table `mart.fact_interactions` |
| 4b | `dim_*.sql`, `fact_sales.sql` | `stg_*` correspondants | dimensions et faits de reporting |
| 5 | `ml/recommendation/train.py` | `mart.fact_interactions` | `reco_ecommerce.pkl` |
| 5b | `ml/forecasting/train.py` | `intermediate.int_product_sales_daily` | `forecast_{product_id}.pkl` (plusieurs) |
| 6 | `ml/recommendation/serve.py` | `reco_ecommerce.pkl` | fonction `get_recommendations()` |
| 7 | `backend/app/routers/recommendations.py` | `serve.py` + `dim_product` (via `database.py`) | `GET /api/recommendations/{userId}` |
| 7b | `backend/app/routers/forecast.py` | `forecast_*.pkl` + `demand_forecast.py` | `GET /api/forecast/{productId}` |
| 7c | `backend/app/routers/admin.py` | métriques dans les `.pkl` | `GET /api/admin/metrics` |
| 8 | `frontend/ProductCarousel.jsx` | `GET /api/recommendations/{userId}` | rangée de produits |
| 8b | `frontend/DemandForecastChart.jsx` | `GET /api/forecast/{productId}` | courbe + intervalle de confiance |
| 8c | `frontend/AdminDashboard.jsx` | `GET /api/admin/metrics` | KPIs du modèle |

**Différence clé avec un vrai microservice** : ici, contrairement à un
projet séparant explicitement le service ML, `backend/app/routers/*.py`
importe **directement** les fonctions Python de `ml/` (pas d'appel HTTP
interne) — architecture plus simple, adaptée à un projet solo. Documente
ce choix si on te demande "pourquoi pas un microservice ML séparé ?" :
la réponse honnête est que la séparation HTTP n'apporte de valeur que si
tu dois scaler indépendamment ces deux couches, ce qui n'est pas le cas
ici.

---

## 4. Ordre de développement — 8 phases

1. **Setup** : télécharge Olist, inspecte en Pandas, note les anomalies (`data/NOTES.md`)
2. **Ingestion** : `load_ecommerce_raw.py`, vérifie les 5 tables `raw.*`
3. **dbt** : staging → intermediate (le pivot !) → mart, `dbt test` doit passer
4. **Airflow** : le DAG, déclenchement manuel
5. **ML** : notebook d'exploration → `collaborative_filtering.py`/`train.py`/`serve.py` (reco), puis `demand_forecast.py`/`train.py` (forecasting)
6. **Backend** : `database.py` → routers un par un, testés via Swagger
7. **Frontend** : `ProductCarousel.jsx` isolé d'abord → `Home.jsx` → reste des pages
8. **Docker/CI-CD** : en dernier

---

## 5. Démarrage rapide

```bash
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt -r backend/requirements.txt --break-system-packages

python data_pipeline/ingestion/load_ecommerce_raw.py
cd data_pipeline/dbt_project && dbt run && dbt test && cd ../..

cd ml/recommendation && python train.py && cd ../..
cd ml/forecasting && python train.py && cd ../..

cd backend && uvicorn app.main:app --reload --port 8000 &
cd frontend && npm install && npm run dev
```

- **http://localhost:5173** — la boutique
- **http://localhost:8000/docs** — Swagger API

---

## 6. Limites connues (assumées)

- **Cold start** : utilisateur inconnu → fallback sur items populaires
- **Pas de vrai temps réel** : dataset Kaggle statique, DAG sans schedule automatique
- **Pas de vraie authentification** : `user_id` saisi manuellement dans la navbar pour simuler différents profils

---

## 7. CV

> Conception d'un pipeline de données end-to-end (Airflow, dbt, DuckDB,
> modèle en étoile) et d'un moteur de recommandation (collaborative
> filtering ALS) + prévision de demande (Prophet). API FastAPI et
> frontend React avec dashboard admin exposant les métriques du modèle
> (precision@k, MAE). Conteneurisé (Docker), CI/CD (GitHub Actions).
