
from pystac_client import Client
from pystac import Item
from src.config import STAC_API_URL, COLLECTION, load_aoi

SUMMER_MONTHS = {5, 6, 7, 8, 9}


def search_sentinel2(
    date_range: str = "2020-05-01/2026-09-30",
    max_cloud_cover: float = 20.0,
) -> list[Item]:
    """Query Sentinel-2 L2A scenes intersecting the AOI during peak summer months."""
    aoi_gdf = load_aoi()
    aoi_geom = aoi_gdf.geometry.iloc[0].__geo_interface__

    print(f"\nConnecting to STAC catalog: {STAC_API_URL}")
    catalog = Client.open(STAC_API_URL)

    search = catalog.search(
        collections=[COLLECTION],
        intersects=aoi_geom,
        datetime=date_range,
        query={"eo:cloud_cover": {"lt": max_cloud_cover}},
    )

    raw_items = list(search.items())
    summer_items = [
        item for item in raw_items
        if item.datetime is not None and item.datetime.month in SUMMER_MONTHS
    ]
    summer_items.sort(key=lambda item: item.datetime)

    print(f"Total scenes matching cloud < {max_cloud_cover}%: {len(raw_items)}")
    print(f"Peak-summer scenes (May–Sep) retained: {len(summer_items)}")

    if summer_items:
        first_date = summer_items[0].datetime.strftime("%Y-%m-%d")
        last_date = summer_items[-1].datetime.strftime("%Y-%m-%d")
        print(f"Date span: {first_date} to {last_date}")
        print(f"Available spectral assets (bands): {list(summer_items[0].assets.keys())}\n")

        print("Sample of first 5 scenes:")
        for item in summer_items[:5]:
            date_str = item.datetime.strftime("%Y-%m-%d")
            clouds = item.properties.get("eo:cloud_cover", 0.0)
            print(f"  - {item.id} | Date: {date_str} | Cloud Cover: {clouds:.2f}%")

    return summer_items


if __name__ == "__main__":
    search_sentinel2()