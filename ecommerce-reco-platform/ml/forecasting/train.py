"""
=====================================================================
FICHIER : ml/forecasting/train.py
ROLE    : Entraine un modele de prevision par produit (top N)
=====================================================================

RELATION : LIT warehouse/ecommerce.duckdb table intermediate.int_product_sales_daily.
UTILISE demand_forecast.py. ECRIT ml/models/forecast_{product_id}.pkl.
CONSOMME EN AVAL par backend/app/routers/forecast.py.

CE QUE TU DOIS ECRIRE
------------------------
1. get_top_products(db_path, n=20) -> list[str] :
   requete : SELECT product_id, SUM(daily_units_sold) as total
   FROM int_product_sales_daily GROUP BY 1 ORDER BY total DESC LIMIT n

2. train_forecast_for_product(product_id, db_path) :
   - charge les donnees du produit
   - split temporel (garde les 4 dernieres semaines pour test)
   - renomme colonnes pour Prophet (sale_date -> ds, daily_units_sold -> y)
   - entraine, predit sur le test, evalue
   - joblib.dump({"model": model, "metrics": metrics}, f"../models/forecast_{product_id}.pkl")

3. if __name__ == "__main__": boucle sur get_top_products() et appelle
   train_forecast_for_product() pour chacun

POINT D'ATTENTION
-------------------
Certains produits ont un historique trop court pour Prophet -- verifie
len(df) avant d'entrainer, skip avec un warning si insuffisant plutot
que de laisser planter silencieusement.

COMMANDE POUR TESTER
---------------------
cd ml/forecasting && python train.py
"""

# Ecris ton code ici.
