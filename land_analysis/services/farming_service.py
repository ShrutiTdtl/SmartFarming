def calculate_farming_score(
    ph,
    organic_carbon,
    humidity,
    temperature
):
    score = 0

    if 6 <= ph <= 7.5:
        score += 30

    if organic_carbon > 1:
        score += 25

    if humidity > 50:
        score += 20

    if 20 <= temperature <= 35:
        score += 25

    return score