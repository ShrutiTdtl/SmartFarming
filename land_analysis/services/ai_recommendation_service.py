from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

def generate_ai_recommendation(data):

    prompt = f"""
    Analyze this farm data:

    Location: {data['location']}
    Soil Type: {data['soil_type']}
    pH: {data['ph']}
    Organic Carbon: {data['organic_carbon']}
    Nitrogen: {data['nitrogen']}
    Temperature: {data['temperature']}
    Humidity: {data['humidity']}
    Green Area: {data['green_area']}%
    Construction Area: {data['construction_area']}%
    Farmable Area: {data['farmable_area']}%
    Recommended Crops: {', '.join(data['recommended_crops'])}

    Give:
    1. Farming suitability analysis
    2. Best crops
    3. Irrigation advice
    4. Fertilizer advice
    5. Risk factors
    """

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content