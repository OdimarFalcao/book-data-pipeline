from __future__ import annotations

from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup


DEFAULT_BASE_URL = "https://books.toscrape.com/"
REQUEST_TIMEOUT_SECONDS = 30


def build_session() -> requests.Session:
    session = requests.Session()
    session.headers.update(
        {
            "User-Agent": "books-data-pipeline/1.0",
            "Accept-Language": "en-US,en;q=0.9",
        }
    )
    return session


def fetch_soup(session: requests.Session, url: str) -> BeautifulSoup:
    response = session.get(url, timeout=REQUEST_TIMEOUT_SECONDS)
    response.raise_for_status()
    return BeautifulSoup(response.text, "html.parser")


def collect_book_urls(base_url: str = DEFAULT_BASE_URL) -> list[str]:
    session = build_session()
    next_page_url = urljoin(base_url, "catalogue/page-1.html")
    book_urls: list[str] = []

    while next_page_url:
        soup = fetch_soup(session, next_page_url)

        for link in soup.select("article.product_pod h3 a"):
            href = link.get("href")
            if not href:
                continue
            book_urls.append(urljoin(next_page_url, href))

        next_link = soup.select_one("li.next a")
        next_page_url = urljoin(next_page_url, next_link["href"]) if next_link else ""

    seen_urls: set[str] = set()
    deduplicated_urls: list[str] = []

    for url in book_urls:
        if url in seen_urls:
            continue
        seen_urls.add(url)
        deduplicated_urls.append(url)

    return deduplicated_urls
