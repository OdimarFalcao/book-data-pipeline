select
    category,
    count(*) as total_books,
    round(avg(price), 2) as avg_price,
    sum(case when is_available then 1 else 0 end) as available_books,
    sum(case when not is_available then 1 else 0 end) as unavailable_books
from {{ ref('stg_books') }}
group by 1
order by total_books desc, category
