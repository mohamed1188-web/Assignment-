import copy


# ===================== Classes =====================

class DeliveryAddress:
    def __init__(self, city, street, building_number):
        self.City = city
        self.Street = street
        self.BuildingNumber = building_number

    def GetFullAddress(self):
        return f"{self.BuildingNumber} {self.Street}, {self.City}"


class Shipment:
    def __init__(self, tracking_code, description, weight, delivery_fee, destination):
        self._tracking_code = tracking_code
        self._description = ""
        self._weight = 0
        self._delivery_fee = 0
        # Use the properties so validation is applied
        self.Description = description
        self.Weight = weight
        self.__set_fee(delivery_fee)
        self.Destination = destination

    # TrackingCode: read-only
    @property
    def TrackingCode(self):
        return self._tracking_code

    # Description: read/write with validation
    @property
    def Description(self):
        return self._description

    @Description.setter
    def Description(self, value):
        if value is None or str(value).strip() == "":
            raise ValueError("Description cannot be empty.")
        self._description = str(value).strip()

    # Weight: read/write with validation
    @property
    def Weight(self):
        return self._weight

    @Weight.setter
    def Weight(self, value):
        if value <= 0:
            raise ValueError("Weight must be greater than 0.")
        self._weight = value

    # DeliveryFee: public getter, private setter
    @property
    def DeliveryFee(self):
        return self._delivery_fee

    def __set_fee(self, value):
        if value < 0:
            raise ValueError("Delivery fee cannot be negative.")
        self._delivery_fee = value

    # EstimatedCost: calculated property
    @property
    def EstimatedCost(self):
        return self._delivery_fee + (self._weight * 5)

    def UpdateDeliveryFee(self, new_fee):
        if new_fee > 0:
            self.__set_fee(new_fee)

    def PrintShipment(self):
        print(f"Tracking Code  : {self.TrackingCode}")
        print(f"Description    : {self.Description}")
        print(f"Weight         : {self.Weight}")
        print(f"Delivery Fee   : {self.DeliveryFee}")
        print(f"Destination    : {self.Destination.GetFullAddress()}")
        print(f"Estimated Cost : {self.EstimatedCost}")


class DeliveryCenter:
    CAPACITY = 10

    def __init__(self):
        self._shipments = [None] * DeliveryCenter.CAPACITY

    # Indexer: get
    def __getitem__(self, index):
        if 0 <= index < DeliveryCenter.CAPACITY:
            return self._shipments[index]
        return None

    # Indexer: set
    def __setitem__(self, index, shipment):
        if 0 <= index < DeliveryCenter.CAPACITY:
            self._shipments[index] = shipment

    def AddShipment(self, shipment):
        for i in range(DeliveryCenter.CAPACITY):
            if self._shipments[i] is None:
                self._shipments[i] = shipment
                return True
        return False


# ===================== Helpers =====================

def read_number(prompt, cast):
    while True:
        try:
            return cast(input(prompt))
        except ValueError:
            print("Invalid number, try again.")


def read_shipment(n):
    print(f"\n--- Enter data for shipment {n} ---")
    tracking = input("Tracking code: ").strip()
    while True:
        try:
            description = input("Description: ")
            weight = read_number("Weight: ", float)
            fee = read_number("Delivery fee: ", float)
            city = input("City: ")
            street = input("Street: ")
            building = read_number("Building number: ", int)
            address = DeliveryAddress(city, street, building)
            return Shipment(tracking, description, weight, fee, address)
        except ValueError as e:
            print(f"Error: {e} Please re-enter the shipment data.")


# ===================== Main =====================

def main():
    # a. Create a DeliveryCenter
    center = DeliveryCenter()

    # b + c. Read three shipments and add them
    for i in range(1, 4):
        shipment = read_shipment(i)
        if not center.AddShipment(shipment):
            print("Delivery center is full!")

    # d. Print the three shipments using the indexer
    print("\n===== All Shipments =====")
    for i in range(3):
        s = center[i]
        if s is not None:
            print(f"\nShipment #{i + 1}")
            s.PrintShipment()

    # e + f. Search by tracking code
    code = input("\nEnter a tracking code to search: ").strip()
    found = None
    for i in range(DeliveryCenter.CAPACITY):
        s = center[i]
        if s is not None and s.TrackingCode == code:
            found = s
            break

    print()
    if found is not None:
        found.PrintShipment()
    else:
        print("Shipment not found.")

    # g. Demonstrate DeliveryAddress copy behavior
    print("\n===== DeliveryAddress Copy Demo =====")
    original = DeliveryAddress("Cairo", "Tahrir St", 10)
    clone = copy.copy(original)   # real copy (b = a would only copy the reference)
    clone.City = "Alexandria"
    clone.Street = "Corniche St"
    clone.BuildingNumber = 99
    print("Original:", original.GetFullAddress())
    print("Copy    :", clone.GetFullAddress())


main()
