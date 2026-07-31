"""
=====================================================================
FICHIER : backend/app/routers/products.py
ROLE    : CRUD produits basique pour la boutique demo
=====================================================================

RELATION : lit dim_product (via app.database.query()). Consomme par
frontend/src/pages/Home.jsx et ProductDetail.jsx.

CE QUE TU DOIS ECRIRE
------------------------
from fastapi import APIRouter, HTTPException
from app.database import query

router = APIRouter()

@router.get("")
def list_products():
    return query("SELECT * FROM dim_product LIMIT 100")

@router.get("/{product_id}")
def get_product(product_id: str):
    rows = query("SELECT * FROM dim_product WHERE product_id = ?", [product_id])
    if not rows:
        raise HTTPException(404, "Produit introuvable")
    return rows[0]

COMMANDE POUR TESTER
---------------------
curl http://localhost:8000/api/products
"""

# Ecris ton code ici.
