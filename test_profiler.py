import json
import pandas as pd
from arabdata.profiler import DataProfiler

def test_profile_counts_and_json():
    report = DataProfiler(pd.DataFrame({"name": ["A", "A", None], "value": [1, 1, 2]})).profile()
    assert (report.rows, report.columns, report.duplicate_rows) == (3, 2, 1)
    assert json.loads(report.to_json())["column_profiles"][0]["missing_count"] == 1

def test_html_report_contains_title():
    report = DataProfiler(pd.DataFrame({"x": [1]})).profile()
    assert "ArabData quality report" in report.to_html()
