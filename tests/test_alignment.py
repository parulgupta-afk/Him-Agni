from datetime import date

import numpy as np
import pytest

from him_agni.alignment.spatial import assert_standard_grid
from him_agni.alignment.temporal import parse_daily_date


def test_parse_daily_date_valid_and_invalid():
    assert parse_daily_date("2026-08-10") == date(2026, 8, 10)
    with pytest.raises(ValueError):
        parse_daily_date("20260810")
    with pytest.raises(ValueError):
        parse_daily_date("../etc/passwd")


def test_assert_standard_grid_valid_and_invalid():
    assert_standard_grid(np.zeros((4, 4), dtype=np.float32), (4, 4))
    with pytest.raises(ValueError, match="2D"):
        assert_standard_grid(np.zeros((1, 4, 4), dtype=np.float32), (4, 4))
    with pytest.raises(ValueError, match="Expected grid"):
        assert_standard_grid(np.zeros((3, 4), dtype=np.float32), (4, 4))
