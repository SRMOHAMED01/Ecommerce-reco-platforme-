"""
=====================================================================
FICHIER : ml/recommendation/train.py
ROLE    : Charge fact_interactions, entraine le modele ALS, evalue, sauvegarde
=====================================================================

RELATION : LIT warehouse/ecommerce.duckdb table mart.fact_interactions
(produite par fact_interactions.sql). UTILISE collaborative_filtering.py.
ECRIT ml/models/reco_ecommerce.pkl. CONSOMME EN AVAL par serve.py.

CE QUE TU DOIS ECRIRE
------------------------
1. import duckdb, joblib
   from collaborative_filtering import build_interaction_matrix, train_als_model, split_train_test_temporal, evaluate_precision_recall_at_k

2. def main(db_path="../../warehouse/ecommerce.duckdb"):
   con = duckdb.connect(db_path, read_only=True)
   df = con.sql("SELECT * FROM fact_interactions").df()

   train_df, test_df = split_train_test_temporal(df, test_ratio=0.2)
   matrix, user_cats, item_cats = build_interaction_matrix(train_df)
   model = train_als_model(matrix)

   metrics = evaluate_precision_recall_at_k(model, matrix, test_df, user_cats, item_cats, k=10)
   print(f"precision@10={metrics['precision_at_k']:.3f} recall@10={metrics['recall_at_k']:.3f}")

   # BONUS pour le cold start (voir serve.py) : calcule et sauvegarde
   # aussi les items les plus populaires globalement
   popular_items = df.groupby('item_id')['interaction_value'].count().sort_values(ascending=False).head(50).index.tolist()

   joblib.dump({
       "model": model,
       "user_categories": user_cats,
       "item_categories": item_cats,
       "metrics": metrics,
       "popular_items_fallback": popular_items,
   }, "../models/reco_ecommerce.pkl")

3. if __name__ == "__main__": main()

# EXPORT DES METRIQUES POUR L'ADMIN DASHBOARD (optionnel mais recommande)
# Sauvegarde aussi metrics dans un fichier metrics.json a cote du .pkl,
# pour que backend/app/routers/admin.py puisse le lire simplement sans
# devoir charger tout le modele.

COMMANDE POUR TESTER
---------------------
cd ml/recommendation && python train.py
-> affiche les metriques, cree reco_ecommerce.pkl dans ml/models/
"""

# Ecris ton code ici.
