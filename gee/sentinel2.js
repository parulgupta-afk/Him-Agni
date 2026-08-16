var region = ee.Geometry.Rectangle([75.55, 30.35, 79.05, 33.30]);
var startDate = '2026-08-01';
var endDate = '2026-08-10';

function maskS2Clouds(image) {
  var qa = image.select('QA60');
  var cloudBitMask = 1 << 10;
  var cirrusBitMask = 1 << 11;
  var mask = qa.bitwiseAnd(cloudBitMask).eq(0)
    .and(qa.bitwiseAnd(cirrusBitMask).eq(0));
  return image.updateMask(mask).divide(10000);
}

var s2 = ee.ImageCollection('COPERNICUS/S2_SR_HARMONIZED')
  .filterBounds(region)
  .filterDate(startDate, endDate)
  .filter(ee.Filter.lt('CLOUDY_PIXEL_PERCENTAGE', 40))
  .map(maskS2Clouds)
  .median()
  .clip(region);

var ndvi = s2.normalizedDifference(['B8', 'B4']).rename('NDVI');
var ndwi = s2.normalizedDifference(['B3', 'B8']).rename('NDWI');
var nbr = s2.normalizedDifference(['B8', 'B12']).rename('NBR');

Export.image.toDrive({
  image: ndvi.addBands(ndwi).addBands(nbr),
  description: 'him_agni_sentinel2_indices',
  region: region,
  scale: 10,
  maxPixels: 1e13
});
