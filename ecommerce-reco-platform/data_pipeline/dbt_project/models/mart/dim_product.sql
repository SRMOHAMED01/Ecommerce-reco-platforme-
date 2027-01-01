with sales as (
    select
        items.product_id,
        median(items.price)::decimal(12, 2) as typical_price,
        count(*) as units_sold
    from {{ ref('stg_order_items') }} as items
    join {{ ref('stg_orders') }} as orders using (order_id)
    group by items.product_id
)
select
    products.product_id,
    products.category_name,
    sales.typical_price,
    coalesce(sales.units_sold, 0) as units_sold
from {{ ref('stg_products') }} as products
left join sales using (product_id)
