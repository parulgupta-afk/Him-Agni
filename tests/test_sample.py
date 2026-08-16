from him_agni.config import load_config
from him_agni.providers.sample import FEATURES, SampleProvider


def test_features_and_shape():
    c = load_config()
    result = SampleProvider().ingest("2026-08-10", c)
    d = result["data"]

    assert result["status"] == "SUCCESS"
    assert result["mode"] == "synthetic"
    assert set(d) == set(FEATURES)
    assert all(v.shape == (128, 128) for v in d.values())
