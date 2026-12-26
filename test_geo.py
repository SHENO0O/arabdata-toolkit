import pandas as pd
import pytest
from arabdata.geo import validate_coordinates

def test_coordinate_validation():
    frame = pd.DataFrame({"latitude": [30, 100, None], "longitude": [31, 20, 30]})
    assert validate_coordinates(frame).summary() == {
        "total_rows": 3, "valid_rows": 1, "invalid_rows": 2}

def test_bbox_validation():
    frame = pd.DataFrame({"latitude": [30, 24], "longitude": [31, 32]})
    assert validate_coordinates(frame, bbox=(29, 25, 32, 31)).summary()["valid_rows"] == 1

def test_invalid_bbox_raises():
    frame = pd.DataFrame({"latitude": [30], "longitude": [31]})
    with pytest.raises(ValueError):
        validate_coordinates(frame, bbox=(40, 30, 20, 10))
