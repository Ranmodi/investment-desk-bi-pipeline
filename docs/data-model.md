# Data Model

The public-safe model is organized into dimensions and facts.

## Dimension

### `dim_account`

Central account/advisor mapping table.

| Column | Description |
|---|---|
| `account_id` | Standardized account identifier. |
| `client_name` | Synthetic client name. |
| `client_type` | PF/PJ or equivalent classification. |
| `advisor_name` | Advisor responsible for the account. |
| `advisor_email` | Advisor e-mail. |
| `is_active` | Active/inactive flag. |

## Facts

### `fact_position`

Stores account-level positions by date, asset and product type.

### `fact_revenue`

Stores revenue by account, date and revenue source.

### `fact_order`

Stores order-level trading activity.

## BI Principle

Power BI should consume curated views and not raw files directly whenever possible.
