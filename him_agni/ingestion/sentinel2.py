from __future__ import annotations

from pathlib import Path

import numpy as np

from him_agni.ingestion.base import LayerOutput, SampleIngestionJob


class Sentinel2Job(SampleIngestionJob):
    source = "Sentinel-2"

    def run(self, date: str, output_root: Path) -> list[LayerOutput]:
        rng = self._rng(date, self.source)
        lat_norm = (self.grid.lat - self.grid.lat.min()) / (self.grid.lat.max() - self.grid.lat.min())
        lon_norm = (self.grid.lon - self.grid.lon.min()) / (self.grid.lon.max() - self.grid.lon.min())

        red = 0.18 + 0.05 * lon_norm + rng.normal(0, 0.01, self.grid.shape)
        green = 0.25 + 0.04 * lat_norm + rng.normal(0, 0.01, self.grid.shape)
        nir = 0.55 + 0.20 * lat_norm - 0.05 * lon_norm + rng.normal(0, 0.015, self.grid.shape)
        swir = 0.32 + 0.10 * lon_norm - 0.08 * lat_norm + rng.normal(0, 0.012, self.grid.shape)

        ndvi = np.clip((nir - red) / (nir + red), -1, 1)
        ndwi = np.clip((green - nir) / (green + nir), -1, 1)
        nbr = np.clip((nir - swir) / (nir + swir), -1, 1)

        cloud_mask = rng.random(self.grid.shape) < 0.08
        cloud_percentage = float(cloud_mask.mean() * 100)
        outputs = []
        for variable, array in {"ndvi": ndvi, "ndwi": ndwi, "nbr": nbr}.items():
            masked = array.copy()
            masked[cloud_mask] = np.nan
            outputs.append(self._write_layer(output_root, date, self.source, variable, masked, cloud_percentage))
        return outputs
