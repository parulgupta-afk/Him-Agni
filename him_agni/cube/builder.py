from pathlib import Path

import numpy as np
from scipy.io import netcdf_file


def build_daily_cube(date, outputs, cfg):
    outdir = Path(cfg.paths.output_dir)
    outdir.mkdir(parents=True, exist_ok=True)

    path = outdir / f"{cfg.region.name}_{date}.nc"
    arrays = {}

    required = [
        "ndvi",
        "ndwi",
        "nbr",
        "vv",
        "vh",
        "vv_vh_ratio",
        "hcho",
        "no2",
        "co",
        "elevation",
        "slope",
        "aspect",
    ]

    mode = "unknown"

    if (
        "sample" in outputs
        and outputs["sample"].get("status") == "SUCCESS"
    ):
        arrays = outputs["sample"]["data"]
        mode = "synthetic"

    elif outputs.get("gee", {}).get("status") == "SUCCESS":
        mode = "gee_live"

        for provider_output in outputs["gee"]["sources"].values():
            if provider_output.get("status") != "SUCCESS":
                continue

            src = provider_output["data"]

            for band, arr in zip(src["bands"], src["data"]):
                arrays[band] = arr

        missing = [v for v in required if v not in arrays]

        if missing:
            raise RuntimeError(
                f"Phase 1 cube rejected: required variables "
                f"{missing} unavailable for {date}."
            )

    else:
        raise RuntimeError(
            "No successful provider output was available."
        )

    with netcdf_file(path, "w") as dataset:
        dataset.createDimension("y", cfg.grid.height)
        dataset.createDimension("x", cfg.grid.width)

        dataset.region = cfg.region.name
        dataset.date = date
        dataset.mode = mode
        dataset.crs = cfg.grid.crs
        dataset.grid_width = cfg.grid.width
        dataset.grid_height = cfg.grid.height
        dataset.processing_version = cfg.processing.processing_version

        for name, value in arrays.items():
            array = (
                value[0]
                if getattr(value, "ndim", 0) == 3
                else value
            )

            variable = dataset.createVariable(
                name,
                "f4",
                ("y", "x"),
            )

            variable[:] = np.asarray(
                array,
                dtype="float32",
            )

    return path

