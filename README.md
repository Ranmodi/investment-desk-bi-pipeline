# Investment Desk BI Pipeline

<p align="left">
  <img alt="Python" src="https://img.shields.io/badge/Python-3.11+-blue">
  <img alt="SQL" src="https://img.shields.io/badge/SQL-Data%20Modeling-green">
  <img alt="Power BI" src="https://img.shields.io/badge/Power%20BI-Ready-yellow">
  <img alt="ETL" src="https://img.shields.io/badge/ETL-Normalization%20Pipeline-purple">
  <img alt="Status" src="https://img.shields.io/badge/Status-Public--Safe%20Portfolio%20Version-success">
</p>

Public-safe version of an investment desk business intelligence pipeline built to transform operational financial data into normalized, SQL-ready and BI-ready datasets.

The project demonstrates how raw reports, spreadsheets and operational files can be standardized, validated, modeled and prepared for dashboards, management reports and decision-making workflows.

> This repository is a sanitized public version. It does not contain real client data, internal reports, production SQL credentials, private URLs, proprietary business information or confidential financial records.

---

## Overview

Investment desks often rely on multiple operational data sources: account bases, positions, balances, orders, revenues, advisor mappings and product-level reports.

When these files are used manually, each report tends to have different column names, formats, date conventions and data quality issues. This makes Power BI and management reporting harder to maintain.

This project organizes a BI pipeline that converts fragmented operational data into a clean analytical layer.

```mermaid
flowchart TD
    A[Raw Reports / Excel / API Files] --> B[Ingestion Layer]
    B --> C[Column Normalization]
    C --> D[Data Quality Checks]
    D --> E[Staging Tables]
    E --> F[Analytical Views]
    F --> G[Power BI / Management Dashboards]

    classDef source fill:#111827,stroke:#38bdf8,stroke-width:2px,color:#ffffff;
    classDef process fill:#1f2937,stroke:#60a5fa,stroke-width:2px,color:#ffffff;
    classDef output fill:#1e3a8a,stroke:#93c5fd,stroke-width:2px,color:#ffffff;

    class A source;
    class B,C,D,E,F process;
    class G output;
```

---

## Problem

Before a structured BI pipeline, investment desk reporting usually involves:

- Manually downloading operational reports;
- Combining multiple Excel files;
- Handling inconsistent column names;
- Treating account numbers with leading zeros;
- Converting Brazilian numeric/date formats;
- Creating ad hoc Power BI transformations;
- Rebuilding joins between accounts, advisors and products;
- Losing traceability between raw files and final dashboards;
- Making management reports dependent on manual preparation.

This increases maintenance effort and reduces confidence in dashboards.

---

## Solution

This repository provides a public-safe BI pipeline pattern focused on:

- Raw data ingestion;
- Column normalization;
- Data quality validation;
- SQL staging table design;
- Analytical SQL views;
- Power BI-ready outputs;
- Sample local pipeline execution;
- Clear documentation of data model and business impact.

---

## Key Features

| Feature | Description |
|---|---|
| Column Normalization | Converts inconsistent raw headers into standardized analytical names. |
| Data Quality Checks | Flags missing accounts, invalid dates, duplicated records and numeric conversion issues. |
| SQL Staging Layer | Defines raw/staging tables for accounts, positions, revenue and orders. |
| Analytical Views | Creates BI-friendly SQL views for advisor, account, product and revenue analysis. |
| Power BI Flow | Documents how the SQL layer connects to dashboards and management reports. |
| Sample Pipeline | Runs locally using sample CSV files and exports normalized outputs. |
| Public-Safe Design | Uses only synthetic data and generic business rules. |

---

## Repository Structure

```text
investment-desk-bi-pipeline/
│
├── normalizers/
│   ├── column_normalizer_sample.py
│   └── data_quality_checks.py
│
├── pipeline/
│   └── run_local_pipeline.py
│
├── sql/
│   ├── sample_tables.sql
│   ├── sample_views.sql
│   └── normalization_examples.sql
│
├── docs/
│   ├── architecture.md
│   ├── data-model.md
│   ├── power-bi-flow.md
│   ├── business-impact.md
│   └── security_review.md
│
├── samples/
│   ├── sample_account_base.csv
│   ├── sample_positions.csv
│   ├── sample_revenue.csv
│   ├── sample_orders.csv
│   └── README.md
│
├── .env.example
├── .gitignore
├── .gitattributes
├── requirements.txt
├── LICENSE
└── README.md
```

---

## Data Model

```mermaid
erDiagram
    DIM_ACCOUNT {
        string account_id PK
        string client_name
        string client_type
        string advisor_id
        string advisor_name
        string advisor_email
        boolean is_active
    }

    FACT_POSITION {
        string account_id FK
        string asset_ticker
        string product_type
        float quantity
        float market_value
        date position_date
    }

    FACT_REVENUE {
        string account_id FK
        date revenue_date
        string revenue_source
        float gross_revenue
        float net_revenue
    }

    FACT_ORDER {
        string account_id FK
        date order_date
        string asset_ticker
        string side
        float quantity
        float price
        float gross_amount
    }

    DIM_ACCOUNT ||--o{ FACT_POSITION : has
    DIM_ACCOUNT ||--o{ FACT_REVENUE : generates
    DIM_ACCOUNT ||--o{ FACT_ORDER : places
```

---

## Main Components

### `normalizers/column_normalizer_sample.py`

Maps raw report column names into standardized analytical names.

Example:

| Raw Column | Normalized Column |
|---|---|
| `Conta` | `account_id` |
| `Nome Cliente` | `client_name` |
| `Assessor` | `advisor_name` |
| `Valor Financeiro` | `market_value` |
| `Receita Bruta` | `gross_revenue` |

---

### `normalizers/data_quality_checks.py`

Runs quality checks over normalized datasets.

Example checks:

- Missing account IDs;
- Duplicated account records;
- Invalid dates;
- Negative market value where not expected;
- Missing advisor mapping;
- Null revenue fields.

---

### `pipeline/run_local_pipeline.py`

Runs a local demonstration pipeline:

1. Reads synthetic sample CSV files;
2. Normalizes columns;
3. Applies data quality checks;
4. Exports normalized CSV files;
5. Generates a data quality report.

---

### `sql/sample_tables.sql`

Defines example SQL tables for the BI staging layer.

---

### `sql/sample_views.sql`

Defines analytical SQL views for dashboard consumption.

---

## Local Pipeline Flow

```mermaid
sequenceDiagram
    participant Raw as Raw CSV Samples
    participant Normalizer as Column Normalizer
    participant DQ as Data Quality Checks
    participant Output as Normalized Output
    participant BI as BI Layer

    Raw->>Normalizer: Read raw files
    Normalizer->>Normalizer: Rename and standardize columns
    Normalizer->>DQ: Validate key fields
    DQ->>Output: Export clean datasets and quality report
    Output->>BI: Feed dashboard-ready files or SQL tables
```

---

## Technologies Used

| Category | Technologies |
|---|---|
| Language | Python |
| Data Processing | Pandas |
| Data Modeling | SQL |
| BI Layer | Power BI-ready analytical views |
| Pipeline Pattern | ETL / ELT |
| Documentation | Markdown, Mermaid |
| Configuration | Environment variables |

---

## Installation

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Running the Local Demo

```bash
python pipeline/run_local_pipeline.py \
  --input-dir ./samples \
  --output-dir ./output
```

Expected outputs:

```text
output/
├── normalized_account_base.csv
├── normalized_positions.csv
├── normalized_revenue.csv
├── normalized_orders.csv
└── data_quality_report.csv
```

---

## Power BI Consumption Concept

A typical dashboard layer can consume:

| BI Dataset | Source |
|---|---|
| Account Base | `vw_account_overview` |
| Positions | `vw_positions_by_advisor` |
| Revenue | `vw_revenue_by_advisor_month` |
| Orders | `vw_orders_by_asset` |
| Management Overview | `vw_investment_desk_summary` |

Power BI should connect to curated views rather than raw operational files whenever possible.

---

## Business Impact

This type of BI pipeline can generate meaningful operational gains:

| Impact Area | Result |
|---|---|
| Data Reliability | Reduces inconsistencies caused by manual transformations. |
| Reporting Speed | Makes dashboards easier and faster to refresh. |
| Management Visibility | Provides advisor, account, product and revenue views. |
| Operational Control | Creates a standard path from raw files to BI outputs. |
| Auditability | Preserves traceability between raw reports and analytical views. |
| Scalability | Allows new reports to be added with less rework. |
| Data Governance | Separates raw, staging and curated analytical layers. |

---

## Public-Safe Scope

This repository focuses on the architecture and implementation pattern.

It intentionally excludes:

- Real client data;
- Real account numbers;
- Internal report files;
- Production database credentials;
- Private Power BI files;
- Internal URLs;
- Confidential revenue information;
- Proprietary business logic.

```mermaid
flowchart TD
    A[Public Repository] --> B[Sanitized Pipeline]
    A --> C[Synthetic Data]
    A --> D[Sample SQL]
    A --> E[Generic BI Model]

    F[Private Production Layer] --> G[Real Reports]
    F --> H[Client Data]
    F --> I[Production SQL]
    F --> J[Private Dashboards]

    classDef public fill:#064e3b,stroke:#6ee7b7,stroke-width:2px,color:#ffffff;
    classDef private fill:#7f1d1d,stroke:#fca5a5,stroke-width:2px,color:#ffffff;

    class A,B,C,D,E public;
    class F,G,H,I,J private;
```

---

## Status

Public-safe portfolio version.

The repository demonstrates the technical design and implementation approach without exposing confidential data, credentials, dashboards or internal reporting logic.

---

## Author

**Lucas Daniel de Oliveira Morandi**

Financial markets professional focused on automation, business intelligence, data workflows and operational efficiency for investment-related processes.
