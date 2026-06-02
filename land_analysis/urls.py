from django.urls import path
from .views import analyze_coordinates

urlpatterns = [
    path('analyze/', analyze_coordinates),
]