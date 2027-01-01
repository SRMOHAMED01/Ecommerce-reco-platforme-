Build ecommerce.duckdb from the project directory:
  python -m data_pipeline.build_warehouse --demo

For the Olist CSVs, omit --demo. Keep the pipeline and API pointed at the
same file if setting WAREHOUSE_PATH. Generated databases are ignored by Git.
