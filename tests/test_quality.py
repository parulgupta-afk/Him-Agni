import numpy as np

from him_agni.quality.checks import missing_fraction, quality_flag, range_is_valid


def test_missing_fraction_handles_empty_nan_and_inf():
    assert missing_fraction(np.array([], dtype=np.float32)) == 1.0
    arr = np.array([1.0, np.nan, np.inf, 2.0], dtype=np.float32)
    assert missing_fraction(arr) == 0.5


def test_range_is_valid_and_quality_flag():
    good = np.array([[0.1, 0.2], [0.3, 0.4]], dtype=np.float32)
    assert range_is_valid("ndvi", good)
    assert quality_flag("ndvi", good, 0.5) == "GOOD"

    out_of_range = np.array([[1.5, 0.2]], dtype=np.float32)
    assert not range_is_valid("ndvi", out_of_range)
    assert quality_flag("ndvi", out_of_range, 0.5) == "OUT_OF_RANGE"

    too_many_nulls = np.array([[np.nan, np.nan, 0.2]], dtype=np.float32)
    assert quality_flag("ndvi", too_many_nulls, 0.5) == "TOO_MANY_NULLS"
