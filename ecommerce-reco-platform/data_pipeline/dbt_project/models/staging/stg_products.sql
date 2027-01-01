select product_id, coalesce(product_category_name, 'Uncategorized') as category_name
from {{ source('raw', 'products') }}
where product_id is not null
