from __future__ import annotations
import pandas as pd
from arabdata.arabic import normalize_arabic

def find_duplicates(frame: pd.DataFrame, columns: list[str], *,
                    normalize_arabic_columns: bool = False,
                    keep: str | bool = "first") -> pd.DataFrame:
    """Return duplicate rows by selected keys without mutating the input."""
    if not columns:
        raise ValueError("columns must contain at least one column")
    missing = [c for c in columns if c not in frame.columns]
    if missing:
        raise KeyError(f"Unknown columns: {missing}")
    if keep not in {"first", "last", False}:
        raise ValueError("keep must be 'first', 'last', or False")
    keys = frame[columns].copy()
    if normalize_arabic_columns:
        for col in columns:
            keys[col] = keys[col].map(lambda v: normalize_arabic(v) if isinstance(v, str) else v)
    return frame.loc[keys.duplicated(keep=keep)].copy()
