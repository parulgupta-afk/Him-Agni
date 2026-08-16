# Him-Agni Phase 1 — Updated

Live GEE mode:
- Sentinel-2 SR Harmonized -> NDVI, NDWI, NBR
- Sentinel-1 GRD -> VV, VH, VV/VH
- Sentinel-5P OFFL L3 -> HCHO, NO2, CO
- SRTM -> elevation, slope, aspect

Synthetic mode is only for tests.

Not yet live: ERA5/IMDAA, MODIS/VIIRS, INSAT-3DS operational feed, CPCB/OpenAQ.

## Install
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt

## Test
pytest
python -m him_agni.cli run-phase1 --date 2026-08-10

## Start API server
uvicorn him_agni.api:app --reload

Open http://127.0.0.1:8000/docs

Endpoints:
GET /health
GET /config
POST /phase1/run?date=2026-08-10
GET /cube/{date}

## Live GEE
earthengine authenticate

Set provider_mode: gee and gee_project in config/regions.yaml, then:
python -m him_agni.cli run-phase1 --date 2026-08-10

The live path materializes a common 128x128 GeoTIFF from GEE and writes a NetCDF cube.
Do not commit credentials or large live rasters.
