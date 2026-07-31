"""
=====================================================================
FICHIER : backend/app/main.py
ROLE    : Point d'entree FastAPI -- assemble tous les routers
=====================================================================

RELATION : monte routers/recommendations.py, forecast.py, products.py,
admin.py. C'est l'API consommee par frontend/src/api/client.js.

CE QUE TU DOIS ECRIRE
------------------------
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import recommendations, forecast, products, admin

app = FastAPI(title="Ecommerce Reco API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"], allow_headers=["*"],
)

app.include_router(recommendations.router, prefix="/api/recommendations", tags=["recommendations"])
app.include_router(forecast.router, prefix="/api/forecast", tags=["forecast"])
app.include_router(products.router, prefix="/api/products", tags=["products"])
app.include_router(admin.router, prefix="/api/admin", tags=["admin"])

@app.get("/health")
def health(): return {"status": "ok"}

COMMANDE POUR TESTER
---------------------
uvicorn app.main:app --reload --port 8000
http://localhost:8000/docs
"""

# Ecris ton code ici.
