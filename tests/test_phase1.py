from __future__ import annotations

import json
from pathlib import Path

import numpy as np

from him_agni.config import load_config
from him_agni.data_cube.builder import CANONICAL_VARIABLES, build_daily_cube
from him_agni.ingestion.runner import run_jobs
from him_agni.quality.checks import range_is_valid


def test_phase1_jobs_and_cube(tmp_path: Path) -> None:
    config = load_config()
    date = "2026-08-10"
    results = run_jobs(config, date, tmp_path)

    assert all(result.status == "SUCCESS" for result in results)
    outputs = [output for result in results for output in result.outputs]
    assert {output.variable for output in outputs} == set(CANONICAL_VARIABLES)

    for output in outputs:
        array = np.load(output.array_path)
        metadata = json.loads(output.metadata_path.read_text(encoding="utf-8"))
        assert array.shape == (128, 128)
        assert metadata["region"] == "himachal_pradesh"
        assert metadata["date"] == date
        assert metadata["crs"] == "EPSG:4326"
        assert metadata["quality"] == "PASS"
        assert metadata["missing_fraction"] <= config.quality.max_missing_fraction
        assert range_is_valid(output.variable, array)

    cube_path = build_daily_cube(config, date, outputs, tmp_path)
    cube_file = np.load(cube_path)
    cube = cube_file["cube"]
    variables = cube_file["variables"].tolist()

    assert variables == CANONICAL_VARIABLES
    assert cube.shape == (len(CANONICAL_VARIABLES), 128, 128)
    assert np.isfinite(cube).mean() > 0.95


def test_retryable_job_results_are_independent(tmp_path: Path) -> None:
    config = load_config()
    results = run_jobs(config, "2026-08-10", tmp_path)
    by_name = {result.job: result for result in results}

    assert by_name["Sentinel-2"].status == "SUCCESS"
    assert by_name["Sentinel-5P"].status == "SUCCESS"
    assert len(by_name["Sentinel-2"].outputs) == 3
    assert len(by_name["Sentinel-5P"].outputs) == 3
