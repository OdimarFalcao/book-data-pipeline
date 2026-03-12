with ranked_books as (
    select
        *,
        row_number() over (
            partition by product_url
            order by scraped_at desc
        ) as row_priority
    from {{ ref('stg_books') }}
)

select
    book_id,
    title,
    category,
    rating_stars,
    description,
    product_url,
    source_url,
    scraped_at
from ranked_books
where row_priority = 1
