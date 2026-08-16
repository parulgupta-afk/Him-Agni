var region = ee.Geometry.Rectangle([75.55, 30.35, 79.05, 33.30]);
var startDate = '2026-08-10';
var endDate = '2026-08-11';

function dailyMean(collectionId, band, outputName) {
  return ee.ImageCollection(collectionId)
    .filterBounds(region)
    .filterDate(startDate, endDate)
    .select(band)
    .mean()
    .rename(outputName)
    .clip(region);
}

var hcho = dailyMean('COPERNICUS/S5P/OFFL/L3_HCHO', 'tropospheric_HCHO_column_number_density', 'HCHO');
var no2 = dailyMean('COPERNICUS/S5P/OFFL/L3_NO2', 'tropospheric_NO2_column_number_density', 'NO2');
var co = dailyMean('COPERNICUS/S5P/OFFL/L3_CO', 'CO_column_number_density', 'CO');

Export.image.toDrive({
  image: hcho.addBands(no2).addBands(co),
  description: 'him_agni_sentinel5p_daily',
  region: region,
  scale: 1000,
  maxPixels: 1e13
});
