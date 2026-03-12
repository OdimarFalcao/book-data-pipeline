select
    book_id,
    title,
    cast(price as numeric(10, 2)) as price,
    availability_text,
    is_available,
    rating_stars,
    category,
    nullif(description, '') as description,
    product_url,
    source_url,
    scraped_at,
    created_at,
    updated_at
from public.raw_books
