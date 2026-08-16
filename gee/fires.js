var region = ee.Geometry.Rectangle([75.55, 30.35, 79.05, 33.30]);
var startDate = '2026-08-10';
var endDate = '2026-08-11';

var fires = ee.ImageCollection('FIRMS')
  .filterBounds(region)
  .filterDate(startDate, endDate)
  .select(['T21', 'confidence'])
  .mean()
  .clip(region);

Export.image.toDrive({
  image: fires,
  description: 'him_agni_firms_daily_fire',
  region: region,
  scale: 1000,
  maxPixels: 1e13
});
