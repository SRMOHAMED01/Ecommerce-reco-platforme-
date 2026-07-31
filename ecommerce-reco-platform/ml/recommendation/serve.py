"""
=====================================================================
FICHIER : ml/recommendation/serve.py
ROLE    : Charge le modele entraine, expose get_recommendations()
=====================================================================

RELATION : LIT ml/models/reco_ecommerce.pkl (produit par train.py).
CONSOMME EN AVAL par backend/app/routers/recommendations.py (appelle
directement cette fonction Python -- ici pas de micro-service separe,
le backend FastAPI EST le service qui sert le ML, contrairement au
projet combine precedent qui avait un ml-service distinct).

CE QUE TU DOIS ECRIRE
------------------------
1. Cache module-level (charge le .pkl une seule fois) :
   import joblib
   _BUNDLE = None
   def _load():
       global _BUNDLE
       if _BUNDLE is None:
           _BUNDLE = joblib.load("ml/models/reco_ecommerce.pkl")
       return _BUNDLE

2. def get_recommendations(user_id: str, n: int = 10) -> dict :
   bundle = _load()
   model, user_cats, item_cats = bundle["model"], bundle["user_categories"], bundle["item_categories"]

   if user_id not in user_cats:
       # COLD START : utilisateur inconnu au training -- fallback sur
       # les items populaires plutot que de lever une exception
       return {"item_ids": bundle["popular_items_fallback"][:n], "is_cold_start": True}

   user_index = user_cats.get_loc(user_id)
   recommended_indices, scores = model.recommend(user_index, ...)  # verifie
   # la signature exacte selon ta version de `implicit`
   item_ids = [item_cats[i] for i in recommended_indices]
   return {"item_ids": item_ids, "is_cold_start": False}

COMMANDE POUR TESTER
---------------------
python -c "from ml.recommendation.serve import get_recommendations; print(get_recommendations('un_vrai_user_id', 5))"

ETAPE SUIVANTE
----------------
Une fois teste en ligne de commande, branche cette fonction dans
backend/app/routers/recommendations.py.
"""

# Ecris ton code ici.
