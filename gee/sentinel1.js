var region = ee.Geometry.Rectangle([75.55, 30.35, 79.05, 33.30]);
var startDate = '2026-08-01';
var endDate = '2026-08-10';

function focalMedian(image) {
  return image.focal_median({radius: 30, units: 'meters'});
}

var s1 = ee.ImageCollection('COPERNICUS/S1_GRD')
  .filterBounds(region)
  .filterDate(startDate, endDate)
  .filter(ee.Filter.eq('instrumentMode', 'IW'))
  .filter(ee.Filter.listContains('transmitterReceiverPolarisation', 'VV'))
  .filter(ee.Filter.listContains('transmitterReceiverPolarisation', 'VH'))
  .select(['VV', 'VH'])
  .map(focalMedian)
  .median()
  .clip(region);

var ratio = s1.select('VV').subtract(s1.select('VH')).rename('VV_VH_RATIO');

Export.image.toDrive({
  image: s1.addBands(ratio),
  description: 'him_agni_sentinel1_vv_vh',
  region: region,
  scale: 10,
  maxPixels: 1e13
});
