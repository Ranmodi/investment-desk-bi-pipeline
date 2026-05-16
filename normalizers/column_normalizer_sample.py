# -*- coding: utf-8 -*-
"""Public-safe column normalization helpers for investment desk BI pipelines."""

from __future__ import annotations

import re
import unicodedata
from typing import Dict

import pandas as pd


CANONICAL_COLUMN_MAP: Dict[str, str] = {
    # Account base
    "conta": "account_id",
    "account": "account_id",
    "nr conta": "account_id",
    "n conta": "account_id",
    "nome": "client_name",
    "cliente": "client_name",
    "nome cliente": "client_name",
    "tipo cliente": "client_type",
    "client type": "client_type",
    "assessor": "advisor_name",
    "advisor": "advisor_name",
    "email assessor": "advisor_email",
    "e mail assessor": "advisor_email",
    "advisor email": "advisor_email",
    "ativo": "is_active",

    # Positions
    "ticker": "asset_ticker",
    "ativo negociado": "asset_ticker",
    "asset": "asset_ticker",
    "produto": "product_type",
    "tipo produto": "product_type",
    "quantidade": "quantity",
    "quantity": "quantity",
    "valor financeiro": "market_value",
    "valor mercado": "market_value",
    "market value": "market_value",
    "data posicao": "position_date",
    "position date": "position_date",

    # Revenue
    "data receita": "revenue_date",
    "revenue date": "revenue_date",
    "origem receita": "revenue_source",
    "revenue source": "revenue_source",
    "receita bruta": "gross_revenue",
    "gross revenue": "gross_revenue",
    "receita liquida": "net_revenue",
    "net revenue": "net_revenue",

    # Orders
    "data ordem": "order_date",
    "order date": "order_date",
    "lado": "side",
    "side": "side",
    "preco": "price",
    "price": "price",
    "financeiro bruto": "gross_amount",
    "gross amount": "gross_amount",
}


def normalize_text(value) -> str:
    if value is None:
        return ""

    text = str(value).strip().lower()
    text = unicodedata.normalize("NFD", text)
    text = "".join(ch for ch in text if unicodedata.category(ch) != "Mn")
    text = re.sub(r"[_\-/\\]+", " ", text)
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def normalize_account(value) -> str:
    if pd.isna(value):
        return ""

    if isinstance(value, float) and value.is_integer():
        value = int(value)

    digits = re.sub(r"\D+", "", str(value))
    return digits.zfill(6) if digits else ""


def parse_brazilian_number(value):
    if pd.isna(value):
        return None

    if isinstance(value, (int, float)):
        return float(value)

    text = str(value).strip()
    text = text.replace("R$", "").replace("%", "").strip()

    # Brazilian format: 1.234,56
    if "," in text:
        text = text.replace(".", "").replace(",", ".")

    try:
        return float(text)
    except Exception:
        return None


def normalize_columns(df: pd.DataFrame, custom_map: Dict[str, str] | None = None) -> pd.DataFrame:
    custom_map = custom_map or {}
    normalized_map = {**CANONICAL_COLUMN_MAP, **custom_map}

    rename = {}
    for col in df.columns:
        key = normalize_text(col)
        rename[col] = normalized_map.get(key, key.replace(" ", "_"))

    return df.rename(columns=rename)


def standardize_common_fields(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    if "account_id" in df.columns:
        df["account_id"] = df["account_id"].apply(normalize_account)

    date_cols = [c for c in df.columns if c.endswith("_date")]
    for col in date_cols:
        df[col] = pd.to_datetime(df[col], errors="coerce", dayfirst=True).dt.date

    numeric_cols = [
        "quantity", "market_value", "gross_revenue", "net_revenue", "price", "gross_amount"
    ]
    for col in numeric_cols:
        if col in df.columns:
            df[col] = df[col].apply(parse_brazilian_number)

    return df


def normalize_dataframe(df: pd.DataFrame, custom_map: Dict[str, str] | None = None) -> pd.DataFrame:
    return standardize_common_fields(normalize_columns(df, custom_map=custom_map))
