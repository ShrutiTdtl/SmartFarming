from django.db import models

class LandAnalysis(models.Model):
    latitude = models.FloatField()
    longitude = models.FloatField()

    location_name = models.CharField(max_length=255)

    soil_type = models.CharField(max_length=100, blank=True)

    ph = models.FloatField(default=0)

    organic_carbon = models.FloatField(default=0)

    nitrogen = models.FloatField(default=0)

    clay = models.FloatField(default=0)

    sand = models.FloatField(default=0)

    silt = models.FloatField(default=0)

    temperature = models.FloatField(default=0)

    humidity = models.FloatField(default=0)

    moisture = models.FloatField(default=0)

    green_area = models.FloatField(default=0)

    construction_area = models.FloatField(default=0)

    water_area = models.FloatField(default=0)

    barren_land = models.FloatField(default=0)

    farmable_area = models.FloatField(default=0)

    farming_score = models.FloatField(default=0)

    recommended_crops = models.TextField()

    wind_speed = models.FloatField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)

    suitability = models.CharField(
        max_length=50,
        default="Unknown"
    )

    recommendation = models.TextField(
        blank=True,
        null=True
    )

    satellite_image = models.ImageField(
        upload_to='satellite/',
        blank=True,
        null=True
    )

    ai_recommendation = models.TextField(
        blank=True,
        null=True
    )
