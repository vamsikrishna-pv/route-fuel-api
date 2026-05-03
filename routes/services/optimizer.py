from routes.models import FuelStation


VEHICLE_RANGE_MILES = 500
MILES_PER_GALLON = 10


def calculate_fuel_plan(total_distance_miles):
    stops_needed = int(total_distance_miles // VEHICLE_RANGE_MILES)

    if total_distance_miles % VEHICLE_RANGE_MILES == 0:
        stops_needed -= 1

    if stops_needed < 1:
        stops_needed = 1

    stations = FuelStation.objects.order_by("retail_price")[:stops_needed]

    fuel_stops = []
    total_cost = 0

    for index, station in enumerate(stations, start=1):
        gallons = VEHICLE_RANGE_MILES / MILES_PER_GALLON
        cost = gallons * station.retail_price
        total_cost += cost

        fuel_stops.append({
            "stop_number": index,
            "name": station.name,
            "address": station.address,
            "city": station.city,
            "state": station.state,
            "price_per_gallon": station.retail_price,
            "fuel_needed_gallons": gallons,
            "fuel_cost": round(cost, 2),
        })

    return fuel_stops, round(total_cost, 2)