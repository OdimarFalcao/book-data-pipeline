from __future__ import annotations

import os
from datetime import datetime, timezone

from extract import build_session, collect_book_urls, fetch_soup
from load import load_books
from transform import transform_book_page


def apply_optional_limit(book_urls: list[str]) -> list[str]:
    max_books = os.getenv("SCRAPER_MAX_BOOKS", "").strip()
    if not max_books:
        return book_urls

    return book_urls[: int(max_books)]


def main() -> None:
    source_url = os.getenv("BOOKS_BASE_URL", "https://books.toscrape.com/")
    scraped_at = datetime.now(timezone.utc)
    session = build_session()

    book_urls = collect_book_urls(source_url)
    limited_book_urls = apply_optional_limit(book_urls)
    records: list[dict[str, object]] = []

    for product_url in limited_book_urls:
        soup = fetch_soup(session, product_url)
        records.append(
            transform_book_page(
                soup=soup,
                product_url=product_url,
                source_url=source_url,
                scraped_at=scraped_at,
            )
        )

    loaded_records = load_books(records)
    print(
        "Books scraping finished successfully. "
        f"URLs found: {len(book_urls)}. "
        f"Rows loaded: {loaded_records}."
    )


if __name__ == "__main__":
    main()
