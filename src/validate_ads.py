#!/usr/bin/env python3
"""Validate the megabus Meta Ad Library CSV without inventing missing data."""
from pathlib import Path
from urllib.parse import urlparse
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
CSV_PATH = ROOT / "data" / "megabus_ads.csv"
REQUIRED_COLUMNS = [
    "ad_id", "page_name", "page_id", "ad_text", "headline", "description",
    "start_date", "end_date", "platforms", "media_type", "image_path",
    "ad_snapshot_url", "country", "collection_date", "notes",
]

def main():
    if not CSV_PATH.exists():
        raise SystemExit(f"Dataset not found: {CSV_PATH}")
    df = pd.read_csv(CSV_PATH, dtype=str).fillna("")
    missing_columns = [c for c in REQUIRED_COLUMNS if c not in df.columns]
    if missing_columns:
        raise SystemExit("Missing columns: " + ", ".join(missing_columns))

    print(f"Rows loaded: {len(df)}")
    if df.empty:
        print("Dataset is an empty template; no ad records have been verified yet.")
        return

    errors = []
    if df["ad_id"].str.strip().eq("").any():
        errors.append("One or more rows have a blank ad_id.")
    duplicate_ids = df.loc[df["ad_id"].duplicated(keep=False) & df["ad_id"].ne(""), "ad_id"].unique()
    if len(duplicate_ids):
        errors.append("Duplicate Ad IDs: " + ", ".join(duplicate_ids))
    bad_urls = []
    for value in df["ad_snapshot_url"].str.strip():
        if value and (urlparse(value).scheme not in {"http", "https"} or "facebook.com/ads/library" not in value):
            bad_urls.append(value)
    if bad_urls:
        errors.append(f"Snapshot URL should be a Meta Ad Library URL: {bad_urls}")
    if df["page_id"].str.strip().eq("").any():
        print(f"Rows with unverified/blank Page ID: {int(df['page_id'].str.strip().eq('').sum())}")
    if df["country"].str.strip().eq("").any():
        print(f"Rows with blank country: {int(df['country'].str.strip().eq('').sum())}")

    if errors:
        print("\nVALIDATION ISSUES")
        for error in errors:
            print(f"- {error}")
        raise SystemExit(1)
    print("Validation passed: no duplicate non-empty Ad IDs or invalid snapshot URLs found.")

if __name__ == "__main__":
    main()
