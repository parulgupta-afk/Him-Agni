def _roi(ee, cfg):
    b = cfg["region"]["bbox"]
    return ee.Geometry.Rectangle([b["min_lon"], b["min_lat"], b["max_lon"], b["max_lat"]])

def _daily(ee, collection, date, roi):
    start = ee.Date(date)
    return collection.filterBounds(roi).filterDate(start, start.advance(1, "day"))

def _s2_mask(image):
    scl = image.select("SCL")
    mask = scl.neq(3).And(scl.neq(8)).And(scl.neq(9)).And(scl.neq(10))
    return image.updateMask(mask)

def _sentinel2(ee, date, roi):
    col = _daily(ee, ee.ImageCollection("COPERNICUS/S2_SR_HARMONIZED"), date, roi).map(_s2_mask)
    image = col.median().clip(roi)
    ndvi = image.normalizedDifference(["B8", "B4"]).rename("ndvi")
    ndwi = image.normalizedDifference(["B3", "B8"]).rename("ndwi")
    nbr = image.normalizedDifference(["B8", "B12"]).rename("nbr")
    return ndvi.addBands(ndwi).addBands(nbr)

def _sentinel1(ee, date, roi):
    col = _daily(ee, ee.ImageCollection("COPERNICUS/S1_GRD"), date, roi)
    col = col.filter(ee.Filter.eq("instrumentMode", "IW"))
    image = col.median().clip(roi)
    vv, vh = image.select("VV"), image.select("VH")
    return vv.rename("vv").addBands(vh.rename("vh")).addBands(vv.subtract(vh).rename("vv_vh_ratio"))

def _sentinel5p(ee, date, roi):
    datasets = [
        ("hcho", "COPERNICUS/S5P/OFFL/L3_HCHO"),
        ("no2", "COPERNICUS/S5P/OFFL/L3_NO2"),
        ("co", "COPERNICUS/S5P/OFFL/L3_CO"),
    ]
    out = None
    start = ee.Date(date)
    end = start.advance(1, "day")
    for name, ds in datasets:
        image = ee.ImageCollection(ds).filterBounds(roi).filterDate(start, end).mean().clip(roi)
        image = image.select(0).rename(name)
        out = image if out is None else out.addBands(image)
    return out

def _srtm(ee, roi):
    dem = ee.Image("USGS/SRTMGL1_003").select("elevation").clip(roi)
    terrain = ee.Terrain.products(dem)
    return dem.addBands(terrain.select(["slope", "aspect"]))

def ingest_all(ee, date, cfg):
    roi = _roi(ee, cfg)
    return {
        "status": "SUCCESS",
        "mode": "gee",
        "date": date,
        "roi": roi,
        "images": {
            "sentinel2": _sentinel2(ee, date, roi),
            "sentinel1": _sentinel1(ee, date, roi),
            "sentinel5p": _sentinel5p(ee, date, roi),
            "terrain": _srtm(ee, roi),
        },
    }
