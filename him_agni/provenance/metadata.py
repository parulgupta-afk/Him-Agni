from pathlib import Path
import json
from datetime import datetime,timezone


def write_run_metadata(date, outputs, cfg):
    outdir = Path(cfg.paths.output_dir)
    outdir.mkdir(parents=True, exist_ok=True)
    path = outdir / f"{cfg.region.name}_{date}_metadata.json"
    providers_payload = {}
    for n, r in outputs.items():
        entry = {"status": r.get("status"), "mode": r.get("mode"), "error": r.get("error")}
        if isinstance(r.get("sources"), dict):
            entry["sources"] = {
                s: {"status": v.get("status"), "reason": v.get("reason")}
                for s, v in r["sources"].items()
            }
        providers_payload[n] = entry
    payload={"region":cfg.region.name,"date":date,
             "processing_version":cfg.processing.processing_version,
             "created_at_utc":datetime.now(timezone.utc).isoformat(),
             "providers":providers_payload}
    path.write_text(json.dumps(payload,indent=2),encoding="utf-8")
    return path
