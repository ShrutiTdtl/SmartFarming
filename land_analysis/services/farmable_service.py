def calculate_farmable_area(
    green_area,
    water_area,
    construction_area
):

    farmable = (
        green_area -
        construction_area
    )

    if farmable < 0:
        farmable = 0

    return farmable