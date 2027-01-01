select
    cast(calendar.day as date) as date_day,
    extract(year from calendar.day) as year,
    extract(month from calendar.day) as month,
    extract(isodow from calendar.day) as day_of_week
from (
    select min(purchased_at)::date as first_day, max(purchased_at)::date as last_day
    from {{ ref('stg_orders') }}
) as bounds
cross join lateral generate_series(bounds.first_day, bounds.last_day, interval 1 day) as calendar(day)
