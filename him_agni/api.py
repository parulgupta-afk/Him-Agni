from pathlib import Path
from dataclasses import asdict
from fastapi import FastAPI, HTTPException
from .alignment.temporal import parse_daily_date
from .config import load_config
from .pipeline import run_phase1

app = FastAPI(title="Him-Agni Phase 1 API", version="0.2.0")

@app.get("/health")
def health():
    return {"status": "ok", "service": "him-agni-phase1"}

@app.get("/config")
def config():
    c = load_config()
    return {"region": asdict(c.region), "grid": asdict(c.grid),
            "provider_mode": c.processing.provider_mode}

@app.post("/phase1/run")
def run(date: str | None = None):
    if date is not None:
        try:
            parse_daily_date(date)
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc))
    try:
        return run_phase1(date)
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))

@app.get("/cube/{date}")
def cube(date: str):
    try:
        parse_daily_date(date)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))
    c = load_config()
    path = Path(c.paths.output_dir) / f"{c.region.name}_{date}.nc"
    if not path.exists():
        raise HTTPException(status_code=404, detail="Cube not found")
    return {"date": date, "path": str(path)}
