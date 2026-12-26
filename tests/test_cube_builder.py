from dataclasses import replace
from pathlib import Path

import numpy as np
import pytest

from him_agni.config import PathsConfig, load_config
from him_agni.cube.builder import REQUIRED_PHASE1_VARIABLES, build_daily_cube


def _temp_cfg(tmp_path: Path):
    cfg = load_config()
    return replace(
        cfg,
        paths=PathsConfig(output_dir=str(tmp_path), sample_dir=cfg.paths.sample_dir),
    )


def test_build_daily_cube_rejects_missing_gee_variables(tmp_path: Path):
    cfg = _temp_cfg(tmp_path)
    outputs = {
        "gee": {
            "status": "SUCCESS",
            "sources": {
                "sentinel1": {"status": "NO_DATA", "reason": "No S1 imagery found"},
                "srtm": {
                    "status": "SUCCESS",
                    "data": {
                        "bands": ["elevation", "slope", "aspect"],
                        "data": np.zeros((3, cfg.grid.height, cfg.grid.width), dtype=np.float32),
                    },
                },
            },
        }
    }
    with pytest.raises(RuntimeError, match="required variables"):
        build_daily_cube("2026-08-10", outputs, cfg)


def test_build_daily_cube_succeeds_for_complete_gee_outputs(tmp_path: Path):
    cfg = _temp_cfg(tmp_path)
    bands = list(REQUIRED_PHASE1_VARIABLES)
    outputs = {
        "gee": {
            "status": "SUCCESS",
            "sources": {
                "all": {
                    "status": "SUCCESS",
                    "data": {
                        "bands": bands,
                        "data": np.zeros(
                            (len(bands), cfg.grid.height, cfg.grid.width),
                            dtype=np.float32,
                        ),
                    },
                }
            },
        }
    }
    path = build_daily_cube("2026-08-10", outputs, cfg)
    assert path.exists() and path.suffix == ".nc"


def test_build_daily_cube_raises_when_no_provider_succeeds(tmp_path: Path):
    cfg = _temp_cfg(tmp_path)
    with pytest.raises(RuntimeError, match="No successful provider"):
        build_daily_cube("2026-08-10", {"gee": {"status": "FAILED"}}, cfg)
