from __future__ import annotations

from pathlib import Path

import numpy as np

from him_agni.ingestion.base import LayerOutput, SampleIngestionJob


class CpcbJob(SampleIngestionJob):
    source = "CPCB-OpenAQ"

    def run(self, date: str, output_root: Path) -> list[LayerOutput]:
        rng = self._rng(date, self.source)
        valley = np.exp(-((self.grid.lat - 31.4) ** 2 + (self.grid.lon - 77.0) ** 2) / 0.4)
        pm25 = np.clip(35.0 + 80.0 * valley + rng.normal(0, 2.5, self.grid.shape), 0, 1000)
        no2_ground = np.clip(18.0 + 45.0 * valley + rng.normal(0, 1.5, self.grid.shape), 0, 1000)
        return [
            self._write_layer(output_root, date, self.source, "pm25_ground", pm25),
            self._write_layer(output_root, date, self.source, "no2_ground", no2_ground),
        ]
