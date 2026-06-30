#Student ID: 011413734    #Name: Hisham Hasan      #C950_Task2

###### WGUPS Routing Program #######

import csv
from datetime import datetime
from hash_table import HashTable
from package import Package
from truck import Truck
from utils import normalize_address   # shared helper

# LOADING ADDRESS TABLE
addresses = []

with open("data/WGUPS_Address_Table.csv", newline="") as file:
    reader = csv.reader(file)

    for row in reader:
        # Usually address is in column 2
        address = normalize_address(row[2])
        addresses.append(address)


# LOADING DISTANCE MATRIX
# 2D matrix where distance_matrix[i][j] = distance

distance_matrix = []

with open("data/WGUPS_Distance_Table.csv", newline="") as file:
    reader = csv.reader(file)

    for row in reader:
        distance_matrix.append(row)


# DISTANCE FUNCTION Returns distance between two addresses using indexes
def get_distance(address1, address2):
    address1 = normalize_address(address1)
    address2 = normalize_address(address2)

    i = addresses.index(address1)
    j = addresses.index(address2)

    distance = distance_matrix[i][j]

    # Distance table is symmetric (mirror if empty)
    if distance == "":
        distance = distance_matrix[j][i]

    return float(distance)
# LOADING PACKAGES INTO HASH TABLE
package_table = HashTable()

with open("data/WGUPS_Package_File.csv", newline="") as file:
    reader = csv.reader(file)

    for row in reader:
        package_id = int(row[0].strip())

        package = Package(
            package_id,
            normalize_address(row[1]),
            row[2],
            row[3],
            row[4],
            row[5],
            row[6],
            row[7]
        )

        package_table.insert(package_id, package)



# ASSIGNING PACKAGES TO TRUCKS WHILE RESPECTING THE CONSTRAINTS

truck1_ids = [1, 13, 14, 15, 16, 19, 20, 29, 30, 31, 34, 37, 40]
truck2_ids = [3, 4, 5, 7, 8, 10, 11, 12, 6, 25, 28, 32, 3, 18, 36, 38]
truck3_ids = [2, 9, 17, 21, 22, 23, 24, 26, 27, 33, 35, 39]

# Converting IDs to package objects
truck1_packages = []
for i in truck1_ids:
    pkg = package_table.search(i)
    if pkg is not None:
        truck1_packages.append(pkg)
for pkg in truck1_packages:
    pkg.truck_id = 1

truck2_packages = []
for i in truck2_ids:
    pkg = package_table.search(i)
    if pkg is not None:
        truck2_packages.append(pkg)
for pkg in truck2_packages:
    pkg.truck_id = 2

truck3_packages = []
for i in truck3_ids:
    pkg = package_table.search(i)
    if pkg is not None:
        truck3_packages.append(pkg)
for pkg in truck3_packages:
    pkg.truck_id = 3

#Making sure of consistent data handling
today = datetime.today()
# TRUCKS 1 AND 2 (ONLY 2 DRIVERS AVAILABLE)
truck1 = Truck(1, truck1_packages, datetime.strptime("08:00", "%H:%M").replace(year=today.year, month=today.month, day=today.day))
truck2 = Truck(2, truck2_packages, datetime.strptime("09:05", "%H:%M").replace(year=today.year, month=today.month, day=today.day))

# Deliver first two trucks
truck1.deliver_packages(get_distance)
truck2.deliver_packages(get_distance)

address_fix_time = datetime.strptime("10:20", "%H:%M").replace(year=today.year, month=today.month, day=today.day)

# Earliest available driver (whichever truck finishes first)
first_driver_available = min(truck1.time, truck2.time)

# Truck 3 start time must satisfy both conditions
truck3_start_time = max(address_fix_time, first_driver_available)

truck3 = Truck(3, truck3_packages, truck3_start_time)

# Deliver truck 3
truck3.deliver_packages(get_distance)

# TOTAL MILEAGE
total_mileage = truck1.mileage + truck2.mileage + truck3.mileage

# PRINT ALL PACKAGES
def print_all_packages():
    for i in range(1, 41):
        print(package_table.search(i))


# SINGLE PACKAGE STATUS AT TIME

def print_single_package_status():
    user_time = input("Enter time (HH:MM): ")

    query_time = datetime.strptime(user_time, "%H:%M").replace(
        year=today.year,
        month=today.month,
        day=today.day
    )

    package_id = int(input("Enter package ID: "))
    package = package_table.search(package_id)

    #Handling Delayed packages, that won't arrive to the hub till 9:05
    if "Delayed on flight" in package.note:
        delay_time = datetime.strptime("9:05", "%H:%M").replace(
            year=query_time.year,
            month=query_time.month,
            day=query_time.day
        )

        if query_time < delay_time:
            status = "In Flight"

        elif package.departure_time is None or query_time < package.departure_time:
            status = "At Hub"

        elif package.delivery_time is None or query_time < package.delivery_time:
            status = "En Route"

        else:
            status = f"Delivered at {package.delivery_time.strftime('%I:%M %p')}"

    #Handling normal packages
    else:
        if package.departure_time is None or query_time < package.departure_time:
            status = "At Hub"

        elif package.delivery_time is None or query_time < package.delivery_time:
            status = "En Route"

        else:
            status = f"Delivered at {package.delivery_time.strftime('%I:%M %p')}"

    print(
        f"\nPackage {package.package_id} | "
        f"Truck: {package.truck_id} | "
        f"Status at {user_time}: {status}\n"
    )
# ALL PACKAGES AT A SPECIFIC TIME
def print_all_packages_at_time():
    user_time = input("Enter time (HH:MM): ")

    query_time = datetime.strptime(user_time, "%H:%M").replace(
        year=today.year,
        month=today.month,
        day=today.day
    )

    for i in range(1, 41):
        package = package_table.search(i)

        #Handling delayed packages
        if "Delayed on flight" in package.note:
            delay_time = datetime.strptime("9:05", "%H:%M").replace(
                year=query_time.year,
                month=query_time.month,
                day=query_time.day
            )

            if query_time < delay_time:
                status = "In Flight"

            elif package.departure_time is None or query_time < package.departure_time:
                status = "At Hub"

            elif package.delivery_time is None or query_time < package.delivery_time:
                status = "En Route"

            else:
                status = f"Delivered at {package.delivery_time.strftime('%I:%M %p')}"

        # Handling normal packages
        else:
            if package.departure_time is None or query_time < package.departure_time:
                status = "At Hub"

            elif package.delivery_time is None or query_time < package.delivery_time:
                status = "En Route"

            else:
                status = f"Delivered at {package.delivery_time.strftime('%I:%M %p')}"

        # Package 9 special case
        display_address = package.address
        if package.package_id == 9:
            correction_time = datetime.strptime("10:20", "%H:%M").replace(
                year=query_time.year,
                month=query_time.month,
                day=query_time.day
            )

            if query_time < correction_time:
                display_address = "300 State St"

        print(
            f"Package {package.package_id} | "
            f"Truck: {package.truck_id} | "
            f"Address: {display_address} | "
            f"Deadline: {package.deadline} | "
            f"Status: {status}"
        )


# MAIN MENU

while True:
    print("\nWGUPS Delivery System")
    print("1. View all packages")
    print("2. View one package at a specific time")
    print("3. View all packages at a specific time")
    print("4. View total mileage")
    print("5. Exit")

    choice = input("Choose option: ")

    if choice == "1":
        print_all_packages()

    elif choice == "2":
        print_single_package_status()

    elif choice == "3":
        print_all_packages_at_time()

    elif choice == "4":
        print(f"\nTotal Mileage: {round(total_mileage, 2)} miles\n")

    elif choice == "5":
        print("Thank you for using WGUPS Delivery System!")
        break

    else:
        print("Invalid choice")