"""
FICHIER : tests/test_recommendation.py

CE QUE TU DOIS ECRIRE
------------------------
1. test_build_interaction_matrix_shape() : DataFrame fictif -> verifie
   les dimensions de la matrice retournee par build_interaction_matrix()
2. test_split_train_test_temporal_no_leakage() : verifie max(train.ts) <= min(test.ts)
3. test_get_recommendations_cold_start() : mock un bundle, user_id absent
   des categories -> verifie que get_recommendations() retourne le
   fallback (is_cold_start=True), pas une exception
4. test_get_recommendations_known_user() : verifie que la longueur de la
   liste retournee correspond a n

COMMANDE : pytest tests/test_recommendation.py -v
"""

# Ecris tes tests ici.
