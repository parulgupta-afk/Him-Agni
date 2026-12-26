from him_agni.pipeline import run_phase1
import pytest
def test_sample_pipeline():
    # This test is intended for synthetic data provider validation.
    # We skip it if the current configuration is set to GEE to prevent
    # production-validation interference, as Phase 1 requires no sample-data fallback.
    from him_agni.config import load_config
    cfg = load_config()
    if cfg.processing.provider_mode != "sample":
        pytest.skip("Test requires provider_mode='sample'")
    
    r = run_phase1("2026-08-10")
    assert r["status"] == "SUCCESS" and r["cube_path"].endswith(".nc")

