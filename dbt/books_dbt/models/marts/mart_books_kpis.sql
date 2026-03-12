select
    count(*) as total_books,
    round(avg(price), 2) as avg_price,
    min(price) as min_price,
    max(price) as max_price,
    sum(case when is_available then 1 else 0 end) as available_books,
    sum(case when not is_available then 1 else 0 end) as unavailable_books,
    max(scraped_at) as latest_scraped_at
from {{ ref('stg_books') }}
