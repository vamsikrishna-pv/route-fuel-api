from rest_framework.decorators import api_view
from rest_framework.response import Response

from routes.services.routing import get_route
from routes.services.optimizer import calculate_fuel_plan


@api_view(["POST"])
def route_fuel_api(request):
    start = request.data.get("start")
    finish = request.data.get("finish")

    if not start or not finish:
        return Response({
            "error": "Start and finish locations are required"
        }, status=400)

    try:
        route = get_route(start, finish)
        fuel_stops, total_cost = calculate_fuel_plan(route["distance_miles"])

        return Response({
            "start_location": start,
            "finish_location": finish,
            "total_distance_miles": round(route["distance_miles"], 2),
            "vehicle_range_miles": 500,
            "miles_per_gallon": 10,
            "fuel_stops": fuel_stops,
            "total_fuel_cost": total_cost,
            "map": {
                "type": "GeoJSON",
                "route_geometry": route["geometry"]
            }
        })

    except Exception as error:
        return Response({
            "error": str(error)
        }, status=500)