from __future__ import annotations
from dataclasses import dataclass
from datetime import datetime, timezone
import html
import json
from pathlib import Path
from typing import Any
import pandas as pd

@dataclass
class ProfileReport:
    generated_at_utc: str
    rows: int
    columns: int
    duplicate_rows: int
    column_profiles: list[dict[str, Any]]

    def to_dict(self) -> dict[str, Any]:
        return {"generated_at_utc": self.generated_at_utc, "rows": self.rows,
                "columns": self.columns, "duplicate_rows": self.duplicate_rows,
                "column_profiles": self.column_profiles}

    def to_json(self, path: str | Path | None = None) -> str:
        result = json.dumps(self.to_dict(), ensure_ascii=False, indent=2, default=str)
        if path is not None:
            Path(path).write_text(result, encoding="utf-8")
        return result

    def to_html(self, path: str | Path | None = None) -> str:
        rows = []
        for item in self.column_profiles:
            rows.append("<tr><td>" + html.escape(str(item["column"])) + "</td><td>" +
                html.escape(str(item["dtype"])) + "</td><td>" +
                str(item["missing_count"]) + "</td><td>" +
                f'{item["missing_percent"]:.2f}%' + "</td><td>" +
                str(item["unique_count"]) + "</td></tr>")
        document = """<!doctype html><html lang="en"><meta charset="utf-8">
<title>ArabData quality report</title>
<style>body{font:15px system-ui,sans-serif;max-width:1100px;margin:40px auto;padding:0 20px;color:#20242b}
table{border-collapse:collapse;width:100%}th,td{padding:10px;border-bottom:1px solid #ddd;text-align:left}
th{background:#f3f5f7}</style><body><h1>ArabData quality report</h1>
<p>Generated: """ + html.escape(self.generated_at_utc) + f"""</p>
<p><b>Rows:</b> {self.rows} &nbsp; <b>Columns:</b> {self.columns}
&nbsp; <b>Duplicate rows:</b> {self.duplicate_rows}</p>
<table><thead><tr><th>Column</th><th>Type</th><th>Missing</th>
<th>Missing %</th><th>Unique</th></tr></thead><tbody>""" + "".join(rows) + """
</tbody></table></body></html>"""
        if path is not None:
            Path(path).write_text(document, encoding="utf-8")
        return document

class DataProfiler:
    def __init__(self, frame: pd.DataFrame):
        if not isinstance(frame, pd.DataFrame):
            raise TypeError("frame must be a pandas DataFrame")
        self.frame = frame.copy()

    def profile(self) -> ProfileReport:
        profiles = []
        count = len(self.frame)
        for column in self.frame.columns:
            series = self.frame[column]
            missing = int(series.isna().sum())
            profiles.append({"column": str(column), "dtype": str(series.dtype),
                "missing_count": missing,
                "missing_percent": missing / count * 100 if count else 0.0,
                "unique_count": int(series.nunique(dropna=True))})
        return ProfileReport(datetime.now(timezone.utc).isoformat(timespec="seconds"),
            count, len(self.frame.columns), int(self.frame.duplicated().sum()), profiles)
