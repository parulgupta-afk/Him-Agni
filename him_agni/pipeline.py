from .alignment.temporal import parse_daily_date
from .config import load_config
from .providers.factory import build_providers
from .cube.builder import build_daily_cube
from .provenance.metadata import write_run_metadata


def run_phase1(date=None):
    cfg = load_config()
    date = date or cfg.processing.default_date
    parse_daily_date(date)
    providers = build_providers(cfg)
    outputs, failed = {}, []
    for provider in providers:
        try:
            result = provider.ingest(date, cfg)
            outputs[provider.name] = result
            if result.get("status") == "FAILED":
                failed.append(provider.name)
        except Exception as exc:
            failed.append(provider.name)
            outputs[provider.name] = {"status": "FAILED",
                                      "mode": provider.name,
                                      "error": str(exc)}
    cube_path = build_daily_cube(date, outputs, cfg)
    metadata_path = write_run_metadata(date, outputs, cfg)
    return {"status": "FAILED" if failed else "SUCCESS",
            "cube_path": str(cube_path),
            "metadata_path": str(metadata_path),
            "failed_jobs": failed}

