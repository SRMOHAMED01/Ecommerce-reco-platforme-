select
    cast(orders.purchased_at as date) as sale_date,
    items.product_id,
    sum(items.price) as daily_revenue,
    count(*) as daily_units_sold
from {{ ref('stg_order_items') }} as items
join {{ ref('stg_orders') }} as orders using (order_id)
group by 1, 2
