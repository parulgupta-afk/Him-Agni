# Phase 1 status

## Foundation included

- ROI and grid configuration
- sample provider
- provider abstraction
- GEE collection definitions
- NDVI/NDWI/NBR
- VV/VH/VV-VH
- HCHO/NO2/CO
- SRTM terrain variables
- provenance metadata
- basic scientific tests

## Remaining before LIVE Phase 1 is complete

1. Materialize GEE images into rasters.
2. Add real ERA5/ERA5-Land or IMDAA weather ingestion.
3. Add real MODIS/VIIRS active-fire ingestion (and an approved INSAT feed if used).
4. Add real OpenAQ/CPCB-compatible ground-station ingestion.
5. Implement explicit common-grid reprojection/resampling.
6. Add source-specific QA masks and valid-pixel fractions.
7. Build canonical xarray/NetCDF/Zarr cube.
8. Add integration tests against a small real acquisition.
9. Add retry/backoff and structured logging.
10. Keep large raw data outside Git.

This package is therefore a stronger Phase-1 foundation, not a claim that all live providers are already complete.
