"""
=====================================================================
FICHIER : backend/app/routers/recommendations.py
ROLE    : Route LA PLUS IMPORTANTE -- recommandations enrichies avec
          les vraies infos produit
=====================================================================

RELATION : appelle ml/recommendation/serve.py::get_recommendations()
directement (import Python, pas de micro-service HTTP separe ici),
PUIS enrichit les item_id bruts avec app.database.query() sur dim_product.
Consomme par frontend/src/components/ProductCarousel.jsx.

CE QUE TU DOIS ECRIRE
------------------------
from fastapi import APIRouter
from app.database import query
from ml.recommendation.serve import get_recommendations

router = APIRouter()

@router.get("/{user_id}")
def recommend(user_id: str, n: int = 10):
    result = get_recommendations(user_id, n)
    item_ids = result["item_ids"]

    if not item_ids:
        return {"products": [], "is_cold_start": result["is_cold_start"]}

    placeholders = ",".join(["?"] * len(item_ids))
    products = query(f"SELECT * FROM dim_product WHERE product_id IN ({placeholders})", item_ids)

    return {"products": products, "is_cold_start": result["is_cold_start"]}

COMMANDE POUR TESTER
---------------------
curl http://localhost:8000/api/recommendations/{user_id}?n=10
"""

# Ecris ton code ici.
