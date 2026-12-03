"""Dataset loading with caching for the Cognifyz ML Internship repo.

TRACEN Topic 2 (caching): ``Dataset.csv`` is parsed and validated once,
then a cleaned copy is cached (pickle + manifest) so repeated runs — and
all three task notebooks — skip re-parsing the CSV. Cache key = source
file mtime + size; TTL 7 days. A stale, changed or corrupt cache is
ignored and rebuilt; a missing file or a schema change fails loudly with
a clear message, never with a silent empty frame.
"""

import json
import os
import time

import pandas as pd

CACHE_VERSION = 1

EXPECTED_COLUMNS = [
    "Restaurant ID", "Restaurant Name", "Country Code", "City", "Address",
    "Locality", "Locality Verbose", "Longitude", "Latitude", "Cuisines",
    "Average Cost for two", "Currency", "Has Table booking",
    "Has Online delivery", "Is delivering now", "Switch to order menu",
    "Price range", "Aggregate rating", "Rating color", "Rating text",
    "Votes",
]


def _validate(df, source):
    """Fail loudly if the dataset is empty or its schema changed."""
    if len(df) == 0:
        raise ValueError(f"Dataset is empty: {source}")
    actual = [str(c).strip() for c in df.columns]
    if actual != EXPECTED_COLUMNS:
        raise ValueError(
            f"Dataset schema changed in {source}.\n"
            f"Expected columns: {EXPECTED_COLUMNS}\nActual columns: {actual}")
    return df


def _manifest_for(path):
    try:
        st = os.stat(path)
    except OSError:
        return None
    return {"mtime": st.st_mtime, "size": st.st_size}


def load_dataset(path="Dataset.csv", cache_dir="data/cache", ttl_days=7):
    """Load the restaurant dataset, using the cache when it is valid.

    Raises ``FileNotFoundError`` with a clear message if the CSV is
    missing, and ``ValueError`` if it is empty or its columns changed.
    """
    if not os.path.exists(path):
        raise FileNotFoundError(
            f"Dataset not found: {path!r}. Place Dataset.csv in the repo "
            "root (see README).")

    data_path = os.path.join(cache_dir, "dataset.pkl")
    manifest_path = os.path.join(cache_dir, "manifest.json")
    manifest = _manifest_for(path)

    try:
        with open(manifest_path, "r", encoding="utf-8") as f:
            saved = json.load(f)
    except (OSError, ValueError):
        saved = None

    if (saved is not None
            and saved.get("version") == CACHE_VERSION
            and saved.get("files") == manifest
            and time.time() - saved.get("created_at", 0) <= ttl_days * 86400):
        try:
            df = pd.read_pickle(data_path)
            print(f"[cache] loaded {len(df):,} rows from cache ({cache_dir})")
            return _validate(df, path)
        except Exception as exc:  # corrupt cache: rebuild, never crash
            print(f"[cache] cached dataset unreadable ({exc}) — rebuilding")

    print(f"[cache] reading {path} ...")
    df = pd.read_csv(path, encoding="utf-8-sig")
    df.columns = df.columns.str.strip()
    df = _validate(df, path)

    try:
        os.makedirs(cache_dir, exist_ok=True)
        tmp_path = data_path + ".tmp"
        df.to_pickle(tmp_path)
        os.replace(tmp_path, data_path)
        with open(manifest_path, "w", encoding="utf-8") as f:
            json.dump({"version": CACHE_VERSION, "created_at": time.time(),
                       "files": manifest}, f)
        print(f"[cache] saved {len(df):,} rows to cache ({cache_dir})")
    except Exception as exc:  # caching must never break the analysis
        print(f"[cache] could not save dataset cache ({exc})")

    return df
