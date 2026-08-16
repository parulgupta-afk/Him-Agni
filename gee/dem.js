var region = ee.Geometry.Rectangle([75.55, 30.35, 79.05, 33.30]);

var elevation = ee.Image('USGS/SRTMGL1_003').select('elevation').clip(region);
var terrain = ee.Terrain.products(elevation);

Export.image.toDrive({
  image: elevation.addBands(terrain.select(['slope', 'aspect'])),
  description: 'him_agni_srtm_terrain',
  region: region,
  scale: 30,
  maxPixels: 1e13
});
