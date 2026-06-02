import cv2
import numpy as np

def analyze_land(image_path):

    image = cv2.imread(image_path, cv2.IMREAD_COLOR)

    hsv = cv2.cvtColor(
        image,
        cv2.COLOR_BGR2HSV
    )

    total_pixels = (
        image.shape[0] *
        image.shape[1]
    )

    # Green Area
    lower_green = np.array([35,40,40])
    upper_green = np.array([90,255,255])

    green_mask = cv2.inRange(
        hsv,
        lower_green,
        upper_green
    )

    green_pixels = np.count_nonzero(
        green_mask
    )

    green_area = (
        green_pixels / total_pixels
    ) * 100

    # Water Area
    lower_blue = np.array([90,50,50])
    upper_blue = np.array([130,255,255])

    water_mask = cv2.inRange(
        hsv,
        lower_blue,
        upper_blue
    )

    water_pixels = np.count_nonzero(
        water_mask
    )

    water_area = (
        water_pixels / total_pixels
    ) * 100

    # Construction Area
    construction_area = (
        100 -
        green_area -
        water_area
    )

    barren_land = (
        construction_area * 0.3
    )

    return {
        "green_area":
            round(green_area,2),

        "water_area":
            round(water_area,2),

        "construction_area":
            round(construction_area,2),

        "barren_land":
            round(barren_land,2)
    }