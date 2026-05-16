# Architecture

The pipeline separates raw operational data from analytical BI-ready data.

```mermaid
flowchart TD
    A[Raw Layer] --> B[Staging Layer]
    B --> C[Curated Layer]
    C --> D[BI Layer]

    A1[Excel / CSV / API Reports] --> A
    B1[Normalized Columns] --> B
    C1[SQL Views] --> C
    D1[Power BI Dashboards] --> D
```

## Layers

### Raw Layer

Stores original files exactly as received.

### Staging Layer

Applies column normalization, type conversion and account standardization.

### Curated Layer

Creates business-friendly views and dimensions/facts.

### BI Layer

Consumes curated SQL views or normalized exports for dashboard usage.
