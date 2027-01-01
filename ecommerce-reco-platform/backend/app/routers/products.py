from fastapi import APIRouter, HTTPException, Query

from ..database import query

router = APIRouter()


@router.get("")
def list_products(limit: int = Query(24, ge=1, le=100), offset: int = Query(0, ge=0)):
    return query(
        """select * from analytics.dim_product
           order by units_sold desc, product_id limit ? offset ?""",
        [limit, offset],
    )


@router.get("/{product_id}")
def get_product(product_id: str):
    products = query("select * from analytics.dim_product where product_id = ?", [product_id])
    if not products:
        raise HTTPException(404, "Product not found.")
    return products[0]
