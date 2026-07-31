"""
=====================================================================
FICHIER : data_pipeline/dags/ecommerce_etl_pipeline.py
ROLE    : DAG Airflow qui orchestre ingestion + transformation dbt
=====================================================================

RELATION : appelle load_ecommerce_raw.py puis lance `dbt run`/`dbt test`
sur data_pipeline/dbt_project/. N'ecrit AUCUNE logique metier lui-meme.

CE QUE TU DOIS ECRIRE
------------------------
from airflow.decorators import dag, task
from airflow.operators.bash import BashOperator
from datetime import datetime
from data_pipeline.ingestion.load_ecommerce_raw import main as load_raw

@dag(
    dag_id="ecommerce_etl_pipeline",
    schedule=None,   # dataset Kaggle statique -- declenchement manuel/CI,
                      # pas un vrai flux temps reel
    start_date=datetime(2026, 1, 1),
    catchup=False,
)
def ecommerce_etl_pipeline():

    @task
    def ingest():
        load_raw()

    run_dbt = BashOperator(
        task_id="dbt_run",
        bash_command="cd /path/vers/dbt_project && dbt run",
    )
    test_dbt = BashOperator(
        task_id="dbt_test",
        bash_command="cd /path/vers/dbt_project && dbt test",
    )

    ingest() >> run_dbt >> test_dbt

ecommerce_etl_pipeline()

COMMANDE POUR TESTER
---------------------
Une fois visible dans l'UI Airflow (localhost:8080), Trigger DAG manuel.
"""

# Ecris ton code ici.
