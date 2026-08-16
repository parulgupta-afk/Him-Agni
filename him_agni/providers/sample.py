import numpy as np
from .base import BaseProvider

FEATURES = [
    "ndvi","ndwi","nbr","vv","vh","vv_vh_ratio",
    "hcho","no2","co","temperature","humidity","wind_u","wind_v",
    "wind_speed","wind_direction","elevation","slope","aspect",
    "fire_confidence","fire_frp"
]

class SampleProvider(BaseProvider):
    name = "sample"

    def ingest(self, date, cfg):
        h, w = cfg["grid"]["height"], cfg["grid"]["width"]
        seed = sum(map(ord, str(date))) % (2**32 - 1)
        rng = np.random.default_rng(seed)
        d = {f: rng.random((h, w), dtype=np.float32) for f in FEATURES}

        for k in ("ndvi", "ndwi", "nbr"):
            d[k] = d[k] * 2 - 1
        d["vv"] = -25 + d["vv"] * 25
        d["vh"] = -30 + d["vh"] * 30
        d["vv_vh_ratio"] = d["vv"] - d["vh"]
        d["hcho"] *= 1e16
        d["no2"] *= 1e16
        d["co"] *= 0.05
        d["temperature"] = 10 + d["temperature"] * 30
        d["humidity"] *= 100
        d["wind_u"] = d["wind_u"] * 20 - 10
        d["wind_v"] = d["wind_v"] * 20 - 10
        d["wind_speed"] = np.sqrt(d["wind_u"]**2 + d["wind_v"]**2)
        d["wind_direction"] = (np.degrees(np.arctan2(d["wind_u"], d["wind_v"])) + 360) % 360
        d["elevation"] *= 4500
        d["slope"] *= 60
        d["aspect"] *= 360
        d["fire_frp"] *= 500
        return {"status": "SUCCESS", "mode": "sample", "data": d}
