def generate_recommendation(
    suitability,
    soil_type,
    crops
):

    if suitability == "Highly Suitable":
        return (
            f"This land is highly suitable for farming. "
            f"The soil type is {soil_type}. "
            f"Recommended crops are: {', '.join(crops)}."
        )

    elif suitability == "Moderately Suitable":
        return (
            f"This land is moderately suitable for farming. "
            f"Recommended crops are: {', '.join(crops)}."
        )

    else:
        return (
            "This land is currently not suitable for farming. "
            "Consider improving soil quality and irrigation."
        )