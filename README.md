# Netflix Analytics
### Streaming Content Analytics Data Platform

![Python](https://img.shields.io/badge/Python-3.13-blue?logo=python)
![Pandas](https://img.shields.io/badge/Pandas-Data_Processing-150458?logo=pandas)
![TMDB API](https://img.shields.io/badge/API-TMDB-01B4E4?logo=themoviedatabase)
![Status](https://img.shields.io/badge/Project-In_Development-orange)
![License](https://img.shields.io/badge/License-MIT-green)

## Sobre o projeto

O **Netflix Analytics** é um projeto de engenharia de dados desenvolvido com o objetivo de construir uma plataforma de análise de conteúdo e comportamento de consumo em serviços de streaming.

A proposta é desenvolver um pipeline de dados inspirado em cenários reais de mercado, trabalhando com ingestão de APIs, armazenamento, transformação, validação de qualidade e construção de bases analíticas.

O projeto utiliza dados públicos de catálogo do **The Movie Database (TMDB)** como fonte de metadados de filmes e séries.

A arquitetura está sendo desenvolvida gradualmente, seguindo boas práticas de engenharia de dados, organização de código, rastreabilidade e versionamento.

## Objetivos

- Construir um pipeline de dados utilizando uma API real.
- Desenvolver processos de ingestão e transformação de dados.
- Implementar uma arquitetura baseada em camadas Raw, Bronze, Silver e Gold.
- Aplicar validações de qualidade e consistência dos dados.
- Trabalhar com Python, Pandas e SQL em cenários de engenharia de dados.
- Evoluir para uma plataforma analítica com indicadores e dashboards.
- Desenvolver um projeto de portfólio com arquitetura próxima de cenários profissionais.

## Arquitetura do projeto

```mermaid
flowchart TD
    A[TMDB API] --> B[Ingestion Pipeline]
    B --> C[Raw Layer - JSON]
    C --> D[Bronze Layer - Parquet]
    D --> E[Data Quality Validation]
    D --> F[Silver Layer - Planned]
    F --> G[Gold Layer - Planned]
    G --> H[SQL Analytics]
    H --> I[Power BI Dashboard - Planned]
```

### Camadas de dados

| Camada | Responsabilidade | Status |
|---|---|---|
| Raw | Armazenar respostas originais da API em JSON | Implementada |
| Bronze | Estruturar os dados em arquivos Parquet | Implementada |
| Quality | Validar estrutura, identificadores e rastreabilidade | Em desenvolvimento |
| Silver | Limpeza, padronização e tratamento dos dados | Planejada |
| Gold | Construção de tabelas analíticas e indicadores | Planejada |

## Tecnologias utilizadas

| Tecnologia | Aplicação |
|---|---|
| Python | Desenvolvimento do pipeline |
| Pandas | Manipulação e transformação de dados |
| Requests | Consumo de API REST |
| TMDB API | Fonte de metadados de filmes e séries |
| JSON | Armazenamento dos dados brutos |
| Parquet | Armazenamento estruturado na camada Bronze |
| PyArrow | Suporte à leitura e gravação de Parquet |
| Git e GitHub | Versionamento e documentação |

## Pipeline implementado

### 1. Ingestão de dados

O pipeline consome a API do TMDB utilizando os endpoints:

- `discover/movie`
- `discover/tv`

A ingestão realiza paginação das respostas e armazena os dados retornados em arquivos JSON.

Cada execução possui um identificador próprio, permitindo organizar os arquivos por execução e preservar o histórico das extrações.

Funcionalidades implementadas:

- Consumo de API REST.
- Autenticação por token.
- Paginação.
- Armazenamento das respostas originais.
- Organização por tipo de conteúdo e execução.
- Manifesto de ingestão.
- Logging do processo.

### 2. Transformação Raw → Bronze

Os arquivos JSON são processados utilizando Python e Pandas.

Durante a transformação, os dados são organizados em DataFrames e enriquecidos com metadados de rastreabilidade.

Os resultados são armazenados em arquivos Parquet, organizados por tipo de conteúdo e execução.

Metadados adicionados:

- `content_type`
- `source`
- `ingestion_run_id`
- `source_file`

### 3. Validação de qualidade

Foi desenvolvido um módulo de validação para verificar a integridade e consistência dos catálogos Bronze.

Validações implementadas:

- Existência de registros.
- Presença de colunas obrigatórias.
- Identificadores nulos.
- Identificadores duplicados dentro do catálogo.
- Consistência do tipo de conteúdo.
- Integridade dos metadados de rastreabilidade.

O processo gera resultados de validação para apoiar a investigação de inconsistências antes das próximas etapas do pipeline.

## Estrutura do projeto

```text
netflix-analytics/
│
├── data/
│   ├── raw/
│   │   └── tmdb/
│   ├── bronze/
│   │   └── tmdb/
│   ├── silver/
│   ├── gold/
│   └── quality/
│
├── docs/
│   ├── architecture/
│   ├── data_sources/
│   │   └── tmdb.md
│   └── business/
│
├── src/
│   ├── ingestion/
│   │   ├── ingest_tmdb_catalog.py
│   │   └── test_tmdb_connection.py
│   │
│   ├── transformation/
│   │   └── transform_tmdb_bronze.py
│   │
│   ├── quality/
│   │   └── validate_tmdb_bronze.py
│   │
│   ├── storage/
│   └── common/
│
├── notebooks/
├── tests/
├── dbt/
├── orchestration/
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Como executar

### Pré-requisitos

- Python 3.13 ou compatível com as dependências do projeto.
- Git.
- Token de acesso à API do TMDB.

### 1. Clonar o repositório

```bash
git clone https://github.com/danielsantosoliveira800-hue/netflix-analytics.git
```

```bash
cd netflix-analytics
```

### 2. Criar ambiente virtual

```bash
python -m venv .venv
```

No Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Instalar dependências

```bash
pip install -r requirements.txt
```

### 4. Configurar variáveis de ambiente

Crie um arquivo `.env` na raiz do projeto, utilizando o `.env.example` como referência.

Configure seu token:

```env
TMDB_TOKEN=seu_token_aqui
```

Não compartilhe seu token nem versione o arquivo `.env`.

### 5. Executar a ingestão

```bash
python src/ingestion/ingest_tmdb_catalog.py
```

### 6. Executar a transformação Bronze

```bash
python src/transformation/transform_tmdb_bronze.py
```

### 7. Executar as validações de qualidade

```bash
python src/quality/validate_tmdb_bronze.py
```

## Próximas etapas

- [x] Estrutura inicial do projeto.
- [x] Integração com a API do TMDB.
- [x] Ingestão de filmes e séries.
- [x] Armazenamento da camada Raw em JSON.
- [x] Transformação Raw → Bronze.
- [x] Armazenamento Bronze em Parquet.
- [x] Metadados de rastreabilidade.
- [x] Implementação inicial das validações de qualidade.
- [ ] Investigar e tratar duplicidades nos catálogos.
- [ ] Implementar transformação Bronze → Silver.
- [ ] Implementar tratamento de dados nulos e padronização.
- [ ] Construir camada Gold com indicadores analíticos.
- [ ] Integrar SQL e banco de dados analítico.
- [ ] Desenvolver análises exploratórias e indicadores.
- [ ] Construir dashboards no Power BI.
- [ ] Implementar testes automatizados.
- [ ] Evoluir para orquestração de pipelines.
- [ ] Adicionar Docker e automação de execução.

## Fonte de dados

**The Movie Database (TMDB)**

O projeto utiliza a API do TMDB para obtenção de metadados públicos de filmes e séries.

Documentação oficial:

https://developer.themoviedb.org/docs

Os dados do TMDB representam informações de catálogo e não dados internos da Netflix, como histórico real de visualizações, pesquisas ou comportamento dos assinantes.

Esses aspectos poderão ser explorados futuramente por meio de datasets públicos complementares ou dados simulados, devidamente identificados.

## Sobre

Projeto de portfólio desenvolvido para aprendizado prático de Engenharia de Dados, com foco em construção de pipelines, integração de fontes, qualidade de dados e desenvolvimento de uma plataforma analítica evolutiva.

**Desenvolvido por Daniel Santos Oliveira**

GitHub: https://github.com/danielsantosoliveira800-hue

LinkedIn: https://www.linkedin.com/in/dev-daniel-santos-6123b61b7/
