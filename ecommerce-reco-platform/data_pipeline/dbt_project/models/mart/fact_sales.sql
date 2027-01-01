select
    items.order_id,
    items.order_item_id,
    customers.customer_unique_id as user_id,
    items.product_id,
    orders.purchased_at::date as date_day,
    items.price,
    items.freight_value
from {{ ref('stg_order_items') }} as items
join {{ ref('stg_orders') }} as orders using (order_id)
left join {{ ref('stg_customers') }} as customers using (customer_id)
