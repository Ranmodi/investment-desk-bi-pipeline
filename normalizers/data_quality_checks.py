# -*- coding: utf-8 -*-
"""Public-safe data quality checks for normalized BI datasets."""

from __future__ import annotations

from dataclasses import dataclass
from typing import List

import pandas as pd


@dataclass
class QualityIssue:
    dataset: str
    check_name: str
    severity: str
    affected_rows: int
    description: str


def missing_required_columns(df: pd.DataFrame, dataset: str, required_cols: list[str]) -> list[QualityIssue]:
    missing = [col for col in required_cols if col not in df.columns]
    if not missing:
        return []

    return [
        QualityIssue(
            dataset=dataset,
            check_name="missing_required_columns",
            severity="high",
            affected_rows=len(df),
            description=f"Missing required columns: {', '.join(missing)}",
        )
    ]


def null_key_values(df: pd.DataFrame, dataset: str, key_col: str = "account_id") -> list[QualityIssue]:
    if key_col not in df.columns:
        return []

    affected = int(df[key_col].astype(str).str.strip().eq("").sum() + df[key_col].isna().sum())
    if affected == 0:
        return []

    return [
        QualityIssue(
            dataset=dataset,
            check_name="null_key_values",
            severity="high",
            affected_rows=affected,
            description=f"Rows with missing {key_col}.",
        )
    ]


def duplicated_accounts(df: pd.DataFrame, dataset: str) -> list[QualityIssue]:
    if "account_id" not in df.columns:
        return []

    affected = int(df["account_id"].duplicated().sum())
    if affected == 0:
        return []

    return [
        QualityIssue(
            dataset=dataset,
            check_name="duplicated_accounts",
            severity="medium",
            affected_rows=affected,
            description="Duplicated account_id values found.",
        )
    ]


def invalid_dates(df: pd.DataFrame, dataset: str) -> list[QualityIssue]:
    issues = []
    for col in [c for c in df.columns if c.endswith("_date")]:
        affected = int(pd.isna(df[col]).sum())
        if affected:
            issues.append(
                QualityIssue(
                    dataset=dataset,
                    check_name=f"invalid_dates_{col}",
                    severity="medium",
                    affected_rows=affected,
                    description=f"Invalid or missing values in {col}.",
                )
            )
    return issues


def negative_market_values(df: pd.DataFrame, dataset: str) -> list[QualityIssue]:
    if "market_value" not in df.columns:
        return []

    affected = int((df["market_value"].fillna(0) < 0).sum())
    if affected == 0:
        return []

    return [
        QualityIssue(
            dataset=dataset,
            check_name="negative_market_values",
            severity="low",
            affected_rows=affected,
            description="Negative market value rows found. Review if expected.",
        )
    ]


def run_quality_checks(df: pd.DataFrame, dataset: str, required_cols: list[str]) -> pd.DataFrame:
    issues: List[QualityIssue] = []

    issues.extend(missing_required_columns(df, dataset, required_cols))
    issues.extend(null_key_values(df, dataset))
    issues.extend(invalid_dates(df, dataset))

    if dataset == "account_base":
        issues.extend(duplicated_accounts(df, dataset))

    if dataset == "positions":
        issues.extend(negative_market_values(df, dataset))

    return pd.DataFrame([issue.__dict__ for issue in issues])
