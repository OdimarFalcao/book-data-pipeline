from __future__ import annotations

import os

import pandas as pd
import streamlit as st
from sqlalchemy import create_engine, inspect, text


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


def table_exists(engine, table_name: str, schema: str) -> bool:
    return inspect(engine).has_table(table_name, schema=schema)


def read_dataframe(engine, query: str) -> pd.DataFrame:
    with engine.connect() as connection:
        return pd.read_sql(text(query), connection)


def render_empty_state() -> None:
    st.warning(
        "As tabelas analiticas ainda nao existem. "
        "Execute o scraper e depois o dbt para popular o dashboard."
    )


def format_currency(value: object) -> str:
    if value is None or pd.isna(value):
        return "GBP 0.00"
    return f"GBP {float(value):.2f}"


def main() -> None:
    st.set_page_config(page_title="Books Pipeline", layout="wide")
    st.title("Books Pipeline Dashboard")
    st.caption("Camada de consumo da V1 local do projeto de engenharia de dados.")

    engine = create_engine(build_database_url())

    try:
        kpi_table_exists = table_exists(engine, "mart_books_kpis", "analytics")
        category_table_exists = table_exists(engine, "mart_books_by_category", "analytics")
        rating_table_exists = table_exists(engine, "mart_books_by_rating", "analytics")
    except Exception as exc:
        st.error(f"Nao foi possivel conectar ao PostgreSQL: {exc}")
        return

    if not all([kpi_table_exists, category_table_exists, rating_table_exists]):
        render_empty_state()
        return

    kpis = read_dataframe(engine, "SELECT * FROM analytics.mart_books_kpis")
    books_by_category = read_dataframe(
        engine,
        """
        SELECT category, total_books, avg_price, available_books
        FROM analytics.mart_books_by_category
        ORDER BY total_books DESC, category
        """,
    )
    books_by_rating = read_dataframe(
        engine,
        """
        SELECT rating_stars, total_books, avg_price
        FROM analytics.mart_books_by_rating
        ORDER BY rating_stars
        """,
    )

    if kpis.empty:
        render_empty_state()
        return

    first_row = kpis.iloc[0]
    if int(first_row["total_books"]) == 0:
        st.info("Os modelos analiticos existem, mas ainda nao ha livros carregados.")
        return

    metric_total, metric_average, metric_min, metric_max = st.columns(4)

    metric_total.metric("Total de livros", int(first_row["total_books"]))
    metric_average.metric("Preco medio", format_currency(first_row["avg_price"]))
    metric_min.metric("Preco minimo", format_currency(first_row["min_price"]))
    metric_max.metric("Preco maximo", format_currency(first_row["max_price"]))

    st.write(f"Ultima coleta registrada: {first_row['latest_scraped_at']}")

    chart_left, chart_right = st.columns(2)

    with chart_left:
        st.subheader("Livros por categoria")
        st.bar_chart(books_by_category.set_index("category")["total_books"])
        st.dataframe(books_by_category, use_container_width=True)

    with chart_right:
        st.subheader("Distribuicao por estrelas")
        st.bar_chart(books_by_rating.set_index("rating_stars")["total_books"])
        st.dataframe(books_by_rating, use_container_width=True)


if __name__ == "__main__":
    main()
