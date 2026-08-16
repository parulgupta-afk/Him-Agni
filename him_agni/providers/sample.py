import numpy as np
from .base import BaseProvider

FEATURES = [
    "ndvi",
    "ndwi",
    "nbr",
    "vv",
    "vh",
    "vv_vh_ratio",
    "hcho",
    "no2",
    "co",
    "temperature",
    "humidity",
    "wind_u",
    "wind_v",
    "wind_speed",
    "wind_direction",
    "elevation",
    "slope",
    "aspect",
    "fire_confidence",
    "fire_frp",
    "pm25_ground",
    "no2_ground",
]


class SampleProvider(BaseProvider):
    name = "sample"

    def ingest(self, date, cfg):
        h, w = cfg.grid.height, cfg.grid.width
        rng = np.random.default_rng(sum(map(ord, str(date))) % (2**32 - 1))
        d = {f: rng.random((h, w), dtype=np.float32) for f in FEATURES}

        for k in ("ndvi", "ndwi", "nbr"):
            d[k] = d[k] * 2 - 1
        d["vv"] = -35 + d["vv"] * 40
        d["vh"] = -40 + d["vh"] * 40
        d["vv_vh_ratio"] = np.clip(d["vv"] - d["vh"], -20, 20)
        d["temperature"] = -30 + d["temperature"] * 90
        d["humidity"] *= 100
        d["wind_u"] = -80 + d["wind_u"] * 160
        d["wind_v"] = -80 + d["wind_v"] * 160
        d["wind_speed"] = np.sqrt(d["wind_u"] ** 2 + d["wind_v"] ** 2)
        d["wind_direction"] *= 360
        d["elevation"] *= 9000
        d["slope"] *= 90
        d["aspect"] *= 360
        d["fire_frp"] *= 500
        d["pm25_ground"] *= 1000
        d["no2_ground"] *= 1000

        return {"status": "SUCCESS", "mode": "synthetic", "data": d}
