import ee
import geemap
import os

ee.Initialize(
    project="geo-api-496305"
)

def get_satellite_image(lat, lon):

    point = ee.Geometry.Point([
        float(lon),
        float(lat)
    ])

    image = (
        ee.ImageCollection("COPERNICUS/S2_SR")
        .filterBounds(point)
        .sort("CLOUDY_PIXEL_PERCENTAGE")
        .first()
        .select("B4", "B3", "B2")
    )

    filename = (
        f"media/satellite/"
        f"sat_{lat}_{lon}.tif"
    )

    geemap.ee_export_image(
        image,
        filename=filename,
        scale=10,
        region=point.buffer(1000).bounds()
    )

    return filename