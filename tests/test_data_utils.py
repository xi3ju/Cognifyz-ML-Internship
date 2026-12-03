"""Tests for data_utils.py — dataset loading + cache (TRACEN Topic 2).

The cache tests use a small synthetic CSV in tmp_path (fast, no network).
One smoke test loads the real Dataset.csv from the repo root.
"""

import os
import time
from pathlib import Path

import pandas as pd
import pytest

from data_utils import EXPECTED_COLUMNS, load_dataset

REPO_ROOT = Path(__file__).resolve().parent.parent


def _write_csv(path, rows):
    pd.DataFrame(rows).to_csv(path, index=False)


def _small_csv(tmp_path):
    path = tmp_path / "mini.csv"
    _write_csv(path, [
        {c: 1 for c in EXPECTED_COLUMNS},
        {c: 2 for c in EXPECTED_COLUMNS},
    ])
    return str(path)


class TestLoadDataset:
    def test_miss_then_hit_returns_equal_data(self, tmp_path):
        path = _small_csv(tmp_path)
        cache_dir = str(tmp_path / "cache")

        df = load_dataset(path, cache_dir=cache_dir)
        assert len(df) == 2
        assert list(df.columns) == EXPECTED_COLUMNS

        cached = load_dataset(path, cache_dir=cache_dir)
        pd.testing.assert_frame_equal(cached, df)

    def test_source_change_invalidates_cache(self, tmp_path):
        path = _small_csv(tmp_path)
        cache_dir = str(tmp_path / "cache")
        load_dataset(path, cache_dir=cache_dir)
        assert load_dataset(path, cache_dir=cache_dir) is not None

        time.sleep(0.02)
        _write_csv(path, [{c: 1 for c in EXPECTED_COLUMNS}] * 3)
        df = load_dataset(path, cache_dir=cache_dir)
        assert len(df) == 3  # rebuilt from the changed source

    def test_expired_cache_is_ignored(self, tmp_path):
        path = _small_csv(tmp_path)
        cache_dir = str(tmp_path / "cache")
        load_dataset(path, cache_dir=cache_dir)
        df = load_dataset(path, cache_dir=cache_dir, ttl_days=0)
        assert len(df) == 2  # rebuilt, not served from expired cache

    def test_corrupt_cache_rebuilds_instead_of_crashing(self, tmp_path):
        path = _small_csv(tmp_path)
        cache_dir = str(tmp_path / "cache")
        load_dataset(path, cache_dir=cache_dir)
        with open(os.path.join(cache_dir, "dataset.pkl"), "wb") as fh:
            fh.write(b"not a pickle")
        df = load_dataset(path, cache_dir=cache_dir)
        assert len(df) == 2

    def test_missing_file_fails_loudly(self, tmp_path):
        with pytest.raises(FileNotFoundError, match="Dataset not found"):
            load_dataset(str(tmp_path / "nope.csv"),
                         cache_dir=str(tmp_path / "cache"))

    def test_schema_change_fails_loudly(self, tmp_path):
        path = tmp_path / "bad.csv"
        pd.DataFrame([{"a": 1, "b": 2}]).to_csv(path, index=False)
        with pytest.raises(ValueError, match="schema changed"):
            load_dataset(str(path), cache_dir=str(tmp_path / "cache"))


class TestRealDataset:
    @pytest.mark.skipif(
        not (REPO_ROOT / "Dataset.csv").exists(),
        reason="Dataset.csv not present")
    def test_real_dataset_loads(self):
        df = load_dataset(str(REPO_ROOT / "Dataset.csv"),
                          cache_dir=str(REPO_ROOT / "data" / "cache"))
        assert len(df) > 9000  # 9,556 rows at the time of writing
        assert list(df.columns) == EXPECTED_COLUMNS
