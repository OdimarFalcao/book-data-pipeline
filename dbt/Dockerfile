FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

RUN apt-get update \
    && apt-get install -y --no-install-recommends gcc libpq-dev \
    && rm -rf /var/lib/apt/lists/*

RUN pip install --no-cache-dir dbt-postgres==1.8.2 psycopg2-binary==2.9.9

COPY books_dbt ./dbt/books_dbt
COPY profiles.yml ./dbt/profiles.yml

CMD ["dbt", "debug", "--project-dir", "/app/dbt/books_dbt", "--profiles-dir", "/app/dbt"]
