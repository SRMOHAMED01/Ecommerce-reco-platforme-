"""
=====================================================================
FICHIER : backend/app/routers/admin.py
ROLE    : Expose les metriques du modele ML pour le dashboard admin
=====================================================================

RELATION : lit ml/models/reco_ecommerce.pkl (champ "metrics" sauvegarde
par train.py) et agrege les MAE des fichiers forecast_*.pkl. Consomme
par frontend/src/pages/AdminDashboard.jsx.

CE QUE TU DOIS ECRIRE
------------------------
from fastapi import APIRouter
import joblib, glob

router = APIRouter()

@router.get("/metrics")
def get_metrics():
    reco_bundle = joblib.load("ml/models/reco_ecommerce.pkl")
    reco_metrics = reco_bundle["metrics"]

    forecast_files = glob.glob("ml/models/forecast_*.pkl")
    forecast_metrics = []
    for f in forecast_files:
        bundle = joblib.load(f)
        product_id = f.split("forecast_")[1].replace(".pkl", "")
        forecast_metrics.append({"product_id": product_id, **bundle["metrics"]})

    return {
        "recommendation": reco_metrics,
        "forecasting": forecast_metrics,
    }

COMMANDE POUR TESTER
---------------------
curl http://localhost:8000/api/admin/metrics
"""

# Ecris ton code ici.
