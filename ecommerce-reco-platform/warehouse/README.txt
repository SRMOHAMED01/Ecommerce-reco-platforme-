BUT DE CE DOSSIER
-------------------
Contient ecommerce.duckdb -- LE FICHIER CENTRAL du projet. Convergent ici :
- data_pipeline/ingestion/load_ecommerce_raw.py (ECRIT raw.*)
- data_pipeline/dbt_project/models/*.sql (LIT raw.*, ECRIT staging/intermediate/mart)
- ml/recommendation/train.py (LIT mart.fact_interactions)
- ml/forecasting/train.py (LIT intermediate.int_product_sales_daily)

Non versionne dans git -- genere en executant les scripts d'ingestion
puis `dbt run`.

VERIFICATION
-------------
python -c "import duckdb; print(duckdb.connect('warehouse/ecommerce.duckdb').sql('SHOW TABLES'))"
