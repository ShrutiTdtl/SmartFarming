def get_suitability(score):

    if score >= 80:
        return "Highly Suitable"

    elif score >= 60:
        return "Moderately Suitable"

    else:
        return "Not Suitable"