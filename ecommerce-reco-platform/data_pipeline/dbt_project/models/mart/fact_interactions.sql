select user_id, item_id, interaction_ts
from {{ ref('int_user_item_interactions') }}
