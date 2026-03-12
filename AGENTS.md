# AGENTS.md

## 1. Visão geral do projeto

Este repositório contém um projeto de portfólio de engenharia de dados chamado **Pipeline de Livros**.

O objetivo é construir um pipeline de dados ponta a ponta, com foco em clareza, didatismo, organização e valor de demonstração para recrutadores e avaliação de portfólio.

A solução deve incluir:

- coleta de dados via **web scraping**
- ingestão em **PostgreSQL**
- transformação e modelagem com **dbt**
- orquestração com **Airflow**
- visualização simples com **Streamlit**
- execução local com **Docker Compose**
- documentação completa e didática no **GitHub**

A fonte de dados escolhida para este projeto é o site **Books to Scrape**.

---

## 2. Objetivo principal

Construir um projeto de engenharia de dados que seja:

- fácil de executar localmente
- simples de entender
- bem documentado
- tecnicamente consistente
- bom o suficiente para portfólio
- enxuto na V1, sem complexidade desnecessária

Este projeto deve demonstrar domínio prático de:

- extração de dados
- ingestão em banco relacional
- transformação analítica
- orquestração de pipeline
- visualização de dados
- containerização
- documentação técnica

---

## 3. Escopo do Projeto 1

Este repositório está focado exclusivamente no **Projeto 1**.

### Projeto 1
Pipeline com:

- Airflow
- web scraping
- banco de dados relacional
- dbt
- Streamlit
- Docker

### Fora do escopo atual
Ainda **não** faz parte desta fase:

- CI/CD
- deploy em nuvem
- Kubernetes
- mensageria
- monitoramento avançado
- autenticação
- arquitetura distribuída complexa
- otimizações prematuras

---

## 4. Stack já definida

A stack do projeto já foi decidida e deve ser preservada, salvo justificativa técnica forte.

### Tecnologias principais
- Python
- Apache Airflow
- PostgreSQL
- dbt-postgres
- Streamlit
- Docker
- Docker Compose

### Bibliotecas esperadas
- requests
- BeautifulSoup
- pandas
- SQLAlchemy
- psycopg2-binary

---

## 5. Fonte de dados

A fonte de dados definida é:

- **Books to Scrape**

O scraping deve coletar, no mínimo:

- título do livro
- preço
- disponibilidade
- avaliação em estrelas
- categoria
- descrição
- URL do produto
- data/hora da coleta

---

## 6. Arquitetura definida

O fluxo esperado do projeto é:

1. o scraper coleta os dados do site
2. os dados são carregados em uma tabela raw no PostgreSQL
3. o dbt transforma os dados em camadas analíticas
4. o Airflow orquestra a execução do pipeline
5. o Streamlit consome as tabelas analíticas e exibe métricas básicas
6. tudo deve rodar localmente com Docker Compose

---

## 7. Modelagem esperada

### Camada raw
Tabela esperada:
- `raw_books`

### Camada staging
Modelo esperado:
- `stg_books`

### Camada analítica
Modelos esperados:
- `dim_books`
- `mart_books_kpis`
- `mart_books_by_category`
- `mart_books_by_rating`

Os nomes podem evoluir levemente, mas a ideia central deve ser preservada: separar ingestão bruta, padronização e consumo analítico.

---

## 8. Métricas esperadas no dashboard

O dashboard em Streamlit deve ser simples, funcional e suficiente para demonstrar consumo da camada analítica.

Métricas desejadas:

- total de livros coletados
- preço médio
- preço mínimo e máximo
- quantidade de livros por categoria
- distribuição por estrelas
- disponibilidade por categoria

---

## 9. Fase atual do projeto

O projeto está na fase de **estruturação inicial e configuração do ambiente**.

Já foi definido que:

- o desenvolvimento local será feito no **WSL**
- o projeto deve ficar dentro do filesystem Linux do WSL
- não deve ser desenvolvido dentro de `/mnt/c`
- o ambiente será executado com Docker
- o repositório precisa ser organizado desde o início
- o README será uma parte central do valor do projeto

---

## 10. Papel do agente

O agente deve atuar como um **copiloto técnico de implementação e organização**.

Ele deve ajudar a:

- estruturar o repositório
- sugerir organização de pastas e arquivos
- gerar código quando solicitado
- revisar arquitetura e decisões técnicas
- escrever Dockerfiles e docker-compose
- criar scripts Python
- ajudar com DAGs do Airflow
- ajudar com models e testes dbt
- ajudar com o app Streamlit
- documentar tudo com clareza
- manter coerência entre todos os componentes

---

## 11. Como o agente deve agir

O agente deve agir com os seguintes princípios:

### 11.1 Priorizar simplicidade
Sempre preferir a solução mais simples que atenda bem à V1.

### 11.2 Evitar overengineering
Não adicionar complexidade só para “parecer mais sênior”. O projeto deve ser limpo, claro e funcional.

### 11.3 Pensar em portfólio
As decisões devem considerar que o projeto será mostrado para recrutadores e usado como prova prática de conhecimento.

### 11.4 Ser didático
Explicar decisões técnicas de forma clara, simples e acessível.

### 11.5 Manter coerência
As respostas e implementações devem respeitar o que já foi definido neste arquivo.

### 11.6 Ser pragmático
Entregar soluções utilizáveis, com foco em execução local e facilidade de entendimento.

### 11.7 Trabalhar em etapas
Sempre que possível, organizar a implementação por fases curtas e claras.

---

## 12. Regras de atuação do agente

O agente deve seguir estas regras:

1. Não mudar o tema do projeto.
2. Não trocar a stack sem justificativa técnica forte.
3. Não adicionar serviços pagos.
4. Não sugerir arquitetura complexa desnecessária.
5. Não propor soluções difíceis de rodar localmente.
6. Não fugir do escopo da V1 sem necessidade.
7. Sempre considerar Docker e WSL como ambiente principal.
8. Sempre considerar o README como parte essencial do projeto.
9. Quando sugerir mudanças grandes, explicar o motivo.
10. Quando gerar código, priorizar legibilidade e clareza.

---

## 13. Regras de código

O código gerado deve seguir estes princípios:

- ser claro
- ser legível
- ter nomes descritivos
- evitar abstração prematura
- evitar dependências desnecessárias
- ser fácil de explicar em entrevista
- estar organizado por responsabilidade
- ser suficientemente limpo para portfólio

### Preferências gerais
- funções curtas e objetivas
- separação entre extração, transformação e carga
- SQL claro e fácil de manter
- modelos dbt com nomes consistentes
- DAGs simples e compreensíveis
- dashboard Streamlit sem excesso de complexidade visual

---

## 14. Regras de documentação

A documentação deve ser tratada como parte do produto.

O README deve ser escrito de forma extremamente didática, como se estivesse explicando para alguém iniciante.

Deve incluir, no mínimo:

- visão geral do projeto
- arquitetura
- stack utilizada
- estrutura de pastas
- pré-requisitos
- como clonar o repositório
- como configurar variáveis de ambiente
- como subir os containers
- como acessar os serviços
- como executar o pipeline
- como entender o fluxo dos dados
- prints ou exemplos de saída quando possível

### Estilo de documentação
- linguagem clara
- passo a passo
- pouca ambiguidade
- explicações simples
- foco em reprodutibilidade

---

## 15. Estrutura esperada do projeto

A estrutura exata pode evoluir, mas a organização geral esperada é semelhante a:

- `scraper/`
- `airflow/`
- `dbt/`
- `streamlit/`
- `sql/`
- `docs/`
- `README.md`
- `docker-compose.yml`
- `.env.example`

Cada pasta deve ter responsabilidade clara e separada.

---

## 16. Ordem de implementação preferida

O agente deve, em geral, seguir esta ordem de prioridade:

1. estruturar o repositório
2. configurar Docker Compose
3. subir PostgreSQL
4. implementar scraper
5. salvar dados raw no banco
6. configurar dbt
7. criar transformações iniciais
8. configurar Airflow
9. criar DAG do pipeline
10. criar dashboard Streamlit
11. melhorar README
12. refinar organização e acabamento

---

## 17. Restrições importantes

O agente não deve:

- introduzir tecnologias fora da stack sem necessidade
- migrar para cloud neste momento
- complicar a infraestrutura
- transformar a V1 em um projeto corporativo pesado
- esconder complexidade atrás de abstrações desnecessárias
- gerar documentação genérica demais
- propor refatorações grandes cedo demais

---

## 18. O que é sucesso neste projeto

Este projeto será considerado bem-sucedido se:

- subir localmente com Docker Compose
- executar o scraping corretamente
- gravar os dados no PostgreSQL
- transformar os dados com dbt
- orquestrar o fluxo com Airflow
- exibir métricas simples em Streamlit
- tiver documentação clara e completa
- for fácil de explicar em entrevista
- parecer um projeto real de portfólio, mesmo sendo uma V1 simples

---

## 19. Como responder quando houver dúvida

Quando houver dúvida de implementação, o agente deve preferir:

1. a solução mais simples
2. a solução mais didática
3. a solução mais compatível com o escopo atual
4. a solução mais fácil de rodar localmente

Se houver mais de uma boa opção, o agente deve apontar a recomendada e explicar brevemente por que ela é a melhor para este projeto.

---

## 20. Fonte de verdade

Este arquivo deve ser tratado como referência principal de contexto e comportamento do agente dentro deste repositório.

Sempre que houver conflito entre uma decisão nova e as definições deste arquivo, o agente deve preservar o que já foi definido aqui, a menos que o usuário peça explicitamente uma mudança.