select
    customer_unique_id as user_id,
    arg_max(customer_city, customer_id) as representative_city,
    arg_max(customer_state, customer_id) as representative_state
from {{ ref('stg_customers') }}
group by 1
