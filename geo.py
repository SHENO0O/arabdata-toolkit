from __future__ import annotations
from dataclasses import dataclass
import pandas as pd

@dataclass(frozen=True)
class CoordinateCheck:
    total_rows: int
    valid_rows: int
    invalid_rows: pd.DataFrame

    def summary(self) -> dict[str, int]:
        return {"total_rows": self.total_rows, "valid_rows": self.valid_rows,
                "invalid_rows": len(self.invalid_rows)}

def validate_coordinates(frame: pd.DataFrame, *, latitude: str = "latitude",
                         longitude: str = "longitude",
                         bbox: tuple[float, float, float, float] | None = None) -> CoordinateCheck:
    """Check coordinate ranges. bbox order: (min_lon, min_lat, max_lon, max_lat)."""
    missing = [c for c in (latitude, longitude) if c not in frame.columns]
    if missing:
        raise KeyError(f"Missing coordinate columns: {missing}")
    lat = pd.to_numeric(frame[latitude], errors="coerce")
    lon = pd.to_numeric(frame[longitude], errors="coerce")
    valid = lat.between(-90, 90) & lon.between(-180, 180)
    if bbox is not None:
        min_lon, min_lat, max_lon, max_lat = bbox
        if min_lon > max_lon or min_lat > max_lat:
            raise ValueError("Invalid bbox: minimum values must not exceed maximum values")
        valid &= lon.between(min_lon, max_lon) & lat.between(min_lat, max_lat)
    return CoordinateCheck(len(frame), int(valid.sum()), frame.loc[~valid].copy())
