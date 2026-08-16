from __future__ import annotations

from pathlib import Path

import numpy as np

from him_agni.alignment.spatial import assert_standard_grid
from him_agni.config import AppConfig
from him_agni.ingestion.base import LayerOutput
from him_agni.io import ensure_dir, load_array, save_json


CANONICAL_VARIABLES = [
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


def build_daily_cube(
    config: AppConfig,
    date: str,
    outputs: list[LayerOutput],
    output_root: Path,
) -> Path:
    expected_shape = (config.grid.height, config.grid.width)
    by_variable = {output.variable: output for output in outputs}
    layers = []
    missing = []
    for variable in CANONICAL_VARIABLES:
        output = by_variable.get(variable)
        if output is None:
            missing.append(variable)
            layers.append(np.full(expected_shape, np.nan, dtype="float32"))
            continue
        array = load_array(output.array_path)
        assert_standard_grid(array, expected_shape)
        layers.append(array.astype("float32"))

    cube = np.stack(layers, axis=0)
    cube_dir = ensure_dir(output_root / "cubes")
    cube_path = cube_dir / f"{config.region.name}_{date}.npz"
    np.savez_compressed(cube_path, cube=cube, variables=np.array(CANONICAL_VARIABLES))
    save_json(
        cube_dir / f"{config.region.name}_{date}_metadata.json",
        {
            "region": config.region.name,
            "date": date,
            "shape": list(cube.shape),
            "layout": "channels,height,width",
            "variables": CANONICAL_VARIABLES,
            "missing_variables": missing,
            "processing_version": config.processing.processing_version,
        },
    )
    return cube_path
