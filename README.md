# Depth of Lake Winnipeg

This small project provides a script to look up depth information for Lake Winnipeg from a bathymetry dataset.

## Files
- `get_depth_pro.py`: script to query depth by latitude/longitude.
- `LICENSE`: project license.

## Installation

Create and activate a virtual environment, then install dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip setuptools wheel
pip install -r requirements.txt
```

On macOS you may need to install system packages required by `rasterio` (e.g., `gdal`) or use `conda` to simplify installation:

```bash
# using conda
conda create -n lakeenv python=3.10
conda activate lakeenv
conda install -c conda-forge rasterio pyproj
pip install -r requirements.txt
```

## Data
The bathymetry data used with this project was downloaded from:

Ram Yerubandi. (2016). Lake Winnipeg Basin Bathymetry [Data set]. CanWIN. Retrieved from https://canwin-datahub.ad.umanitoba.ca/data/dataset/lwpg-basin-bathymetry

License: Creative Commons Attribution 4.0 International (CC BY 4.0).

The dataset is not included in this repository; it must be downloaded separately and made available to the script as described by the dataset provider. Please follow the dataset's license and attribution requirements when using or redistributing the data. When using the data, attribute it to Ram Yerubandi (2016) and CanWIN as shown above.

## Usage
Run the script with latitude and longitude arguments (decimal degrees). Example:

```bash
python3 get_depth_pro.py 50.573187 -96.605888
```

Adjust the command to point to your local copy of the bathymetry data if the script expects a data path or environment variable.

## License
See the `LICENSE` file for project licensing. Respect the original dataset licensing and attribution requirements from the CanWIN data repository.
