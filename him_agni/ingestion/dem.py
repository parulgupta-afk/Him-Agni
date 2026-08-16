from __future__ import annotations

from pathlib import Path

import numpy as np

from him_agni.ingestion.base import LayerOutput, SampleIngestionJob


class DemJob(SampleIngestionJob):
    source = "SRTM"

    def run(self, date: str, output_root: Path) -> list[LayerOutput]:
        lat_norm = (self.grid.lat - self.grid.lat.min()) / (self.grid.lat.max() - self.grid.lat.min())
        lon_norm = (self.grid.lon - self.grid.lon.min()) / (self.grid.lon.max() - self.grid.lon.min())
        elevation = np.clip(400 + 4200 * lat_norm + 800 * np.sin(lon_norm * np.pi * 4), 0, 9000)
        grad_y, grad_x = np.gradient(elevation)
        slope = np.clip(np.degrees(np.arctan(np.sqrt(grad_x**2 + grad_y**2) / 1000.0)), 0, 90)
        aspect = (np.degrees(np.arctan2(-grad_x, grad_y)) + 360.0) % 360.0
        return [
            self._write_layer(output_root, date, self.source, "elevation", elevation),
            self._write_layer(output_root, date, self.source, "slope", slope),
            self._write_layer(output_root, date, self.source, "aspect", aspect),
        ]
