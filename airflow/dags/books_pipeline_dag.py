from datetime import datetime

from airflow import DAG
from airflow.operators.empty import EmptyOperator


with DAG(
    dag_id="books_pipeline",
    description="DAG base do pipeline de livros para a V1 local.",
    start_date=datetime(2024, 1, 1),
    schedule="@daily",
    catchup=False,
    tags=["books", "portfolio"],
) as dag:
    start = EmptyOperator(task_id="start")
    scrape_books = EmptyOperator(task_id="scrape_books")
    load_raw_books = EmptyOperator(task_id="load_raw_books")
    run_dbt_models = EmptyOperator(task_id="run_dbt_models")
    refresh_dashboard = EmptyOperator(task_id="refresh_dashboard")
    end = EmptyOperator(task_id="end")

    start >> scrape_books >> load_raw_books >> run_dbt_models >> refresh_dashboard >> end
