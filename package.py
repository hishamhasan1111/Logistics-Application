from utils import normalize_address
class Package:
    def __init__(self, package_id, address, city, state, zip_code, deadline, weight, note):
        self.package_id = int(package_id) #hashtable key
        self.address = normalize_address(address) #for delivery address
        self.city = city
        self.state = state
        self.zip_code = zip_code
        self.deadline = deadline
        self.weight = weight
        self.note = note

        #Default values
        self.status = "At Hub"

        #will be used in delivery stimulation
        self.delivery_time = None
        self.departure_time = None
    #defining how the package is displayed when printed
    def __str__(self):
        # Case 1: Package has already been delivered
        # If delivery_time is not None,then the package is delivered
        if self.delivery_time is not None:
            # %I = hour (12-hour format), %M = minutes, %p = AM/PM
            formatted_time = self.delivery_time.strftime('%I:%M %p')

            # Creating a status string including the delivery time
            status_text = f"Delivered at {formatted_time}"
        # Case 2: Package is currently on the truck but not delivered yet
        # departure_time is set when the truck leaves the hub
        elif self.departure_time is not None:
            status_text = "En Route"

        # Case 3: Package has not left the hub yet
        # if Both delivery_time and departure_time are None then it's still at hub
        else:
            status_text = "At Hub"


        return (
            f"Package {self.package_id} | " 
            f"Address: {self.address} | "  
            f"Deadline: {self.deadline} | "  
            f"City: {self.city} | "  
            f"Zip: {self.zip_code} | " 
            f"Weight: {self.weight} | "  
            f"Status: {status_text}"  # Dynamic status text
        )