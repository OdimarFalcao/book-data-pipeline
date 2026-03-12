select
    rating_stars,
    count(*) as total_books,
    round(avg(price), 2) as avg_price
from {{ ref('stg_books') }}
group by 1
order by rating_stars
