import csv
from django.core.management.base import BaseCommand
from routes.models import FuelStation


class Command(BaseCommand):
    help = "Import fuel prices from CSV file"

    def handle(self, *args, **kwargs):
        FuelStation.objects.all().delete()

        with open("fuel_prices.csv", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            stations = []

            for row in reader:
                stations.append(
                    FuelStation(
                        opis_id=int(row["OPIS Truckstop ID"]),
                        name=row["Truckstop Name"],
                        address=row["Address"],
                        city=row["City"],
                        state=row["State"],
                        rack_id=int(row["Rack ID"]),
                        retail_price=float(row["Retail Price"]),
                    )
                )

            FuelStation.objects.bulk_create(stations)

        self.stdout.write(self.style.SUCCESS("Fuel prices imported successfully"))