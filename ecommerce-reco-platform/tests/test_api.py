"""
FICHIER : tests/test_api.py -- teste les routes FastAPI

CE QUE TU DOIS ECRIRE
------------------------
from fastapi.testclient import TestClient
from app.main import app
client = TestClient(app)

1. test_health() : GET /health -> 200
2. test_products_list() : mock app.database.query -> GET /api/products -> liste
3. test_product_detail_404() : GET /api/products/inexistant -> 404
4. test_recommendations_cold_start() : mock get_recommendations pour
   retourner un fallback -> verifie que la reponse contient is_cold_start=True

COMMANDE : pytest tests/test_api.py -v
"""

# Ecris tes tests ici.
