# Him-Agni

Phase 1 builds the multi-sensor ingestion and geospatial data foundation for Him-Agni.

This repository currently includes:

- Configurable Himachal Pradesh ROI and 128 x 128 grid settings.
- Independently retryable ingestion jobs for Sentinel-2, Sentinel-1, Sentinel-5P, fire, weather, DEM, and CPCB/OpenAQ-style observations.
- Quality/provenance metadata for every standardized daily layer.
- Spatial and temporal alignment into a Him-Agni data cube.
- Google Earth Engine scripts for the satellite/terrain exports.
- Automated tests for shapes, ranges, metadata, and cube assembly.

The Python pipeline uses deterministic sample data by default so Phase 1 can be tested without live credentials. Live provider adapters can be added behind the same job interfaces.

## Quick Start

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m him_agni.cli run-phase1 --date 2026-08-10
pytest
```

Outputs are written under `data/`:

- `data/raw/`
- `data/processed/`
- `data/cubes/`
- `data/metadata/`

## Configuration

Edit `config/regions.yaml` to change the active region, bounding box, grid size, date, or provider mode.

## Phase 1 Definition Of Done

For one date and the Himachal Pradesh ROI, the pipeline can produce a standardized 128 x 128 daily cube with:

`ndvi`, `ndwi`, `nbr`, `vv`, `vh`, `vv_vh_ratio`, `hcho`, `no2`, `co`, `temperature`, `humidity`, `wind_u`, `wind_v`, `wind_speed`, `wind_direction`, `elevation`, `slope`, `aspect`, `fire_confidence`, `fire_frp`, `pm25_ground`, and `no2_ground`.
