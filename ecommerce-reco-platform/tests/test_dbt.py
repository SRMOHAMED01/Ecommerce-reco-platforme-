"""
FICHIER : tests/test_dbt.py -- verifie que dbt tourne et que fact_interactions
est bien peuplee.

CE QUE TU DOIS ECRIRE
------------------------
1. test_dbt_run_succeeds() : subprocess.run(["dbt","run"], cwd="data_pipeline/dbt_project"), assert code==0
2. test_dbt_tests_pass() : idem avec ["dbt","test"]
3. test_fact_interactions_not_empty() : requete DuckDB directe apres dbt run,
   verifie que fact_interactions a des lignes et que user_id/item_id ne sont jamais nulls

COMMANDE : pytest tests/test_dbt.py -v
"""

# Ecris tes tests ici.
