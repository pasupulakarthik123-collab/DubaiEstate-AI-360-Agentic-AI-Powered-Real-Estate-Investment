"""DubaiEstate AI 360 - Dataset Loader Utility.

Loads, merges, validates, and caches the Dubai real estate transactions datasets.
Safely converts pandas/numpy types to JSON-compatible Python primitives.
"""

from __future__ import annotations

import logging
from pathlib import Path
from typing import Optional, List, Dict, Any
import numpy as np
import pandas as pd

from app.config import settings
from app.utils.logger import logger

# Approved raw transaction CSV filenames
APPROVED_DATASET_FILES = [
    "dubai_transactions_2026_part_1.csv",
    "dubai_transactions_2026_part_2.csv",
]


class DataLoader:
    """Singleton service for loading and caching transaction datasets."""

    _instance: Optional["DataLoader"] = None
    _df: Optional[pd.DataFrame] = None
    _dataset_paths: List[Path] = []
    _is_loaded: bool = False
    _load_error: Optional[str] = None

    def __new__(cls) -> "DataLoader":
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    @classmethod
    def reset(cls) -> None:
        """Reset the cached dataframe (useful for unit tests with synthetic data)."""
        cls._df = None
        cls._is_loaded = False
        cls._load_error = None
        cls._dataset_paths = []

    def set_dataframe(self, df: pd.DataFrame) -> None:
        """Explicitly set dataframe, used in automated unit tests."""
        self._df = self._sanitize_dataframe(df)
        self._is_loaded = True
        self._load_error = None

    def find_dataset_files(self) -> List[Path]:
        """Locate dataset CSV files based on configured path and sensible fallbacks."""
        candidates = [
            settings.dataset_dir,
            Path("DataSets").resolve(),
            Path("../DataSets").resolve(),
            Path("../../DataSets").resolve(),
        ]

        for base_dir in candidates:
            if base_dir.is_dir():
                found: List[Path] = []
                for fname in APPROVED_DATASET_FILES:
                    fpath = base_dir / fname
                    if fpath.is_file():
                        found.append(fpath)
                if found:
                    return found
        return []

    def _sanitize_dataframe(self, df: pd.DataFrame) -> pd.DataFrame:
        """Normalize column names and ensure clean types."""
        df = df.copy()

        # Ensure TRANSACTION_NUMBER is clean string
        if "TRANSACTION_NUMBER" in df.columns:
            df["TRANSACTION_NUMBER"] = df["TRANSACTION_NUMBER"].astype(str)

        # Standardize INSTANCE_DATE as string YYYY-MM-DD HH:MM:SS
        if "INSTANCE_DATE" in df.columns:
            df["INSTANCE_DATE"] = df["INSTANCE_DATE"].astype(str)
            # Create a DATE_ONLY column for efficient filtering
            df["DATE_ONLY"] = df["INSTANCE_DATE"].str.slice(0, 10)

        # Ensure TRANS_VALUE is numeric
        if "TRANS_VALUE" in df.columns:
            df["TRANS_VALUE"] = pd.to_numeric(df["TRANS_VALUE"], errors="coerce")

        # Deterministic sorting by TRANSACTION_NUMBER ascending
        if "TRANSACTION_NUMBER" in df.columns:
            df = df.sort_values(by=["TRANSACTION_NUMBER"], ascending=True).reset_index(drop=True)

        return df

    def load_data(self, force_reload: bool = False) -> pd.DataFrame:
        """Load and cache datasets from disk into memory."""
        if self._is_loaded and self._df is not None and not force_reload:
            return self._df

        found_files = self.find_dataset_files()
        if not found_files:
            error_msg = f"No dataset files found in {settings.dataset_dir} or fallback locations."
            logger.warning(error_msg)
            self._load_error = error_msg
            self._df = pd.DataFrame()
            self._is_loaded = True
            return self._df

        try:
            dfs: List[pd.DataFrame] = []
            for file_path in found_files:
                logger.info("Loading transaction dataset from %s", file_path)
                part_df = pd.read_csv(file_path, low_memory=False)
                dfs.append(part_df)

            combined_df = pd.concat(dfs, ignore_index=True) if len(dfs) > 1 else dfs[0]
            self._df = self._sanitize_dataframe(combined_df)
            self._dataset_paths = found_files
            self._is_loaded = True
            self._load_error = None
            logger.info("Successfully loaded %d transaction records", len(self._df))
            return self._df
        except Exception as exc:
            logger.exception("Failed to load transaction datasets: %s", exc)
            self._load_error = str(exc)
            self._df = pd.DataFrame()
            self._is_loaded = True
            return self._df

    @property
    def is_loaded(self) -> bool:
        return self._is_loaded

    @property
    def load_error(self) -> Optional[str]:
        return self._load_error

    @property
    def total_records(self) -> int:
        return len(self._df) if self._df is not None else 0

    @property
    def dataset_paths(self) -> List[str]:
        return [str(p) for p in self._dataset_paths]

    def get_dataframe(self) -> pd.DataFrame:
        """Retrieve the cached dataframe, loading if not already in memory."""
        if self._df is None or not self._is_loaded:
            return self.load_data()
        return self._df


data_loader = DataLoader()
