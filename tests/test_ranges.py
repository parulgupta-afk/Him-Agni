from him_agni.config import load_config
from him_agni.providers.sample import SampleProvider

def test_ranges():
    c = load_config()
    d = SampleProvider().ingest("2026-08-10", c)["data"]
    for k in ("ndvi", "ndwi", "nbr"):
        assert d[k].min() >= -1.00001
        assert d[k].max() <= 1.00001
    assert (d["wind_speed"] >= 0).all()
    assert d["fire_confidence"].min() >= 0
    assert d["fire_confidence"].max() <= 1
