select customer_id, customer_unique_id, customer_city, customer_state
from {{ source('raw', 'customers') }}
where customer_id is not null and customer_unique_id is not null
