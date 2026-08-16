from __future__ import annotations

from pathlib import Path

import numpy as np

from him_agni.ingestion.base import LayerOutput, SampleIngestionJob


class WeatherJob(SampleIngestionJob):
    source = "ERA5-IMDAA"

    def run(self, date: str, output_root: Path) -> list[LayerOutput]:
        rng = self._rng(date, self.source)
        lat_norm = (self.grid.lat - self.grid.lat.min()) / (self.grid.lat.max() - self.grid.lat.min())
        temperature = np.clip(32.0 - 16.0 * lat_norm + rng.normal(0, 0.8, self.grid.shape), -30, 60)
        humidity = np.clip(45.0 + 25.0 * lat_norm + rng.normal(0, 3.0, self.grid.shape), 0, 100)
        wind_u = np.clip(2.5 + np.sin(self.grid.lon) + rng.normal(0, 0.3, self.grid.shape), -80, 80)
        wind_v = np.clip(1.0 + np.cos(self.grid.lat) + rng.normal(0, 0.3, self.grid.shape), -80, 80)
        wind_speed = np.sqrt(wind_u**2 + wind_v**2)
        wind_direction = (np.degrees(np.arctan2(wind_u, wind_v)) + 360.0) % 360.0
        return [
            self._write_layer(output_root, date, self.source, "temperature", temperature),
            self._write_layer(output_root, date, self.source, "humidity", humidity),
            self._write_layer(output_root, date, self.source, "wind_u", wind_u),
            self._write_layer(output_root, date, self.source, "wind_v", wind_v),
            self._write_layer(output_root, date, self.source, "wind_speed", wind_speed),
            self._write_layer(output_root, date, self.source, "wind_direction", wind_direction),
        ]
