select
    customers.customer_unique_id as user_id,
    items.product_id as item_id,
    orders.purchased_at as interaction_ts
from {{ ref('stg_order_items') }} as items
join {{ ref('stg_orders') }} as orders using (order_id)
join {{ ref('stg_customers') }} as customers using (customer_id)
