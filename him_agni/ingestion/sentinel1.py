from __future__ import annotations

from pathlib import Path

import numpy as np

from him_agni.ingestion.base import LayerOutput, SampleIngestionJob


class Sentinel1Job(SampleIngestionJob):
    source = "Sentinel-1"

    def run(self, date: str, output_root: Path) -> list[LayerOutput]:
        rng = self._rng(date, self.source)
        terrain_signal = np.sin(self.grid.lat * 3.0) + np.cos(self.grid.lon * 2.0)
        vv = np.clip(-12.0 + terrain_signal + rng.normal(0, 0.8, self.grid.shape), -35, 5)
        vh = np.clip(-18.0 + 0.7 * terrain_signal + rng.normal(0, 0.9, self.grid.shape), -40, 0)
        ratio = np.clip(vv - vh, -20, 20)
        return [
            self._write_layer(output_root, date, self.source, "vv", vv),
            self._write_layer(output_root, date, self.source, "vh", vh),
            self._write_layer(output_root, date, self.source, "vv_vh_ratio", ratio),
        ]
