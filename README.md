# Nic Geospatial Data

This project provides scripts and resources to fetch, process, and visualize geospatial data for India using REST APIs and GeoJSON files.

## Structure
- `python/` — Python scripts to fetch and visualize geospatial data.
- `resources/` — Contains GeoJSON files with administrative boundaries (state, country, district).

## Usage
1. Clone the repository:
   ```sh
   git clone https://github.com/AMIT51198/nic-geospatial-data.git
   ```
2. Navigate to the `python` folder:
   ```sh
   cd ESRINIC/python
   ```
3. Run the Python scripts to fetch and visualize data. Output files will be saved in the `resources` folder.
   ```sh
   python india-state.py
   python visualize.py
   ```

## Requirements
- Python 3.x
- geopandas
- matplotlib

Install dependencies with:
```sh
pip install geopandas matplotlib
```

## Purpose
Anyone can use these scripts to get and visualize geospatial data for India. Data is dumped in the `resources` folder for further use.
