# -*- coding: utf-8 -*-
"""Run a local public-safe BI pipeline demo using synthetic sample CSV files."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import pandas as pd

# Allow running from repository root without package installation.
ROOT_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT_DIR))

from normalizers.column_normalizer_sample import normalize_dataframe
from normalizers.data_quality_checks import run_quality_checks


DATASET_CONFIG = {
    "account_base": {
        "file": "sample_account_base.csv",
        "output": "normalized_account_base.csv",
        "required": ["account_id", "client_name", "advisor_name", "advisor_email"],
    },
    "positions": {
        "file": "sample_positions.csv",
        "output": "normalized_positions.csv",
        "required": ["account_id", "asset_ticker", "quantity", "market_value", "position_date"],
    },
    "revenue": {
        "file": "sample_revenue.csv",
        "output": "normalized_revenue.csv",
        "required": ["account_id", "revenue_date", "gross_revenue", "net_revenue"],
    },
    "orders": {
        "file": "sample_orders.csv",
        "output": "normalized_orders.csv",
        "required": ["account_id", "order_date", "asset_ticker", "side", "quantity", "price"],
    },
}


def read_csv(path: Path) -> pd.DataFrame:
    return pd.read_csv(path)


def run_pipeline(input_dir: Path, output_dir: Path) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)

    quality_reports = []

    for dataset, cfg in DATASET_CONFIG.items():
        input_path = input_dir / cfg["file"]
        output_path = output_dir / cfg["output"]

        if not input_path.exists():
            raise FileNotFoundError(f"Missing sample file: {input_path}")

        raw_df = read_csv(input_path)
        normalized_df = normalize_dataframe(raw_df)

        normalized_df.to_csv(output_path, index=False, encoding="utf-8-sig")

        quality = run_quality_checks(
            normalized_df,
            dataset=dataset,
            required_cols=cfg["required"],
        )
        quality_reports.append(quality)

        print(f"Generated: {output_path}")

    full_quality_report = (
        pd.concat(quality_reports, ignore_index=True)
        if quality_reports
        else pd.DataFrame(columns=["dataset", "check_name", "severity", "affected_rows", "description"])
    )

    quality_path = output_dir / "data_quality_report.csv"
    full_quality_report.to_csv(quality_path, index=False, encoding="utf-8-sig")
    print(f"Generated: {quality_path}")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run local investment desk BI pipeline demo.")
    parser.add_argument("--input-dir", default="./samples")
    parser.add_argument("--output-dir", default="./output")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    run_pipeline(Path(args.input_dir), Path(args.output_dir))


if __name__ == "__main__":
    main()
