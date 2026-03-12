from __future__ import annotations

import os

from sqlalchemy import create_engine, text


def build_database_url() -> str:
    postgres_user = os.getenv("POSTGRES_USER", "books_user")
    postgres_password = os.getenv("POSTGRES_PASSWORD", "books_password")
    postgres_host = os.getenv("POSTGRES_HOST", "postgres")
    postgres_port = os.getenv("POSTGRES_PORT", "5432")
    postgres_db = os.getenv("POSTGRES_DB", "books")

    return (
        f"postgresql+psycopg2://{postgres_user}:{postgres_password}"
        f"@{postgres_host}:{postgres_port}/{postgres_db}"
    )


def load_books(records: list[dict[str, object]]) -> int:
    if not records:
        return 0

    engine = create_engine(build_database_url())
    upsert_statement = text(
        """
        INSERT INTO raw_books (
            title,
            price,
            availability_text,
            is_available,
            rating_stars,
            category,
            description,
            product_url,
            source_url,
            scraped_at
        )
        VALUES (
            :title,
            :price,
            :availability_text,
            :is_available,
            :rating_stars,
            :category,
            :description,
            :product_url,
            :source_url,
            :scraped_at
        )
        ON CONFLICT (product_url) DO UPDATE SET
            title = EXCLUDED.title,
            price = EXCLUDED.price,
            availability_text = EXCLUDED.availability_text,
            is_available = EXCLUDED.is_available,
            rating_stars = EXCLUDED.rating_stars,
            category = EXCLUDED.category,
            description = EXCLUDED.description,
            source_url = EXCLUDED.source_url,
            scraped_at = EXCLUDED.scraped_at,
            updated_at = CURRENT_TIMESTAMP
        """
    )

    with engine.begin() as connection:
        connection.execute(upsert_statement, records)

    return len(records)
