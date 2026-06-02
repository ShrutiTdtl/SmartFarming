import requests

def get_soil_data(lat, lon):

    try:
        url = (
            f"https://rest.isric.org/soilgrids/v2.0/properties/query"
            f"?lat={lat}"
            f"&lon={lon}"
            f"&property=phh2o"
            f"&property=ocd"
            f"&property=nitrogen"
            f"&depth=0-5cm"
            f"&value=mean"
        )

        response = requests.get(url, timeout=20)

        data = response.json()

        layers = data["properties"]["layers"]

        ph = layers[0]["depths"][0]["values"]["mean"]
        organic_carbon = layers[1]["depths"][0]["values"]["mean"]
        nitrogen = layers[2]["depths"][0]["values"]["mean"]

        return {
            "soil_type": "Auto Detected",
            "ph": round(ph / 10, 2),
            "organic_carbon": round(organic_carbon, 2),
            "nitrogen": round(nitrogen, 2)
        }

    except Exception as e:

        print("Soil Error:", e)

        return {
            "soil_type": "Unknown",
            "ph": 0,
            "organic_carbon": 0,
            "nitrogen": 0
        }