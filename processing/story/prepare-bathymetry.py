"""Render the checked-in Kartverket 50 m cutout with OceanStream's water palette.

Source pixels remain 50 m; reprojection and image resampling add no survey detail.
Run with rasterio, scipy, numpy and Pillow. See the adjacent asset provenance JSON.
"""
from pathlib import Path
import hashlib
import json
import numpy as np
import rasterio
from rasterio.warp import calculate_default_transform, reproject, Resampling, transform
from scipy.ndimage import distance_transform_edt
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'output/review/kartverket-50m-experiment'
source = OUT / 'kartverket-munkholmen-50m.tif'
with rasterio.open(source) as ds:
    grid = ds.read(1)
    assert ds.crs.to_epsg() == 25833 and ds.res == (50, 50)
    assert grid.shape == (240, 240) and np.any(grid < 0)
    # Render in Web Mercator so the MapLibre image corners describe the same plane.
    affine, width, height = calculate_default_transform(ds.crs, 'EPSG:3857', ds.width, ds.height, *ds.bounds)
    depth = np.full((height, width), np.nan, dtype=np.float32)
    reproject(grid, depth, src_transform=ds.transform, src_crs=ds.crs, src_nodata=0,
              dst_transform=affine, dst_crs='EPSG:3857', dst_nodata=np.nan,
              resampling=Resampling.bilinear)
    bounds = list(ds.bounds)
valid = np.isfinite(depth)
nearest = distance_transform_edt(~valid, return_distances=False, return_indices=True)
filled = depth[tuple(nearest)]
# Native ground spacing is near 50 m despite larger Mercator pixel dimensions.
dy, dx = np.gradient(filled, 50.)
normal = np.sqrt(dx*dx + dy*dy + 1)
light = (-dx * -.5 - dy * .5 + .7071) / normal
shade = np.clip(1 + .6 * (light - .7071), .6, 1.12)
ramp = np.loadtxt(Path(__file__).with_name('bathymetry-water.txt'))
rgb = np.stack([np.interp(filled, ramp[:,0], ramp[:,i]) for i in (1,2,3)], -1)
rgb = np.clip(rgb * shade[:,:,None], 0, 255).astype('uint8')
# Fade the cutout boundary into regional PMTiles; nodata remains transparent.
edge = distance_transform_edt(np.pad(valid, 1))[1:-1,1:-1]
alpha = (np.minimum(edge / 3, 1) * valid * 255).astype('uint8')
Image.fromarray(np.dstack([rgb, alpha])).save(OUT / 'kartverket-munkholmen-50m.png')
points = [affine * p for p in [(0,0),(width,0),(width,height),(0,height)]]
lons,lats = transform('EPSG:3857','EPSG:4326',*[list(x) for x in zip(*points)])
meta = {
 'provider': 'Kartverket', 'product': 'Dybdedata – terrengmodeller 50 meters grid',
 'license': 'CC BY 4.0',
 'license_source': 'https://register.geonorge.no/data/documents/Sj%C3%B8%20terrengmodeller_Produktark_Kartverket_Sj%C3%B8%20terrengmodeller.pdf',
 'retrieved': '2026-11-04', 'source_crs': 'EPSG:25833', 'source_resolution_m': 50,
 'source_bounds': bounds, 'source_shape': list(grid.shape), 'valid_source_cells': int(np.sum(grid != 0)),
 'coverage_url': 'https://wms.geonorge.no/skwms1/wms.dtm2?service=WCS&version=1.0.0&request=GetCoverage&coverage=bathymetry50m&crs=EPSG:25833&bbox=263400,7038900,275400,7050900&resx=50&resy=50&format=GeoTIFF',
 'source_sha256': hashlib.sha256(source.read_bytes()).hexdigest(),
 'image_coordinates': [list(p) for p in zip(lons,lats)],
 'processing': 'Bilinear reprojection to EPSG:3857, OceanStream water palette and slope shading; transparent nodata and a three-pixel edge fade. Original 50 m grid retained.',
 'palette_source': 'basemap/color-ramps/bathymetry-water.txt',
}
(OUT / 'kartverket-munkholmen-50m.json').write_text(json.dumps(meta,indent=2)+'\n')
print(f'{width} × {height} image; {meta["valid_source_cells"]} valid source cells')
