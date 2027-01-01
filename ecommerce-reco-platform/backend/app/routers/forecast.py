from fastapi import APIRouter, HTTPException, Query

from ml.forecasting.demand_forecast import forecast_units

from ..database import query
from .products import get_product

router = APIRouter()


@router.get("/{product_id}")
def get_forecast(product_id: str, horizon_days: int = Query(14, ge=1, le=28)):
    product = get_product(product_id)
    rows = query(
        """with bounds as (
               select max(date_day) as as_of from analytics.dim_date
           )
           select bounds.as_of, sales.sale_date, sales.daily_units_sold
           from bounds
           left join analytics.int_product_sales_daily as sales on sales.product_id = ?
           order by sales.sale_date""",
        [product_id],
    )
    first_sale = rows[0]["sale_date"]
    if first_sale is None:
        raise HTTPException(422, "This product needs at least 42 calendar days of sales history.")
    sales = {row["sale_date"]: row["daily_units_sold"] for row in rows}
    forecast = forecast_units(sales, first_sale, rows[0]["as_of"], horizon_days)
    if forecast is None:
        raise HTTPException(422, "This product needs at least 42 calendar days of sales history.")
    return {"product": product, **forecast}
