def recommend_crops(
    ph,
    nitrogen,
    temperature,
    humidity
):
    crops = []

    if 6.0 <= ph <= 7.5:
        crops.extend(["Rice", "Wheat"])

    if nitrogen > 50:
        crops.append("Maize")

    if temperature > 25:
        crops.append("Cotton")

    if humidity > 60:
        crops.append("Sugarcane")

    return list(set(crops))