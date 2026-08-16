import requests
from rasterio.io import MemoryFile

def _roi(ee,cfg):
    b=cfg.region.bbox
    return ee.Geometry.Rectangle([b.min_lon,b.min_lat,b.max_lon,b.max_lat],
                                 proj=cfg.region.crs, geodesic=False)

def _daily(ee,collection,date,roi):
    s=ee.Date(date)
    return collection.filterBounds(roi).filterDate(s,s.advance(1,"day"))

def _s2_mask(image):
    scl=image.select("SCL")
    return image.updateMask(scl.neq(3).And(scl.neq(8)).And(scl.neq(9)).And(scl.neq(10)))

def _sentinel2(ee,date,roi):
    col=_daily(ee,ee.ImageCollection("COPERNICUS/S2_SR_HARMONIZED"),date,roi).map(_s2_mask)
    im=col.median().clip(roi)
    return ee.Image.cat([im.normalizedDifference(["B8","B4"]).rename("ndvi"),
                          im.normalizedDifference(["B3","B8"]).rename("ndwi"),
                          im.normalizedDifference(["B8","B12"]).rename("nbr")])

def _sentinel1(ee,date,roi):
    col=_daily(ee,ee.ImageCollection("COPERNICUS/S1_GRD"),date,roi)
    im=col.filter(ee.Filter.eq("instrumentMode","IW")).median().clip(roi)
    vv,vh=im.select("VV"),im.select("VH")
    return ee.Image.cat([vv.rename("vv"),vh.rename("vh"),vv.subtract(vh).rename("vv_vh_ratio")])

def _sentinel5p(ee,date,roi):
    specs=[("hcho","COPERNICUS/S5P/OFFL/L3_HCHO"),
           ("no2","COPERNICUS/S5P/OFFL/L3_NO2"),
           ("co","COPERNICUS/S5P/OFFL/L3_CO")]
    s=ee.Date(date); e=s.advance(1,"day"); imgs=[]
    for name,ds in specs:
        imgs.append(ee.ImageCollection(ds).filterBounds(roi).filterDate(s,e).mean().clip(roi).select(0).rename(name))
    return ee.Image.cat(imgs)

def _srtm(ee,roi):
    dem=ee.Image("USGS/SRTMGL1_003").select("elevation").clip(roi)
    t=ee.Terrain.products(dem)
    return ee.Image.cat([dem.rename("elevation"),t.select("slope"),t.select("aspect")])

def _materialize(ee,image,date,cfg):
    b=cfg.region.bbox
    region=[[b.min_lon,b.min_lat],[b.max_lon,b.min_lat],
            [b.max_lon,b.max_lat],[b.min_lon,b.max_lat]]
    url=image.getDownloadURL({"name":f"him_agni_{date}",
                              "region":region,
                              "crs":cfg.grid.crs,
                              "dimensions":[cfg.grid.width,cfg.grid.height],
                              "format":"GEO_TIFF"})
    r=requests.get(url,timeout=300); r.raise_for_status()
    with MemoryFile(r.content) as mem:
        with mem.open() as src:
            return {"bands": list(src.descriptions), "data": src.read(),
                    "transform": src.transform, "crs": str(src.crs) if src.crs else cfg.grid.crs}

def ingest_all(ee,date,cfg):
    roi=_roi(ee,cfg)
    sources={"sentinel2":_materialize(ee,_sentinel2(ee,date,roi),date,cfg),
             "sentinel1":_materialize(ee,_sentinel1(ee,date,roi),date,cfg),
             "sentinel5p":_materialize(ee,_sentinel5p(ee,date,roi),date,cfg),
             "srtm":_materialize(ee,_srtm(ee,roi),date,cfg)}
    return {"status":"SUCCESS","mode":"gee_live","date":date,"sources":sources}
