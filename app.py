from pathlib import Path
import sys
import json
import pandas as pd
import streamlit as st

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from arabdata.profiler import DataProfiler
from arabdata.geo import validate_coordinates

st.set_page_config(page_title="ArabData Toolkit", page_icon="🧭", layout="wide")
st.title("🧭 ArabData Toolkit")
st.caption("Local-first data quality checks for Arabic and geospatial datasets.")
uploaded = st.file_uploader("Upload a CSV file", type=["csv"])
if uploaded is None:
    st.info("Upload a CSV to generate a quality profile. Processing stays in this app session.")
    st.stop()
try:
    frame = pd.read_csv(uploaded)
except Exception as exc:
    st.error(f"Could not read CSV: {exc}")
    st.stop()
report = DataProfiler(frame).profile()
a, b, c = st.columns(3)
a.metric("Rows", f"{report.rows:,}")
b.metric("Columns", report.columns)
c.metric("Duplicate rows", f"{report.duplicate_rows:,}")
st.subheader("Column quality")
st.dataframe(pd.DataFrame(report.column_profiles), use_container_width=True, hide_index=True)
st.subheader("Coordinate validation (optional)")
cols = list(frame.columns)
if len(cols) >= 2:
    x, y = st.columns(2)
    lat = x.selectbox("Latitude column", cols, index=cols.index("latitude") if "latitude" in cols else 0)
    lon = y.selectbox("Longitude column", cols, index=cols.index("longitude") if "longitude" in cols else min(1, len(cols)-1))
    if st.button("Validate coordinates"):
        try:
            result = validate_coordinates(frame, latitude=lat, longitude=lon)
            st.write(result.summary())
            if not result.invalid_rows.empty:
                st.dataframe(result.invalid_rows, use_container_width=True)
        except (KeyError, ValueError) as exc:
            st.error(str(exc))
st.download_button("Download JSON report",
    data=json.dumps(report.to_dict(), ensure_ascii=False, indent=2),
    file_name="arabdata-report.json", mime="application/json")
