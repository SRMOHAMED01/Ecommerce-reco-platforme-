"""Interpretable category-affinity ranker with a catalog popularity fallback."""

RANK_PRODUCTS = """
with preferences as (
    select product.category_name, count(*) as purchases
    from analytics.fact_interactions as events
    join analytics.dim_product as product on events.item_id = product.product_id
    where events.user_id = ?
    group by product.category_name
)
select
    product.*,
    coalesce(preferences.purchases, 0) as category_purchases
from analytics.dim_product as product
left join preferences using (category_name)
where product.units_sold > 0
order by category_purchases desc, product.units_sold desc, product.product_id
limit ?
"""


def describe_recommendations(products: list[dict]) -> dict:
    cold_start = not any(product["category_purchases"] for product in products)
    return {
        "method": "popularity" if cold_start else "category_affinity",
        "is_cold_start": cold_start,
        "products": [
            {
                **product,
                "reason": "From a category you buy" if product["category_purchases"] else "Popular across the store",
            }
            for product in products
        ],
    }
