select
    order_id,
    order_item_id,
    product_id,
    try_cast(price as decimal(12, 2)) as price,
    try_cast(freight_value as decimal(12, 2)) as freight_value
from {{ source('raw', 'order_items') }}
where try_cast(price as decimal(12, 2)) > 0 and product_id is not null
