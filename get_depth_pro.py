import rasterio
import sys
from pyproj import Transformer

def get_depth_at_coordinate_reproject(tif_path, lat, lon):
    """
    Reads a GeoTIFF with a projected CRS (like UTM) and returns the value (depth) 
    at a specific latitude/longitude by reprojecting the input point.
    """
    try:
        with rasterio.open(tif_path) as src:
            # 1. Check the CRS of the file
            # If the file has no CRS defined, we can't transform reliably
            if not src.crs:
                return "Error: The .tif file has no Coordinate Reference System (CRS) defined."

            # 2. Create a transformer
            # Input is always WGS84 (Lat/Lon), which is EPSG:4326
            # Output is whatever the TIF file uses (src.crs)
            transformer = Transformer.from_crs("EPSG:4326", src.crs, always_xy=True)

            # 3. Transform the coordinates
            # always_xy=True means we pass (Longitude, Latitude) -> (X, Y)
            x_projected, y_projected = transformer.transform(lon, lat)

            # 4. Check if the transformed point is inside the file bounds
            if not (src.bounds.left <= x_projected <= src.bounds.right and 
                    src.bounds.bottom <= y_projected <= src.bounds.top):
                return f"Coordinate (Lat: {lat}, Lon: {lon}) is out of bounds for this map."

            # 5. Get the pixel index from the projected coordinates
            row, col = src.index(x_projected, y_projected)

            # 6. Read the value
            # Note: We must check if the pixel index is valid (within image dimensions)
            # strictly speaking, src.index might return indices just outside if point is on the edge
            if row < 0 or row >= src.height or col < 0 or col >= src.width:
                 return "Coordinate falls outside the valid image area."

            depth_value = src.read(1)[row, col]

            # Optional: Check for "NoData" value (e.g., -9999 or similar used for land/empty areas)
            if src.nodata is not None and depth_value == src.nodata:
                return "No Data (likely land or outside surveyed area)"

            return depth_value

    except FileNotFoundError:
        return "Error: The .tif file was not found."
    except Exception as e:
        return f"An error occurred: {e}"

if __name__ == "__main__":
    # Path to the ORIGINAL file (EPSG:26914)
    # tif_file_path = "./Bathymetry (m)1.tif"  # Lake Winnipeg
    # https://canwin-datahub.ad.umanitoba.ca/data/dataset/lmb-bathym
    tif_file_path = "./lmb_dem_greg_m.tiff" # Lake Manitoba


    if len(sys.argv) == 3:
        try:
            input_lat = float(sys.argv[1])
            input_lon = float(sys.argv[2])
        except ValueError:
            print("Error: Please provide numeric values for Latitude and Longitude.")
            sys.exit(1)
    else:
        print("--- Advanced Lake Depth Finder (Auto-Reprojection) ---")
        try:
            # 50.46890509886165, -98.28578785510717 # Lake Manitoba
            input_lat = float(input("Enter Latitude (e.g., 50.573): "))
            input_lon = float(input("Enter Longitude (e.g., -96.606): "))
        except ValueError:
            print("Invalid input. Please enter numbers.")
            sys.exit(1)

    result = get_depth_at_coordinate_reproject(tif_file_path, input_lat, input_lon)
    
    print(f"\nLocation: {input_lat}, {input_lon}")
    print(f"Depth: {result} meters")
