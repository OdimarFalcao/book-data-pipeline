CREATE TABLE IF NOT EXISTS raw_books (
    book_id BIGSERIAL PRIMARY KEY,
    title TEXT NOT NULL,
    price NUMERIC(10, 2) NOT NULL,
    availability_text TEXT NOT NULL,
    is_available BOOLEAN NOT NULL,
    rating_stars SMALLINT NOT NULL CHECK (rating_stars BETWEEN 1 AND 5),
    category TEXT NOT NULL,
    description TEXT,
    product_url TEXT NOT NULL UNIQUE,
    source_url TEXT NOT NULL,
    scraped_at TIMESTAMPTZ NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_raw_books_category
    ON raw_books (category);

CREATE INDEX IF NOT EXISTS idx_raw_books_rating
    ON raw_books (rating_stars);
