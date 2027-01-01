import duckdb
import pytest

from data_pipeline.build_warehouse import build_warehouse


def test_mart_grains_and_metadata(demo_warehouse):
    with duckdb.connect(str(demo_warehouse), read_only=True) as connection:
        assert connection.execute("select dataset from raw.build_metadata").fetchone() == ("demo",)
        total, distinct_lines = connection.execute(
            "select count(*), count(distinct (order_id, order_item_id)) from analytics.fact_sales"
        ).fetchone()
        assert total == distinct_lines > 0
        assert connection.execute("select sum(daily_units_sold) from analytics.int_product_sales_daily").fetchone() == (total,)


def test_missing_csv_keeps_previously_published_warehouse(demo_warehouse, tmp_path):
    with pytest.raises(FileNotFoundError, match="Missing Olist CSVs"):
        build_warehouse(demo_warehouse, tmp_path)
    with duckdb.connect(str(demo_warehouse), read_only=True) as connection:
        assert connection.execute("select count(*) from analytics.dim_product").fetchone() == (9,)
