"""
FICHIER : tests/test_forecasting.py

CE QUE TU DOIS ECRIRE
------------------------
1. test_build_lag_features_drops_insufficient_history() : DataFrame de
   5 jours -> verifie que le resultat est vide/reduit (dropna a bien agi)
2. test_evaluate_forecast_perfect_prediction() : y_true=y_pred -> mae=0, rmse=0
3. test_train_prophet_model_runs() : DataFrame minimal valide -> pas
   d'exception, forecast_prophet() retourne horizon_days lignes

COMMANDE : pytest tests/test_forecasting.py -v
"""

# Ecris tes tests ici.
