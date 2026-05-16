-- Public-safe SQL sample tables for an investment desk BI pipeline.
-- PostgreSQL-compatible example.

CREATE SCHEMA IF NOT EXISTS investment_desk;

CREATE TABLE IF NOT EXISTS investment_desk.dim_account (
    account_id TEXT PRIMARY KEY,
    client_name TEXT,
    client_type TEXT,
    advisor_name TEXT,
    advisor_email TEXT,
    is_active BOOLEAN DEFAULT TRUE,
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS investment_desk.fact_position (
    id BIGSERIAL PRIMARY KEY,
    account_id TEXT REFERENCES investment_desk.dim_account(account_id),
    asset_ticker TEXT,
    product_type TEXT,
    quantity NUMERIC(20, 6),
    market_value NUMERIC(20, 2),
    position_date DATE,
    loaded_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS investment_desk.fact_revenue (
    id BIGSERIAL PRIMARY KEY,
    account_id TEXT REFERENCES investment_desk.dim_account(account_id),
    revenue_date DATE,
    revenue_source TEXT,
    gross_revenue NUMERIC(20, 2),
    net_revenue NUMERIC(20, 2),
    loaded_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS investment_desk.fact_order (
    id BIGSERIAL PRIMARY KEY,
    account_id TEXT REFERENCES investment_desk.dim_account(account_id),
    order_date DATE,
    asset_ticker TEXT,
    side TEXT,
    quantity NUMERIC(20, 6),
    price NUMERIC(20, 6),
    gross_amount NUMERIC(20, 2),
    loaded_at TIMESTAMPTZ DEFAULT NOW()
);
