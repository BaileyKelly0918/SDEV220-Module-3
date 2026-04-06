# Bailey Kelly
# Lists Functions and Classes
# Takes inputs for a vehicle, and using classes, it outputs the details of the vehicle

class Vehicle:
    def __init__(self, vehicle_type):
        self.vehicle_type = vehicle_type

class Automobile(Vehicle):
    def __init__(self, year, make, model, doors, roof):
        super().__init__("car")
        self.year = year
        self.make = make
        self.model = model
        self.doors = doors
        self.roof = roof

    def display_info(self):
        print(f"Vehicle type: {self.vehicle_type}")
        print(f"Year: {self.year}")
        print(f"Make: {self.make}")
        print(f"Model: {self.model}")
        print(f"Number of doors: {self.doors}")
        print(f"Type of roof: {self.roof}")

def main():
    print("Enter car details:")

    year = input("Year: ")
    make = input("Make: ")
    model = input("Model: ")

    while True:
        doors = input("Number of doors (2 or 4): ")
        if doors in ["2", "4"]:
            break
        else:
            print("Please enter 2 or 4.")

    while True:
        roof = input("Type of roof (solid or sunroof): ").lower()
        if roof in ["solid", "sunroof"]:
            break
        else:
            print("Please enter 'solid' or 'sunroof'.")

    car = Automobile(year, make, model, doors, roof)

    print("\nVehicle Information:")
    car.display_info()

if __name__ == "__main__":
    main()
