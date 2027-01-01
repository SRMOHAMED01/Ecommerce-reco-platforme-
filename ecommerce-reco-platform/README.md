# ShelfSignal

ShelfSignal helps a small merchant decide which products to surface to a shopper and whether available stock can cover expected demand. Both decisions use the same delivered-order history.

## What the demo does

- **Catalog and discovery.** Browse products, open a product detail page, and switch shopper profiles. Recommendations explain whether a product comes from a category the shopper buys or is popular across the store.
- **Stock planning.** Pick a product and a 7-, 14-, or 28-day window. Enter units on hand to see the projected shortfall. The forecast shows its daily error on a 14-day holdout beside the error from a flat-average baseline.
- **Reproducible data.** Start with built-in sample data or five Olist CSV files. The demo labels the source and forecasts forward from the last day in that dataset. Prices are historical median sale prices in BRL.

## Run locally

Use Python 3.11+ and Node 22.12+.

In PowerShell, run from this project directory:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m data_pipeline.build_warehouse --demo
.\.venv\Scripts\python.exe -m uvicorn backend.app.main:app --port 8000
```

In a second terminal:

```powershell
cd frontend
npm.cmd ci
npm.cmd run dev
```

Open [the catalog](http://localhost:5173) or [the API docs](http://localhost:8000/docs). In the catalog, enter **demo-1**, **demo-2**, or **demo-3** to see different rankings. Open **Field Notebook**, click **Plan stock for this product**, and enter a stock count. Use an empty or unknown profile to see the popularity fallback.

The synthetic data includes nine products and 84 calendar days. To build with Olist instead, place the five files listed in [data/NOTES.md](data/NOTES.md) under `data/raw/` and run the warehouse command without `--demo`. The Olist flow is designed for its CSV schema and has been verified with synthetic data in that shape. To use another warehouse file, set `WAREHOUSE_PATH` to the same absolute path when building the data and starting FastAPI.

## Architecture

```text
Olist CSVs or demo generator
  → transactional DuckDB ingestion into raw.*
  → dbt staging, intermediate models and analytics marts
  → read-only FastAPI routes
  → React catalog and stock planner
```

| Layer | Responsibility |
| --- | --- |
| `data_pipeline/` | Load the five files, filter delivered orders, use stable customer IDs, and validate the warehouse before replacing the existing file. |
| `ml/recommendation/` | Rank by a shopper’s past category purchases, then by product popularity. Unknown profiles get a popularity ranking. |
| `ml/forecasting/` | Average the last four observations for each weekday, treating days without sales as zero. Evaluate the weekday method and the flat average against the same two-week holdout. |
| `backend/app/` | Read the warehouse and expose the catalog, recommendation reasons, and a demand projection with dates and error metrics. |
| `frontend/` | Serve the catalog, product details, and stock planner. The Vite proxy keeps API calls same-origin during development and preview. |

The planner shows a shortage estimate based on units on hand. Supplier lead times, incoming stock, and safety stock are outside the current calculation. Historical sales can also understate demand when inventory was unavailable.

## Verification

From this directory, run `python -m pytest -q` with the project environment active. The integration fixture builds its own sample warehouse through dbt. From `frontend/`, run `npm run build` after installing dependencies.

## Demo completion rubric

The weights describe a portfolio demo with model comparisons, automated delivery, and a simple storefront flow.

| Milestone | Weight | Earned |
| --- | ---: | ---: |
| Reproducible ingestion, warehouse and data checks | 20 | 20 |
| Catalog, API, planner and local demo flow | 20 | 20 |
| Recommendation and forecast baselines with explanations | 15 | 15 |
| Automated integration and regression tests | 10 | 10 |
| Recommendation holdout evaluation and comparison against trained models | 15 | 0 |
| Airflow scheduling, Docker and CI deployment | 15 | 0 |
| Cart and simulated checkout | 5 | 0 |
| **Total** | **100** | **65** |

Airflow, infrastructure, and the original ALS and Prophet/XGBoost training files remain scaffolds for the milestones above.
