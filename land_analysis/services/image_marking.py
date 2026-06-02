import cv2
import numpy as np
import os

def mark_farmable_areas(image_path):

    image = cv2.imread(image_path)
    if image is None:
        raise Exception(
            f"Image not found: {image_path}"
        )

    hsv = cv2.cvtColor(
        image,
        cv2.COLOR_BGR2HSV
    )

    # Green Area
    lower_green = np.array([35,40,40])
    upper_green = np.array([90,255,255])

    green_mask = cv2.inRange(
        hsv,
        lower_green,
        upper_green
    )

    # Water Area
    lower_blue = np.array([90,50,50])
    upper_blue = np.array([130,255,255])

    water_mask = cv2.inRange(
        hsv,
        lower_blue,
        upper_blue
    )

    result = image.copy()

    result[green_mask > 0] = [0,255,0]

    result[water_mask > 0] = [255,0,0]

    output_path = (
        "media/results/"
        "annotated_satellite.jpg"
    )

    cv2.imwrite(
        output_path,
        result
    )

    return output_path