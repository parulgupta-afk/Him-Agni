import time

import requests
from rasterio.io import MemoryFile


def _download_bytes(url, timeout=300, retries=3, backoff=2.0):
    last_exc = None
    for attempt in range(retries):
        try:
            response = requests.get(url, timeout=timeout)
            response.raise_for_status()
            return response.content
        except requests.RequestException as exc:
            last_exc = exc
            if attempt < retries - 1:
                time.sleep(backoff * (2 ** attempt))
    raise last_exc


def _roi(ee, cfg):
    b = cfg.region.bbox
    return ee.Geometry.Rectangle(
        [b.min_lon, b.min_lat, b.max_lon, b.max_lat],
        proj=cfg.region.crs,
        geodesic=False,
    )


def _daily(ee, collection, date, roi):
    s = ee.Date(date)
    return collection.filterBounds(roi).filterDate(s, s.advance(1, "day"))


def _s2_mask(image):
    scl = image.select("SCL")
    return image.updateMask(
        scl.neq(3)
        .And(scl.neq(8))
        .And(scl.neq(9))
        .And(scl.neq(10))
    )


def _sentinel2(ee, date, roi):
    col = (
        _daily(
            ee,
            ee.ImageCollection("COPERNICUS/S2_SR_HARMONIZED"),
            date,
            roi,
        )
        .map(_s2_mask)
    )

    count = col.size().getInfo()

    if count == 0:
        return None

    im = col.median().clip(roi)

    return ee.Image.cat(
        [
            im.normalizedDifference(["B8", "B4"]).rename("ndvi"),
            im.normalizedDifference(["B3", "B8"]).rename("ndwi"),
            im.normalizedDifference(["B8", "B12"]).rename("nbr"),
        ]
    )


def _sentinel1(ee, date, roi):
    col = _daily(
        ee,
        ee.ImageCollection("COPERNICUS/S1_GRD"),
        date,
        roi,
    )

    col = col.filter(ee.Filter.eq("instrumentMode", "IW"))

    count = col.size().getInfo()

    if count == 0:
        return None

    im = col.median().clip(roi)

    vv = im.select("VV")
    vh = im.select("VH")

    return ee.Image.cat(
        [
            vv.rename("vv"),
            vh.rename("vh"),
            vv.subtract(vh).rename("vv_vh_ratio"),
        ]
    )


def _sentinel5p(ee, date, roi):
    specs = [
        ("hcho", "COPERNICUS/S5P/OFFL/L3_HCHO"),
        ("no2", "COPERNICUS/S5P/OFFL/L3_NO2"),
        ("co", "COPERNICUS/S5P/OFFL/L3_CO"),
    ]

    s = ee.Date(date)
    e = s.advance(1, "day")
    imgs = []

    for name, dataset in specs:
        col = (
            ee.ImageCollection(dataset)
            .filterBounds(roi)
            .filterDate(s, e)
        )

        count = col.size().getInfo()

        if count == 0:
            return None

        image = col.mean().clip(roi)

        imgs.append(
            image.select(0).rename(name)
        )

    return ee.Image.cat(imgs)


def _srtm(ee, roi):
    dem = (
        ee.Image("USGS/SRTMGL1_003")
        .select("elevation")
        .clip(roi)
    )

    terrain = ee.Terrain.products(dem)

    return ee.Image.cat(
        [
            dem.rename("elevation"),
            terrain.select("slope").rename("slope"),
            terrain.select("aspect").rename("aspect"),
        ]
    )


def _materialize(ee, image, date, cfg):
    b = cfg.region.bbox

    region = [
        [b.min_lon, b.min_lat],
        [b.max_lon, b.min_lat],
        [b.max_lon, b.max_lat],
        [b.min_lon, b.max_lat],
    ]

    # Preserve the canonical band names before downloading the GeoTIFF.
    band_names = image.bandNames().getInfo()

    url = image.getDownloadURL(
        {
            "name": f"him_agni_{date}",
            "region": region,
            "crs": cfg.grid.crs,
            "dimensions": [cfg.grid.width, cfg.grid.height],
            "format": "GEO_TIFF",
        }
    )

    content = _download_bytes(url, timeout=300)

    with MemoryFile(content) as mem:
        with mem.open() as src:
            return {
                "bands": band_names,
                "data": src.read(),
                "transform": src.transform,
                "crs": str(src.crs) if src.crs else cfg.grid.crs,
            }


def ingest_all(ee, date, cfg):
    roi = _roi(ee, cfg)
    results = {}

    # Sentinel-1
    s1_img = _sentinel1(ee, date, roi)

    if s1_img is None:
        results["sentinel1"] = {
            "status": "NO_DATA",
            "reason": "No S1 imagery found",
        }
    else:
        results["sentinel1"] = {
            "status": "SUCCESS",
            "data": _materialize(
                ee,
                s1_img,
                date,
                cfg,
            ),
        }

    # Sentinel-2
    s2_img = _sentinel2(ee, date, roi)

    if s2_img is None:
        results["sentinel2"] = {
            "status": "NO_DATA",
            "reason": "No S2 imagery found",
        }
    else:
        results["sentinel2"] = {
            "status": "SUCCESS",
            "data": _materialize(
                ee,
                s2_img,
                date,
                cfg,
            ),
        }

    # Sentinel-5P
    s5p_img = _sentinel5p(ee, date, roi)

    if s5p_img is None:
        results["sentinel5p"] = {
            "status": "NO_DATA",
            "reason": "No S5P imagery found",
        }
    else:
        results["sentinel5p"] = {
            "status": "SUCCESS",
            "data": _materialize(
                ee,
                s5p_img,
                date,
                cfg,
            ),
        }

    # SRTM
    srtm_img = _srtm(ee, roi)

    results["srtm"] = {
        "status": "SUCCESS",
        "data": _materialize(
            ee,
            srtm_img,
            date,
            cfg,
        ),
    }

    return {
        "status": "SUCCESS",
        "mode": "gee_live",
        "date": date,
        "sources": results,
    }