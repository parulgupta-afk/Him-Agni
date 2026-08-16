from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from him_agni.config import BBox, GridConfig


@dataclass(frozen=True)
class Grid:
    lat: np.ndarray
    lon: np.ndarray

    @property
    def shape(self) -> tuple[int, int]:
        return self.lat.shape


def make_grid(bbox: BBox, grid: GridConfig) -> Grid:
    lats = np.linspace(bbox.max_lat, bbox.min_lat, grid.height)
    lons = np.linspace(bbox.min_lon, bbox.max_lon, grid.width)
    lon2d, lat2d = np.meshgrid(lons, lats)
    return Grid(lat=lat2d, lon=lon2d)
