from __future__ import annotations

import numpy as np


def assert_standard_grid(array: np.ndarray, expected_shape: tuple[int, int]) -> None:
    if array.shape != expected_shape:
        raise ValueError(f"Expected grid {expected_shape}, got {array.shape}")
