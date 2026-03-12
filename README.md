# Books Data Pipeline

Projeto de portfólio de engenharia de dados baseado no site `Books to Scrape`.

## Fase atual

O repositório está na fase de fundação da V1 local. Nesta etapa, a base do ambiente foi preparada com:

- PostgreSQL para ingestão raw
- scraper em Python para coletar e carregar livros
- dbt para staging e marts iniciais
- Airflow com uma DAG base
- Streamlit para consumo das tabelas analíticas
- Docker Compose para subir tudo localmente

## Arquitetura

O fluxo definido para a V1 é:

1. o scraper coleta dados do site `Books to Scrape`
2. os dados são carregados na tabela `raw_books` do PostgreSQL
3. o dbt transforma a camada raw em modelos analíticos
4. o Airflow orquestra a execução do pipeline
5. o Streamlit consome os modelos analíticos

## Estrutura

- `scraper/`: coleta, transformação e carga no PostgreSQL
- `airflow/`: imagem do Airflow e DAGs
- `dbt/`: projeto dbt e perfil de conexão
- `streamlit/`: dashboard
- `sql/`: bootstrap do banco
- `docker-compose.yml`: orquestração local dos serviços

## Como começar

1. copie `.env.example` para `.env`
2. suba a infraestrutura com `docker compose up --build`
3. execute o scraper com `docker compose run --rm scraper`
4. execute o dbt com `docker compose run --rm dbt`
5. acesse:
   - Airflow em `http://localhost:8080`
   - Streamlit em `http://localhost:8501`
