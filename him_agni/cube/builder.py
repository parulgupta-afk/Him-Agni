from pathlib import Path
import numpy as np

def build_daily_cube(date, outputs, cfg):
    outdir = Path(cfg["paths"]["output_dir"])
    outdir.mkdir(parents=True, exist_ok=True)
    path = outdir / f"{cfg['region']['name']}_{date}.npz"

    sample = outputs.get("sample")
    if sample and sample.get("status") == "SUCCESS":
        np.savez_compressed(path, **sample["data"])
        return path

    raise RuntimeError(
        "Live GEE images are server-side objects. Materialize/export them before "
        "building the canonical local cube."
    )
