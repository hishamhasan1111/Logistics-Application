def normalize_address(address):
    address = address.strip()

    # Removing apartment/unit numbers
    if "#" in address:
        address = address.split("#")[0].strip()

    # Standardizing directions
    address = address.replace("South", "S")
    address = address.replace("North", "N")
    address = address.replace("East", "E")
    address = address.replace("West", "W")

    return address