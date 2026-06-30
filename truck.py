from datetime import timedelta, datetime

from utils import normalize_address


class Truck:
    def __init__(self, truck_id, packages, start_time):
        self.truck_id = truck_id
        self.packages = packages
        self.time = start_time  # The time the truck leaves the hub
        self.current_location = "4001 South 700 East"  # hub address
        self.mileage = 0.0  # total miles traveled

    # delivering all packages assigned to the truck using a nearest neighbor approach
    def deliver_packages(self, get_distance):
        # Marking all packages as "En Route"
        for package in self.packages:
            package.departure_time = self.time
            package.status = "En Route"
         #copying list so we can remove delivered packages
        remaining_packages = self.packages.copy()

        #we will continue delivering till all packages delivered, each loop is one stop
        while remaining_packages:

            # package #9 special case
            correction_time = datetime.strptime("10:20", "%H:%M").replace(
                year=self.time.year,
                month=self.time.month,
                day=self.time.day
            )
            #updating package 9 address at 10:20
            for pkg in remaining_packages:
                if pkg.package_id == 9 and self.time >= correction_time:
                    pkg.address = "410 S State St"
                    pkg.city = "Salt Lake City"
                    pkg.state = "UT"
                    pkg.zip_code = "84111"

            # Finding the closest package, Delivering packages using nearest neighbor approach
            next_package = min(
                remaining_packages,
                key=lambda p: get_distance(self.current_location, p.address)
            )

            #Getting distance to next package
            distance = get_distance(self.current_location, next_package.address)

            # Adding mileage
            self.mileage += distance

            # Calculating travel time (18 mph),time = distance / speed
            travel_time = timedelta(hours=distance / 18)

            # Updating time
            self.time += travel_time

            # Moving truck
            self.current_location = next_package.address

            # Marking packages as delivered
            next_package.delivery_time = self.time
            next_package.status = "Delivered"

            # Removing delivered packages from the list
            remaining_packages.remove(next_package)

        # Returning to hub after deliveries
        distance_to_hub = get_distance(self.current_location, "4001 South 700 East")

        self.mileage += distance_to_hub
        self.time += timedelta(hours=distance_to_hub / 18)

        self.current_location = "4001 South 700 East"