from him_agni.pipeline import run_phase1
def test_sample_pipeline():
    r=run_phase1("2026-08-10")
    assert r["status"]=="SUCCESS" and r["cube_path"].endswith(".nc")
