from him_agni.config import load_config
from him_agni.providers.sample import SampleProvider, FEATURES

def test_features_and_shape():
    c = load_config()
    d = SampleProvider().ingest("2026-08-10", c)["data"]
    assert set(d) == set(FEATURES)
    assert all(v.shape == (128, 128) for v in d.values())
