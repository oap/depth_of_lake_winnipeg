from pyproj import Transformer
import rasterio
from math import sqrt
lat=50.573187
lon=-96.605888
# path='Bathymetry (m)1.tif'
path='./lmb_dem_greg_m.tiff'
with rasterio.open(path) as src:
    tr=src.transform
    a=tr.a; b=tr.b; d=tr.d; e=tr.e
    pixel_area=abs(a*e - b*d)
    trans=Transformer.from_crs('EPSG:4326', src.crs, always_xy=True)
    x,y=trans.transform(lon,lat)
    row,col=src.index(x,y)
    print(f"CRS: {src.crs}")
    print(f"Transform: {tr}")
    print(f"Pixel area (m^2): {pixel_area}")
    print(f"Approx. pixel dimensions (src.res): {src.res}")
    print(f"Equivalent square side length (m): {sqrt(pixel_area)}")
    print(f"Pixel indices at location: row={row}, col={col}")