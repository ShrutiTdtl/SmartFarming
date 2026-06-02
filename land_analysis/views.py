from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import LandAnalysis

from .services.soil_service import get_soil_data
from .services.weather_service import get_weather_data
from .services.farming_service import calculate_farming_score
from .services.crop_service import recommend_crops
from .services.satellite_service import get_satellite_image
from .services.farmable_service import calculate_farmable_area
from .services.suitability_service import get_suitability
from .services.recommendation_service import generate_recommendation
from .services.image_analysis import analyze_land
from .services.image_marking import mark_farmable_areas
from geopy.geocoders import Nominatim
from .services.ai_recommendation_service import (
    generate_ai_recommendation
)


@api_view(['POST'])
def analyze_coordinates(request):

    lat = request.data.get("latitude")
    lon = request.data.get("longitude")

    if not lat or not lon:
        return Response(
            {
                "error": "Latitude and Longitude are required"
            },
            status=400
        )

    # Simple location text
    address = get_location_name(lat, lon)

    # Weather Data
    weather = get_weather_data(lat, lon)

    # Soil Data
    soil = get_soil_data(lat, lon)

    # Satellite Image
    image_path = get_satellite_image(lat, lon)

    # Land Cover Analysis
    land_cover = analyze_land(image_path)

    # Annotated Image
    annotated_image = mark_farmable_areas(image_path)

    # Farming Score
    score = calculate_farming_score(
        soil["ph"],
        soil["organic_carbon"],
        weather["humidity"],
        weather["temperature"]
    )

    # Suitability
    suitability = get_suitability(score)

    # Crop Recommendation
    crops = recommend_crops(
        soil["ph"],
        soil["nitrogen"],
        weather["temperature"],
        weather["humidity"]
    )

    # Recommendation
    recommendation = generate_recommendation(
        suitability,
        soil["soil_type"],
        crops
    )

    # Farmable Area
    farmable_area = calculate_farmable_area(
        land_cover["green_area"],
        land_cover["water_area"],
        land_cover["construction_area"]
    )

    # AI Recommendation Data
    analysis_data = {
        "location": address,
        "soil_type": soil["soil_type"],
        "ph": soil["ph"],
        "organic_carbon": soil["organic_carbon"],
        "nitrogen": soil["nitrogen"],
        "temperature": weather["temperature"],
        "humidity": weather["humidity"],
        "green_area": land_cover["green_area"],
        "construction_area": land_cover["construction_area"],
        "farmable_area": farmable_area,
        "recommended_crops": crops
    }

    # OpenAI Recommendation
    ai_recommendation = generate_ai_recommendation(
        analysis_data
    )

    # Save to Database
    LandAnalysis.objects.create(
        latitude=lat,
        longitude=lon,
        location_name=address,

        temperature=weather["temperature"],
        humidity=weather["humidity"],
        wind_speed=weather["wind_speed"],

        soil_type=soil["soil_type"],
        ph=soil["ph"],
        organic_carbon=soil["organic_carbon"],
        nitrogen=soil["nitrogen"],
        clay=soil.get("clay", 0),
        sand=soil.get("sand", 0),
        silt=soil.get("silt", 0),

        farming_score=score,

        green_area=land_cover["green_area"],
        construction_area=land_cover["construction_area"],
        water_area=land_cover["water_area"],
        barren_land=land_cover["barren_land"],

        farmable_area=farmable_area,

        recommended_crops=", ".join(crops),

        suitability=suitability,

        recommendation=recommendation,

        ai_recommendation=ai_recommendation
    )

    return Response({

        "latitude": lat,
        "longitude": lon,

        "location": address,

        "temperature": weather["temperature"],
        "humidity": weather["humidity"],
        "wind_speed": weather["wind_speed"],

        "soil_type": soil["soil_type"],
        "ph": soil["ph"],
        "organic_carbon": soil["organic_carbon"],
        "nitrogen": soil["nitrogen"],

        "clay": soil.get("clay", 0),
        "sand": soil.get("sand", 0),
        "silt": soil.get("silt", 0),

        "satellite_image": image_path,
        "annotated_image": annotated_image,

        "green_area": land_cover["green_area"],
        "construction_area": land_cover["construction_area"],
        "water_area": land_cover["water_area"],
        "barren_land": land_cover["barren_land"],

        "farmable_area": round(farmable_area, 2),

        "farming_score": score,

        "suitability": suitability,

        "recommended_crops": crops,

        "recommendation": recommendation,

        "ai_recommendation": ai_recommendation
    })

def get_location_name(lat, lon):
    geolocator = Nominatim(user_agent="smart_farming")
    location = geolocator.reverse(f"{lat},{lon}")

    if location:
        return location.address

    return "Unknown Location"