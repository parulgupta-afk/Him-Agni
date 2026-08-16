from __future__ import annotations

from pathlib import Path

import numpy as np

from him_agni.ingestion.base import LayerOutput, SampleIngestionJob


class Sentinel5PJob(SampleIngestionJob):
    source = "Sentinel-5P"

    def run(self, date: str, output_root: Path) -> list[LayerOutput]:
        rng = self._rng(date, self.source)
        valley = np.exp(-((self.grid.lat - 31.6) ** 2 + (self.grid.lon - 77.2) ** 2) / 0.6)
        hcho = np.clip(0.08 + 0.15 * valley + rng.normal(0, 0.01, self.grid.shape), 0, 1)
        no2 = np.clip(0.05 + 0.12 * valley + rng.normal(0, 0.008, self.grid.shape), 0, 1)
        co = np.clip(0.10 + 0.10 * valley + rng.normal(0, 0.01, self.grid.shape), 0, 1)
        return [
            self._write_layer(output_root, date, self.source, "hcho", hcho),
            self._write_layer(output_root, date, self.source, "no2", no2),
            self._write_layer(output_root, date, self.source, "co", co),
        ]
