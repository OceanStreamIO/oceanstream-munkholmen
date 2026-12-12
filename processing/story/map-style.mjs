// Compose street backgrounds with the existing marine PMTiles, as in
// coastal-validation/projects/ria-formosa/cv_ria_formosa/rf_coastal_basemap.js.
// Esri World Imagery is a separate imagery-only view.
import { readFileSync } from 'node:fs';
const read = path => JSON.parse(readFileSync(new URL(path, import.meta.url)));
const style = read('../../site/assets/data/oceanstream-style.json');
style.sources['osm-streets'] = { type: 'raster', tileSize: 256, maxzoom: 19,
  tiles: ['https://tile.openstreetmap.org/{z}/{x}/{y}.png'],
  attribution: '© <a href="https://www.openstreetmap.org/copyright">OpenStreetMap contributors</a>' };
style.sources.esri_imagery.attribution += ', GIS User Community';
style.layers.splice(1, 0, {id:'osm-streets',type:'raster',source:'osm-streets'});
// Label both the deep contours and the shelf/shallow lines drawn in the fjord.
// Keep labels above raster layers, with enough separation to avoid crowding.
const depthLabels = style.layers.find(layer => layer.id === 'depth-labels');
depthLabels.layout = {...depthLabels.layout, 'text-size':14, 'text-padding':6,
  'symbol-spacing':320, 'text-max-angle':45};
depthLabels.paint = {...depthLabels.paint,
  'text-halo-color':'rgba(232, 243, 251, 0.95)', 'text-halo-width':1.5};
const shelfLabels = {...structuredClone(depthLabels), id:'depth-labels-shelf', minzoom:8,
  filter:['all', ['<',['get','depth'],0], ['>',['get','depth'],-2000],
    ['!=',['%',['get','depth'],500],0],
    ['any', ['>=',['get','depth'],-200], ['==',['%',['get','depth'],200],0]]]
};
style.layers = style.layers.filter(layer => layer.id !== 'depth-labels');
style.layers.push(depthLabels, shelfLabels);
const ownLand = ['land-fill','land-relief','land-relief-eu','lake-fill','lake-fill-coastal',
  'lake-relief','lake-relief-coastal','lake-outline','country-borders','place-names-no'];
const marine = ['sea-mask','bathy-global','bathy-eu','bathy-hr','depth-zones','depth-zones-eu',
  'depth-zones-hr','coastline-line','depth-contours-major','depth-contours-minor',
  'depth-contours-shelf','depth-contours-shallow','depth-labels','depth-labels-shelf','esri-ocean-labels'];
export const basemaps = { default:'streets', options:[
  {id:'streets',label:'OpenStreetMap',layers:['osm-streets']},
  {id:'imagery',label:'Esri World Imagery',layers:['satellite-esri']},
  {id:'oceanstream',label:'OceanStream',layers:ownLand}
]};
export const overlays = [
  {id:'oceanstream-bathymetry',label:'OceanStream bathymetry',layers:marine,
    basemaps:['streets','oceanstream'],visible:true}
];
// Set initial visibility before the map loads, avoiding a flash of another base.
const baseIds = new Set(basemaps.options.flatMap(option => option.layers));
for (const layer of style.layers) {
  if (baseIds.has(layer.id)) layer.layout = {...layer.layout,visibility:layer.id === 'osm-streets' ? 'visible' : 'none'};
  if (layer.type === 'symbol' && typeof layer.layout?.['text-size'] === 'number') {
    layer.layout['text-size'] = Math.max(14,layer.layout['text-size']);
  }
}
export { style };
