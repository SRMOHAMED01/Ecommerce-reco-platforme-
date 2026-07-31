"""
=====================================================================
FICHIER : backend/app/database.py
ROLE    : Connexion DuckDB en LECTURE SEULE, partagee par tous les routers
=====================================================================

RELATION : LIT warehouse/ecommerce.duckdb (le meme fichier que dbt et
ml/*/train.py utilisent). Ce backend n'ecrit JAMAIS dans DuckDB --
seuls ingestion/*.py et dbt ecrivent.

CE QUE TU DOIS ECRIRE
------------------------
import duckdb

DB_PATH = "../warehouse/ecommerce.duckdb"

def query(sql: str, params: list = None) -> list[dict]:
    con = duckdb.connect(DB_PATH, read_only=True)
    try:
        result = con.execute(sql, params or [])
        return result.fetch_df().to_dict(orient="records")
    finally:
        con.close()

UTILISATION DANS LES ROUTERS
--------------------------------
from app.database import query
rows = query("SELECT * FROM dim_product WHERE product_id = ?", [product_id])
"""

# Ecris ton code ici.
