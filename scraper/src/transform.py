from __future__ import annotations

from datetime import datetime
from decimal import Decimal

from bs4 import BeautifulSoup


RATING_BY_LABEL = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5,
}


def parse_price(price_text: str) -> Decimal:
    normalized = "".join(char for char in price_text if char.isdigit() or char == ".")
    if not normalized:
        raise ValueError(f"Could not parse price from value: {price_text!r}")
    return Decimal(normalized)


def parse_availability(availability_text: str) -> tuple[bool, str]:
    normalized = " ".join(availability_text.split())
    return ("In stock" in normalized), normalized


def parse_rating_stars(soup: BeautifulSoup) -> int:
    rating_element = soup.select_one(".star-rating")
    if rating_element is None:
        raise ValueError("Rating element not found.")

    for class_name in rating_element.get("class", []):
        if class_name in RATING_BY_LABEL:
            return RATING_BY_LABEL[class_name]

    raise ValueError("Could not parse book rating.")


def parse_category(soup: BeautifulSoup) -> str:
    breadcrumb_items = soup.select("ul.breadcrumb li")
    if len(breadcrumb_items) < 3:
        return "Unknown"
    return breadcrumb_items[-2].get_text(strip=True)


def parse_description(soup: BeautifulSoup) -> str | None:
    description_header = soup.select_one("#product_description")
    if description_header is None:
        return None

    description_paragraph = description_header.find_next_sibling("p")
    if description_paragraph is None:
        return None

    return description_paragraph.get_text(" ", strip=True)


def transform_book_page(
    soup: BeautifulSoup,
    product_url: str,
    source_url: str,
    scraped_at: datetime,
) -> dict[str, object]:
    title_element = soup.select_one(".product_main h1")
    price_element = soup.select_one(".price_color")
    availability_element = soup.select_one(".availability")

    if title_element is None or price_element is None or availability_element is None:
        raise ValueError(f"Book page is missing required fields: {product_url}")

    is_available, availability_text = parse_availability(
        availability_element.get_text(" ", strip=True)
    )

    return {
        "title": title_element.get_text(strip=True),
        "price": parse_price(price_element.get_text(strip=True)),
        "availability_text": availability_text,
        "is_available": is_available,
        "rating_stars": parse_rating_stars(soup),
        "category": parse_category(soup),
        "description": parse_description(soup),
        "product_url": product_url,
        "source_url": source_url,
        "scraped_at": scraped_at,
    }
