# GEE layer

The live adapter currently defines daily processing for:
- Sentinel-2 SR Harmonized: cloud-masked NDVI, NDWI, NBR
- Sentinel-1 GRD: VV, VH and VV-VH
- Sentinel-5P: HCHO, NO2, CO
- SRTM: elevation, slope, aspect

Authentication is intentionally not stored in the repository.

**Important:** these functions currently return Earth Engine server-side images. Before calling Phase 1 LIVE complete, implement explicit export/download materialization and canonical-grid resampling. Do not silently substitute sample data for failed live acquisition.
