"""Download the Marketing A/B Testing dataset into data/raw/marketing_AB.csv.

Source: "Marketing A/B Testing" by Favio Vázquez on Kaggle
https://www.kaggle.com/datasets/faviovaz/marketing-ab-testing

The raw data is not committed to this repository. This script tries the Kaggle
API first (needs the `kaggle` package and your own API token in
~/.kaggle/kaggle.json). If that isn't available, it falls back to a public
copy of the same file that the libuplift package uses for its loader.

Usage:
    python scripts/download_data.py
"""
from __future__ import annotations

import gzip
import io
import shutil
import subprocess
import tempfile
import urllib.request
import zipfile
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "raw" / "marketing_AB.csv"

KAGGLE_SLUG = "faviovaz/marketing-ab-testing"
MIRROR_URL = (
    "https://github.com/jszymon/uplift_sklearn_data/releases/download/"
    "marketing_AB/marketing_AB.csv.gz"
)
EXPECTED_ROWS = 588_101
COLUMNS = ["user_id", "test_group", "converted", "total_ads", "most_ads_day", "most_ads_hour"]


def _normalize(df: pd.DataFrame) -> pd.DataFrame:
    """Give the Kaggle file and the mirror the same snake_case schema."""
    df = df.drop(columns=[c for c in df.columns if c.lower().startswith("unnamed")])
    df.columns = [c.strip().lower().replace(" ", "_") for c in df.columns]
    df["converted"] = df["converted"].astype(str).str.lower().map(
        {"true": 1, "false": 0, "1": 1, "0": 0}
    )
    return df[COLUMNS]


def _from_kaggle() -> pd.DataFrame | None:
    if shutil.which("kaggle") is None:
        return None
    with tempfile.TemporaryDirectory() as tmp:
        result = subprocess.run(
            ["kaggle", "datasets", "download", "-d", KAGGLE_SLUG, "-p", tmp],
            capture_output=True,
            text=True,
        )
        if result.returncode != 0:
            print("Kaggle download failed, trying the mirror.\n", result.stderr.strip())
            return None
        archive = next(Path(tmp).glob("*.zip"))
        with zipfile.ZipFile(archive) as zf:
            name = next(n for n in zf.namelist() if n.endswith(".csv"))
            with zf.open(name) as f:
                return pd.read_csv(f)


def _from_mirror() -> pd.DataFrame:
    with urllib.request.urlopen(MIRROR_URL, timeout=60) as resp:
        raw = resp.read()
    return pd.read_csv(io.BytesIO(gzip.decompress(raw)))


def main() -> None:
    df = _from_kaggle()
    source = "Kaggle API"
    if df is None:
        df = _from_mirror()
        source = "public mirror"
    df = _normalize(df)
    if len(df) != EXPECTED_ROWS:
        raise ValueError(f"Expected {EXPECTED_ROWS:,} rows, got {len(df):,}")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUT, index=False)
    print(f"Saved {len(df):,} rows from the {source} to {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
