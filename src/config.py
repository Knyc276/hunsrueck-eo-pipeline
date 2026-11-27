from pathlib import Path
import geopandas as gpd

AOI_PATH = Path("data/aoi/hunsrueck_aoi.geojson")
STAC_API_URL = "https://earth-search.aws.element84.com/v1"
COLLECTION = "sentinel-2-l2a"

def load_aoi(path: Path = AOI_PATH) -> gpd.GeoDataFrame:
    gdf = gpd.read_file(path)
    print(f"Loaded AOI: {gdf['name'].iloc[0]}")
    print(f"CRS: {gdf.crs}")
    print(f"Bounding Box (minx, miny, maxx, maxy): {tuple(gdf.total_bounds)}")
    return gdf

if __name__ == "__main__":
    load_aoi()
