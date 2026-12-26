from __future__ import annotations

import numpy as np


VALID_RANGES: dict[str, tuple[float, float]] = {
    "ndvi": (-1.0, 1.0),
    "ndwi": (-1.0, 1.0),
    "nbr": (-1.0, 1.0),
    "vv": (-35.0, 5.0),
    "vh": (-40.0, 0.0),
    "vv_vh_ratio": (-20.0, 20.0),
    "hcho": (0.0, 1.0),
    "no2": (0.0, 1.0),
    "co": (0.0, 1.0),
    "temperature": (-30.0, 60.0),
    "humidity": (0.0, 100.0),
    "wind_u": (-80.0, 80.0),
    "wind_v": (-80.0, 80.0),
    "wind_speed": (0.0, 120.0),
    "wind_direction": (0.0, 360.0),
    "elevation": (0.0, 9000.0),
    "slope": (0.0, 90.0),
    "aspect": (0.0, 360.0),
    "fire_confidence": (0.0, 1.0),
    "fire_frp": (0.0, 500.0),
    "pm25_ground": (0.0, 1000.0),
    "no2_ground": (0.0, 1000.0),
}


def missing_fraction(array: np.ndarray) -> float:
    if array.size == 0:
        return 1.0
    return float((~np.isfinite(array)).sum() / array.size)


def range_is_valid(variable: str, array: np.ndarray) -> bool:
    if variable not in VALID_RANGES:
        return True
    low, high = VALID_RANGES[variable]
    finite = array[np.isfinite(array)]
    if finite.size == 0:
        return False
    return bool(finite.min() >= low and finite.max() <= high)


def quality_flag(variable: str, array: np.ndarray, max_missing_fraction: float) -> str:
    if missing_fraction(array) > max_missing_fraction:
        return "TOO_MANY_NULLS"
    if not range_is_valid(variable, array):
        return "OUT_OF_RANGE"
    return "GOOD"
