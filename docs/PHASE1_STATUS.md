# Phase 1 status

Implemented:
- Himachal ROI
- 128x128 grid
- synthetic test provider
- live GEE Sentinel-2
- live GEE Sentinel-1
- live GEE Sentinel-5P
- live GEE SRTM
- common-grid GEE materialization
- NetCDF cube
- provenance metadata
- FastAPI development server

Still required before claiming complete multi-source Phase 1:
- ERA5/ERA5-Land or IMDAA provider
- MODIS/VIIRS active-fire provider
- operational INSAT-3DS feed
- CPCB/OpenAQ ground provider
- source-specific QA/valid-pixel fractions
- better Sentinel-1 preprocessing/speckle filtering
- stronger Sentinel-5P QA
- retries/backoff
- scheduled ingestion
