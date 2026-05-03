from django.urls import path
from .views import route_fuel_api

urlpatterns = [
    path("route-fuel/", route_fuel_api),
]