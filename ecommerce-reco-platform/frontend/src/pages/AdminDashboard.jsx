/*
=====================================================================
FICHIER : AdminDashboard.jsx
=====================================================================
RELATION : appelle GET /api/admin/metrics (admin.py).

1. Affiche precision@10/recall@10 du modele de reco en KPI cards
2. Selecteur de produit (dropdown, alimente par GET /api/products) ->
   au choix, GET /api/forecast/{productId} -> DemandForecastChart.jsx
3. Affiche aussi le MAE/RMSE de chaque produit forecaste (liste ou tableau)
Cette page demontre la comprehension ML du projet, pas juste
l'utilisation d'une API -- explique la signification des metriques
(tooltip ou texte a cote de chaque chiffre).
*/

// Ecris ton code ici.
