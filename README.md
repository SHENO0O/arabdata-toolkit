# ArabData Toolkit

Open-source Python utilities and a Streamlit dashboard for data quality, Arabic text normalization, duplicate detection, and geographic coordinate checks.

## Features
- Conservative Arabic normalization (diacritics, tatweel, alef/yaa variants, whitespace).
- Duplicate detection, optionally using normalized Arabic keys.
- Dataset profiling: dimensions, types, missingness, unique values, duplicate rows.
- Latitude/longitude validation and optional bounding-box checks.
- JSON and HTML reports.
- Optional local Streamlit dashboard for CSV files.

## Install

Python 3.10+.

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -e ".[dev,dashboard]"
```

## CLI

```bash
arabdata profile examples/arabic_places_sample.csv --out report.html --json report.json
arabdata normalize "مُحَافَظَةُ القَاهِرَة"
streamlit run dashboard/app.py
```

## Python API

```python
import pandas as pd
from arabdata import DataProfiler
from arabdata.arabic import normalize_arabic
from arabdata.geo import validate_coordinates

print(normalize_arabic("مُحَافَظَةُ القَاهِرَة"))
df = pd.read_csv("examples/arabic_places_sample.csv")
report = DataProfiler(df).profile()
report.to_html("report.html")
checks = validate_coordinates(df)
print(checks.summary())
```

## Normalization policy

Normalization is a matching aid, not translation or entity resolution. It does not infer missing values. Preserve original text and review collisions before merging records. By default it removes diacritics and tatweel, normalizes common alef/yaa variants, and collapses whitespace.

## Privacy

Processing is local. The package does not upload datasets or make network requests. The included CSV is synthetic and is not an official gazetteer.

## Development

```bash
pip install -e ".[dev]"
pytest
ruff check .
```

See [CONTRIBUTING.md](CONTRIBUTING.md), [docs/DESIGN.md](docs/DESIGN.md), and [LICENSE](LICENSE).

## Roadmap
- [x] Arabic normalization MVP
- [x] Profiling and duplicate detection
- [x] Coordinate range and bounding-box validation
- [x] JSON/HTML reports
- [x] Streamlit dashboard MVP
- [ ] Community-reviewed normalization profiles
- [ ] Benchmarks on openly licensed datasets
- [ ] Administrative-boundary validation
