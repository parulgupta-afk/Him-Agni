from pathlib import Path
import json
from datetime import datetime, timezone

def write_run_metadata(date, outputs, cfg):
    outdir = Path(cfg["paths"]["output_dir"])
    outdir.mkdir(parents=True, exist_ok=True)
    path = outdir / f"{cfg['region']['name']}_{date}_metadata.json"

    payload = {
        "region": cfg["region"]["name"],
        "date": date,
        "processing_version": cfg["processing"]["processing_version"],
        "created_at_utc": datetime.now(timezone.utc).isoformat(),
        "providers": {
            name: {"status": result.get("status"), "mode": result.get("mode")}
            for name, result in outputs.items()
        },
    }
    path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return path
