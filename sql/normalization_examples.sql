-- Public-safe SQL normalization examples.

-- Example 1: normalize account IDs with leading zeros.
SELECT
    LPAD(REGEXP_REPLACE(account_id, '[^0-9]', '', 'g'), 6, '0') AS normalized_account_id
FROM raw_account_base;

-- Example 2: convert Brazilian numeric strings into numeric values.
-- Input example: '1.234,56'
SELECT
    REPLACE(REPLACE(raw_market_value, '.', ''), ',', '.')::NUMERIC AS market_value
FROM raw_positions;

-- Example 3: create a user-friendly Portuguese label layer for BI.
CREATE OR REPLACE VIEW investment_desk.vw_bi_account_labels AS
SELECT
    account_id AS "Conta",
    client_name AS "Cliente",
    client_type AS "Tipo Cliente",
    advisor_name AS "Assessor",
    advisor_email AS "E-mail Assessor",
    is_active AS "Ativo"
FROM investment_desk.dim_account;
