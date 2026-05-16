-- Public-safe analytical views for Power BI consumption.

CREATE OR REPLACE VIEW investment_desk.vw_account_overview AS
SELECT
    account_id,
    client_name,
    client_type,
    advisor_name,
    advisor_email,
    is_active
FROM investment_desk.dim_account;

CREATE OR REPLACE VIEW investment_desk.vw_positions_by_advisor AS
SELECT
    a.advisor_name,
    a.advisor_email,
    p.position_date,
    p.product_type,
    p.asset_ticker,
    COUNT(DISTINCT p.account_id) AS accounts_with_position,
    SUM(p.quantity) AS total_quantity,
    SUM(p.market_value) AS total_market_value
FROM investment_desk.fact_position p
LEFT JOIN investment_desk.dim_account a
    ON a.account_id = p.account_id
GROUP BY
    a.advisor_name,
    a.advisor_email,
    p.position_date,
    p.product_type,
    p.asset_ticker;

CREATE OR REPLACE VIEW investment_desk.vw_revenue_by_advisor_month AS
SELECT
    a.advisor_name,
    a.advisor_email,
    DATE_TRUNC('month', r.revenue_date)::DATE AS revenue_month,
    r.revenue_source,
    SUM(r.gross_revenue) AS gross_revenue,
    SUM(r.net_revenue) AS net_revenue
FROM investment_desk.fact_revenue r
LEFT JOIN investment_desk.dim_account a
    ON a.account_id = r.account_id
GROUP BY
    a.advisor_name,
    a.advisor_email,
    DATE_TRUNC('month', r.revenue_date)::DATE,
    r.revenue_source;

CREATE OR REPLACE VIEW investment_desk.vw_orders_by_asset AS
SELECT
    o.order_date,
    o.asset_ticker,
    o.side,
    COUNT(*) AS order_count,
    SUM(o.quantity) AS total_quantity,
    SUM(o.gross_amount) AS total_gross_amount
FROM investment_desk.fact_order o
GROUP BY
    o.order_date,
    o.asset_ticker,
    o.side;

CREATE OR REPLACE VIEW investment_desk.vw_investment_desk_summary AS
SELECT
    a.advisor_name,
    COUNT(DISTINCT a.account_id) AS total_accounts,
    COALESCE(SUM(p.market_value), 0) AS total_market_value,
    COALESCE(SUM(r.net_revenue), 0) AS total_net_revenue
FROM investment_desk.dim_account a
LEFT JOIN investment_desk.fact_position p
    ON p.account_id = a.account_id
LEFT JOIN investment_desk.fact_revenue r
    ON r.account_id = a.account_id
GROUP BY
    a.advisor_name;
