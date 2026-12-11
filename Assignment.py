# ===================== Classes =====================

class DeliveryAddress:
    def __init__(self, city, street, building_number):
        if city is None or str(city).strip() == "":
            raise ValueError("City cannot be empty or whitespace.")
        if street is None or str(street).strip() == "":
            raise ValueError("Street cannot be empty or whitespace.")
        if isinstance(building_number, bool) or not isinstance(building_number, int):
            raise ValueError("Building number must be an integer.")

        self.City = str(city).strip()
        self.Street = str(street).strip()
        self.BuildingNumber = building_number

    def GetFullAddress(self):
        return f"{self.BuildingNumber} {self.Street}, {self.City}"

    def __str__(self):
        return self.GetFullAddress()


class Shipment:
    def __init__(self, tracking_code, description, weight, delivery_fee, destination):
        if tracking_code is None or str(tracking_code).strip() == "":
            raise ValueError("Tracking code cannot be empty or whitespace.")

        # Private / protected attributes following lecture style
        self.__tracking_code = str(tracking_code).strip()
        self._description = ""
        self._weight = 0
        self.__delivery_fee = 0
        self._destination = None

        self.set_description(description)
        self.set_weight(weight)
        self.__set_delivery_fee(delivery_fee)
        self.set_destination(destination)

    # Getter for TrackingCode (read-only after creation)
    def get_tracking_code(self):
        return self.__tracking_code

    # Getter and Setter for Description
    def get_description(self):
        return self._description

    def set_description(self, value):
        if value is None or str(value).strip() == "":
            raise ValueError("Description cannot be empty or whitespace.")
        self._description = str(value).strip()

    # Getter and Setter for Weight
    def get_weight(self):
        return self._weight

    def set_weight(self, value):
        if isinstance(value, bool):
            raise ValueError("Weight must be a valid number greater than 0.")
        try:
            number = float(value)
        except (TypeError, ValueError):
            raise ValueError("Weight must be a valid number greater than 0.")

        if not math.isfinite(number) or number <= 0:
            raise ValueError("Weight must be greater than 0.")
        self._weight = number

    # Public getter and private setter for DeliveryFee
    def get_delivery_fee(self):
        return self.__delivery_fee

    def __set_delivery_fee(self, value):
        if isinstance(value, bool):
            raise ValueError("Delivery fee must be a valid number greater than 0.")
        try:
            number = float(value)
        except (TypeError, ValueError):
            raise ValueError("Delivery fee must be a valid number greater than 0.")

        if not math.isfinite(number) or number <= 0:
            raise ValueError("Delivery fee must be greater than 0.")
        self.__delivery_fee = number

    # Getter and Setter for Destination (DeliveryAddress)
    def get_destination(self):
        return self._destination

    def set_destination(self, value):
        if not isinstance(value, DeliveryAddress):
            raise ValueError("Destination must be a DeliveryAddress object.")
        self._destination = value

    # EstimatedCost (overridden in subclasses)
    def get_estimated_cost(self):
        return self.__delivery_fee + (self._weight * 5)

    def UpdateDeliveryFee(self, new_fee):
        try:
            number = float(new_fee)
        except (TypeError, ValueError):
            return False

        if not math.isfinite(number) or number <= 0:
            return False

        self.__set_delivery_fee(number)
        return True

    def PrintShipment(self):
        print(f"Tracking Code  : {self.get_tracking_code()}")
        print(f"Description    : {self.get_description()}")
        print(f"Weight         : {self.get_weight():g} KG")
        print(f"Delivery Fee   : {self.get_delivery_fee():g} EGP")
        print(f"Destination    : {self.get_destination().GetFullAddress()}")
        print(f"Estimated Cost : {self.get_estimated_cost():g} EGP")


class StandardShipment(Shipment):
    def __init__(self, tracking_code, description, weight, delivery_fee, destination):
        super().__init__(tracking_code, description, weight, delivery_fee, destination)

    def PrintShipment(self):
        print("Standard Shipment")
        super().PrintShipment()


class ExpressShipment(Shipment):
    def __init__(self, tracking_code, description, weight, delivery_fee, destination, extra_fee):
        super().__init__(tracking_code, description, weight, delivery_fee, destination)
        self.__extra_fee = 0
        self.set_extra_fee(extra_fee)

    def get_extra_fee(self):
        return self.__extra_fee

    def set_extra_fee(self, value):
        if isinstance(value, bool):
            raise ValueError("Extra fee must be a valid number greater than or equal to 0.")
        try:
            number = float(value)
        except (TypeError, ValueError):
            raise ValueError("Extra fee must be a valid number greater than or equal to 0.")

        if not math.isfinite(number) or number < 0:
            raise ValueError("Extra fee must be greater than or equal to 0.")
        self.__extra_fee = number

    def get_estimated_cost(self):
        return self.get_delivery_fee() + (self.get_weight() * 5) + self.__extra_fee

    def PrintShipment(self):
        print("Express Shipment")
        print(f"Tracking Code  : {self.get_tracking_code()}")
        print(f"Description    : {self.get_description()}")
        print(f"Weight         : {self.get_weight():g} KG")
        print(f"Delivery Fee   : {self.get_delivery_fee():g} EGP")
        print(f"Extra Fee      : {self.get_extra_fee():g} EGP")
        print(f"Destination    : {self.get_destination().GetFullAddress()}")
        print(f"Estimated Cost : {self.get_estimated_cost():g} EGP")


class InternationalShipment(Shipment):
    def __init__(self, tracking_code, description, weight, delivery_fee, destination,
                 destination_country, customs_fee):
        super().__init__(tracking_code, description, weight, delivery_fee, destination)
        self._destination_country = ""
        self.__customs_fee = 0
        self.set_destination_country(destination_country)
        self.set_customs_fee(customs_fee)

    def get_destination_country(self):
        return self._destination_country

    def set_destination_country(self, value):
        if value is None or str(value).strip() == "":
            raise ValueError("Destination country cannot be null, empty, or whitespace.")
        self._destination_country = str(value).strip()

    def get_customs_fee(self):
        return self.__customs_fee

    def set_customs_fee(self, value):
        if isinstance(value, bool):
            raise ValueError("Customs fee must be a valid number greater than or equal to 0.")
        try:
            number = float(value)
        except (TypeError, ValueError):
            raise ValueError("Customs fee must be a valid number greater than or equal to 0.")

        if not math.isfinite(number) or number < 0:
            raise ValueError("Customs fee must be greater than or equal to 0.")
        self.__customs_fee = number

    def get_estimated_cost(self):
        return self.get_delivery_fee() + (self.get_weight() * 5) + self.__customs_fee

    def PrintShipment(self):
        print("International Shipment")
        print(f"Tracking Code      : {self.get_tracking_code()}")
        print(f"Description        : {self.get_description()}")
        print(f"Weight             : {self.get_weight():g} KG")
        print(f"Delivery Fee       : {self.get_delivery_fee():g} EGP")
        print(f"Destination Country: {self.get_destination_country()}")
        print(f"Customs Fee        : {self.get_customs_fee():g} EGP")
        print(f"Destination        : {self.get_destination().GetFullAddress()}")
        print(f"Estimated Cost     : {self.get_estimated_cost():g} EGP")


class DeliveryCenter:
    CAPACITY = 20

    def __init__(self, center_name):
        self._center_name = ""
        self.set_center_name(center_name)
        self.__shipments = [None] * DeliveryCenter.CAPACITY

    def get_center_name(self):
        return self._center_name

    def set_center_name(self, value):
        if value is None or str(value).strip() == "":
            raise ValueError("Center name cannot be empty or whitespace.")
        self._center_name = str(value).strip()

    # Indexer: get
    def __getitem__(self, index):
        if isinstance(index, int) and not isinstance(index, bool):
            if 0 <= index < DeliveryCenter.CAPACITY:
                return self.__shipments[index]
        return None

    # Indexer: set
    def __setitem__(self, index, shipment):
        if (isinstance(index, int) and not isinstance(index, bool)
                and 0 <= index < DeliveryCenter.CAPACITY):
            if shipment is None or isinstance(shipment, Shipment):
                self.__shipments[index] = shipment

    def AddShipment(self, shipment):
        if not isinstance(shipment, Shipment):
            return False

        for i in range(DeliveryCenter.CAPACITY):
            if self.__shipments[i] is None:
                self.__shipments[i] = shipment
                return True
        return False

    def FindShipment(self, tracking_code):
        if tracking_code is None:
            return None

        tracking_code = str(tracking_code).strip()
        for shipment in self.__shipments:
            if shipment is not None and shipment.get_tracking_code() == tracking_code:
                return shipment
        return None

    def RemoveShipment(self, tracking_code):
        if tracking_code is None:
            return False

        tracking_code = str(tracking_code).strip()
        for i in range(DeliveryCenter.CAPACITY):
            shipment = self.__shipments[i]
            if shipment is not None and shipment.get_tracking_code() == tracking_code:
                self.__shipments[i] = None
                return True
        return False

    def PrintAllShipments(self):
        print(f"\nDelivery Center : {self.get_center_name()}")
        print("=" * 45)
        has_shipments = False

        for shipment in self.__shipments:
            if shipment is not None:
                has_shipments = True
                shipment.PrintShipment()
                print("-" * 45)

        if not has_shipments:
            print("No shipments in the delivery center.")


# ===================== Helpers =====================

def read_number(prompt, cast):
    while True:
        try:
            return cast(input(prompt))
        except ValueError:
            print("Invalid number, try again.")


def read_address():
    while True:
        try:
            city = input("City: ")
            street = input("Street: ")
            building = read_number("Building number: ", int)
            return DeliveryAddress(city, street, building)
        except ValueError as error:
            print(f"Error: {error} Please enter the address again.")


def read_shipment_by_type(shipment_type):
    while True:
        try:
            tracking = input("Tracking code: ").strip()
            description = input("Description: ")
            weight = read_number("Weight (KG): ", float)
            fee = read_number("Delivery fee: ", float)
            address = read_address()

            if shipment_type == "standard":
                return StandardShipment(tracking, description, weight, fee, address)

            if shipment_type == "express":
                extra_fee = read_number("Extra fee: ", float)
                return ExpressShipment(tracking, description, weight, fee, address, extra_fee)

            if shipment_type == "international":
                country = input("Destination country: ")
                customs_fee = read_number("Customs fee: ", float)
                return InternationalShipment(
                    tracking, description, weight, fee, address, country, customs_fee
                )

        except ValueError as error:
            print(f"Error: {error} Please re-enter the shipment data.")


def demonstrate_address_copy():
    print("\n--- Delivery Address Copy Demonstration ---")

    original_address = DeliveryAddress("Cairo", "Tahrir Street", 15)
    copied_address = copy.copy(original_address)

    copied_address.City = "Alexandria"

    print(f"Original Address: {original_address.GetFullAddress()}")
    print(f"Copied Address  : {copied_address.GetFullAddress()}")


# ===================== Main =====================

def main():
    while True:
        try:
            center_name = input("Enter Delivery Center Name:\n")
            center = DeliveryCenter(center_name)
            break
        except ValueError as error:
            print(f"Error: {error}")

    print("\n--- Standard Shipment ---")
    std_shipment = read_shipment_by_type("standard")
    print("Shipment Added Successfully." if center.AddShipment(std_shipment)
          else "Delivery Center is full.")

    print("\n--- Express Shipment ---")
    exp_shipment = read_shipment_by_type("express")
    print("Shipment Added Successfully." if center.AddShipment(exp_shipment)
          else "Delivery Center is full.")

    print("\n--- International Shipment ---")
    int_shipment = read_shipment_by_type("international")
    print("Shipment Added Successfully." if center.AddShipment(int_shipment)
          else "Delivery Center is full.")

    # Print all shipments
    center.PrintAllShipments()

    # Search for a shipment
    search_code = input("\nEnter tracking code to search: ").strip()
    found = center.FindShipment(search_code)

    if found is not None:
        print("\nShipment Found:")
        found.PrintShipment()
    else:
        print("\nShipment not found.")

    # Remove a shipment
    remove_code = input("\nEnter tracking code to remove: ").strip()
    if center.RemoveShipment(remove_code):
        print("Shipment Removed Successfully.")
    else:
        print("Shipment not found.")

    # Print remaining shipments
    print("\nRemaining Shipments:")
    center.PrintAllShipments()

    # Keep the DeliveryAddress copy demonstration from Assignment 01
    demonstrate_address_copy()


if __name__ == "__main__":
    main()
