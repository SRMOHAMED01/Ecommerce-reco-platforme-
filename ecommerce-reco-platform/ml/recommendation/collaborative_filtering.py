"""
=====================================================================
FICHIER : ml/recommendation/collaborative_filtering.py
ROLE    : Construction de la matrice user-item + entrainement ALS + evaluation
=====================================================================

RELATION : importe par train.py. Le modele produit est charge par serve.py.

CE QUE TU DOIS ECRIRE
------------------------
1. build_interaction_matrix(df: pd.DataFrame) -> tuple :
   - df a les colonnes [user_id, item_id, interaction_value]
   - user_cat = df['user_id'].astype('category')
   - item_cat = df['item_id'].astype('category')
   - from scipy.sparse import csr_matrix
   - matrix = csr_matrix((df['interaction_value'], (user_cat.cat.codes, item_cat.cat.codes)))
   - retourne (matrix, user_cat.cat.categories, item_cat.cat.categories)

2. train_als_model(matrix, factors=64, regularization=0.01, iterations=20) :
   - from implicit.als import AlternatingLeastSquares
   - model = AlternatingLeastSquares(factors=factors, regularization=regularization, iterations=iterations)
   - model.fit(matrix)
   - return model

3. split_train_test_temporal(df, test_ratio=0.2) -> tuple :
   - TRES IMPORTANT : trie par interaction_ts avant split, JAMAIS de
     split aleatoire sur une serie temporelle (fuite de donnees)
   - df_sorted = df.sort_values('interaction_ts')
   - split_idx = int(len(df_sorted) * (1 - test_ratio))
   - return df_sorted.iloc[:split_idx], df_sorted.iloc[split_idx:]

4. evaluate_precision_recall_at_k(model, train_matrix, test_df, user_categories, item_categories, k=10) -> dict :
   - pour chaque utilisateur du test PRESENT aussi dans le train
     (les nouveaux utilisateurs purs = probleme de cold start, a documenter)
   - genere le top-k recommande, compare aux items reellement interagis
   - retourne {"precision_at_k": ..., "recall_at_k": ...}

COMMANDE POUR TESTER
---------------------
Teste ces fonctions depuis un notebook ou un shell Python avant de les
figer dans train.py.
"""

# Ecris ton code ici.
