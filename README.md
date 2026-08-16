# Him-Agni — Phase 1: Multi-Sensor Data Ingestion

This package is a clean Phase-1 foundation for Him-Agni.

It includes:
- configurable Himachal Pradesh ROI
- 128x128 daily grid definition
- provider abstraction
- deterministic sample mode
- Google Earth Engine collection definitions for Sentinel-2, Sentinel-1, Sentinel-5P and SRTM
- provenance metadata
- scientific range tests
- clear separation between satellite observations and ground-station observations

## Run sample mode

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
python -m him_agni.cli run-phase1 --date 2026-08-10
pytest
```

Sample mode is deliberately deterministic and is NOT scientific data.

## Live GEE mode

Authenticate Earth Engine in your own environment:

```bash
earthengine authenticate
```

Then set `provider_mode: gee` and your GEE/GCP project in `config/regions.yaml`.

Important: the current live adapter builds server-side Earth Engine images. It is a real collection-processing foundation, but live Phase 1 is NOT complete until those images are explicitly exported/downloaded and materialized into the canonical cube.

## Phase-1 target features

ndvi, ndwi, nbr, vv, vh, vv_vh_ratio, hcho, no2, co,
temperature, humidity, wind_u, wind_v, wind_speed, wind_direction,
elevation, slope, aspect, fire_confidence, fire_frp

Ground observations should remain point data until a later spatio-temporal collocation step.

## Scientific note

Sentinel-5P atmospheric observations are not direct surface AQI measurements. Surface-level prediction/validation belongs to later phases.
