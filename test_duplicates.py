import pandas as pd
import pytest
from arabdata.duplicates import find_duplicates

def test_finds_exact_duplicates():
    frame = pd.DataFrame({"name": ["A", "B", "A"]})
    assert find_duplicates(frame, ["name"]).index.tolist() == [2]

def test_finds_normalized_arabic_duplicates():
    frame = pd.DataFrame({"name": ["القاهرة", "القَاهِرَة"]})
    assert find_duplicates(frame, ["name"], normalize_arabic_columns=True).index.tolist() == [1]

def test_unknown_column_raises():
    with pytest.raises(KeyError):
        find_duplicates(pd.DataFrame({"x": [1]}), ["missing"])
