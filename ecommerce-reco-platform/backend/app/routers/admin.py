from fastapi import APIRouter

from ..database import query

router = APIRouter()


@router.get("/summary")
def get_summary():
    return query(
        """select
            (select count(*) from analytics.dim_product) as products,
            (select count(*) from analytics.dim_customer) as customers,
            (select count(*) from analytics.fact_sales) as units_sold,
            (select max(date_day) from analytics.dim_date) as data_through,
            (select dataset from raw.build_metadata) as dataset"""
    )[0]
