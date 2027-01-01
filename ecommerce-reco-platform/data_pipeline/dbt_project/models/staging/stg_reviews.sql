select order_id, try_cast(review_score as integer) as review_score
from {{ source('raw', 'reviews') }}
where try_cast(review_score as integer) between 1 and 5
