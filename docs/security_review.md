# Security Review

This repository was prepared for public portfolio use.

## Removed from public version

- Real client data;
- Real account numbers;
- Internal report names where sensitive;
- Production database credentials;
- Private Power BI files;
- Cloud project IDs;
- Private URLs;
- Confidential revenue data.

## Never commit

```text
.env
database credentials
Power BI files with real data
client/account exports
private SQL connection strings
service account files
production logs
```

## Recommended workflow

1. Use synthetic samples only.
2. Keep real files outside the repository.
3. Use environment variables for credentials.
4. Review SQL scripts before publishing.
5. Publish architecture and sample logic, not confidential production details.
