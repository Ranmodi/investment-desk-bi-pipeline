# Power BI Flow

Recommended Power BI consumption pattern:

```text
Raw Reports
    ↓
Python / SQL Normalization
    ↓
Database Staging Tables
    ↓
Curated SQL Views
    ↓
Power BI Semantic Model
    ↓
Dashboards and Management Reports
```

## Recommended views

| View | Purpose |
|---|---|
| `vw_account_overview` | Advisor and account mapping. |
| `vw_positions_by_advisor` | Position exposure by advisor, asset and product. |
| `vw_revenue_by_advisor_month` | Monthly revenue by advisor and source. |
| `vw_orders_by_asset` | Order flow by asset and side. |
| `vw_investment_desk_summary` | High-level desk management view. |

## Dashboard examples

- Advisor coverage;
- Desk-level revenue;
- Product exposure;
- Account activity;
- Trading volume;
- Revenue pace;
- Operational exceptions.
