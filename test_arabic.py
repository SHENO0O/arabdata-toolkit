import pytest
from arabdata.arabic import normalize_arabic

def test_removes_diacritics_and_tatweel():
    assert normalize_arabic("مُحَافَظَةُ الـقَاهِرَة") == "محافظة القاهرة"

def test_normalizes_alef_and_yaa():
    assert normalize_arabic("إلى آفاق") == "الي افاق"

def test_collapses_whitespace():
    assert normalize_arabic("  القاهرة   الكبرى  ") == "القاهرة الكبري"

def test_rejects_non_string():
    with pytest.raises(TypeError):
        normalize_arabic(None)
