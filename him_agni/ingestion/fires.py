from __future__ import annotations

from pathlib import Path

import numpy as np

from him_agni.ingestion.base import LayerOutput, SampleIngestionJob


class FireJob(SampleIngestionJob):
    source = "MODIS-INSAT"

    def run(self, date: str, output_root: Path) -> list[LayerOutput]:
        rng = self._rng(date, self.source)
        confidence = np.zeros(self.grid.shape)
        frp = np.zeros(self.grid.shape)
        for center_lat, center_lon, strength in [(31.2, 77.1, 0.91), (32.1, 76.4, 0.62)]:
            distance = (self.grid.lat - center_lat) ** 2 + (self.grid.lon - center_lon) ** 2
            blob = np.exp(-distance / 0.01)
            confidence = np.maximum(confidence, strength * blob)
            frp = np.maximum(frp, 45.0 * strength * blob)
        confidence = np.clip(confidence + rng.normal(0, 0.002, self.grid.shape), 0, 1)
        frp = np.clip(frp, 0, 500)
        return [
            self._write_layer(output_root, date, self.source, "fire_confidence", confidence),
            self._write_layer(output_root, date, self.source, "fire_frp", frp),
        ]
