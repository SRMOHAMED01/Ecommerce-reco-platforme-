"""
=====================================================================
FICHIER : backend/app/routers/forecast.py
ROLE    : Route de prevision de demande
=====================================================================

RELATION : charge ml/models/forecast_{product_id}.pkl (produit par
ml/forecasting/train.py) et utilise ml/forecasting/demand_forecast.py::forecast_prophet().
Consomme par frontend/src/components/DemandForecastChart.jsx.

CE QUE TU DOIS ECRIRE
------------------------
from fastapi import APIRouter, HTTPException
import joblib
from ml.forecasting.demand_forecast import forecast_prophet

router = APIRouter()

@router.get("/{product_id}")
def get_forecast(product_id: str, horizon_days: int = 30):
    try:
        bundle = joblib.load(f"ml/models/forecast_{product_id}.pkl")
    except FileNotFoundError:
        raise HTTPException(404, f"Aucun modele de prevision pour {product_id}")

    forecast_df = forecast_prophet(bundle["model"], horizon_days)
    points = forecast_df.rename(columns={
        "ds": "date", "yhat": "predicted_value",
        "yhat_lower": "lower_bound", "yhat_upper": "upper_bound"
    }).to_dict(orient="records")

    return {"product_id": product_id, "horizon_days": horizon_days, "points": points}

COMMANDE POUR TESTER
---------------------
curl http://localhost:8000/api/forecast/{product_id}?horizon_days=30
"""

# Ecris ton code ici.
