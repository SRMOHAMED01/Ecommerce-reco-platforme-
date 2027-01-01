select
    order_id,
    customer_id,
    try_cast(order_purchase_timestamp as timestamp) as purchased_at
from {{ source('raw', 'orders') }}
where order_status = 'delivered'
  and try_cast(order_purchase_timestamp as timestamp) is not null
