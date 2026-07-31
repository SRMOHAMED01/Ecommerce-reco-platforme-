"""
=====================================================================
FICHIER : data_pipeline/ingestion/load_ecommerce_raw.py
ROLE    : Charge les 5 CSV Olist bruts dans le schema raw de DuckDB
=====================================================================

RELATION AVEC LES AUTRES FICHIERS
--------------------------------------
ECRIT dans warehouse/ecommerce.duckdb, schema "raw".
LU ensuite par tous les fichiers stg_*.sql sous
data_pipeline/dbt_project/models/staging/ via {{ source('raw', '...') }}.
APPELE par le DAG dags/ecommerce_etl_pipeline.py.

CE QUE TU DOIS ECRIRE
------------------------
1. Fonction load_csv_to_duckdb(csv_path: str, table_name: str, db_path: str) :
   - lit le CSV en pandas
   - duckdb.connect(db_path) puis :
     CREATE SCHEMA IF NOT EXISTS raw;
     CREATE OR REPLACE TABLE raw.{table_name} AS SELECT * FROM df

2. Bloc if __name__ == "__main__": avec le mapping :
   FILES = {
       "olist_orders_dataset.csv": "orders",
       "olist_order_items_dataset.csv": "order_items",
       "olist_products_dataset.csv": "products",
       "olist_customers_dataset.csv": "customers",
       "olist_order_reviews_dataset.csv": "reviews",
   }
   DB_PATH = "../../warehouse/ecommerce.duckdb"
   RAW_DIR = "../../data/raw"

COMMANDE POUR TESTER
---------------------
python data_pipeline/ingestion/load_ecommerce_raw.py
python -c "import duckdb; print(duckdb.connect('warehouse/ecommerce.duckdb').sql('SHOW TABLES'))"

ETAPE SUIVANTE
----------------
Une fois les 5 tables raw.* verifiees (comptages coherents avec les CSV),
passe a data_pipeline/dbt_project/models/staging/.
"""

# Ecris ton code ici.
