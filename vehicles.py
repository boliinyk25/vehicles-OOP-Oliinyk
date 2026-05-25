class Vehicle:
    def __init__(self, make, model, year, weight):
        self.make = make
        self.model = model
        self.year = year
        self.weight = weight

    def start_engine(self):
        print("The engine is starting...")

    def info(self):
        print(f"{self.year} {self.make} {self.model} ({self.weight} kg)")


class Car(Vehicle):
    def __init__(self, make, model, year, weight, num_doors, num_passengers):
        super().__init__(make, model, year, weight)
        self.num_doors = num_doors
        self.num_passengers = num_passengers

    def start_engine(self):
        print("The car's engine is starting silently...")

    def drive(self):
        print("The car is driving.")


class Truck(Vehicle):
    def __init__(self, make, model, year, weight, cargo_capacity, towing_capacity):
        super().__init__(make, model, year, weight)
        self.cargo_capacity = cargo_capacity
        self.towing_capacity = towing_capacity

    def start_engine(self):
        print("The truck's engine is starting...")

    def haul(self):
        print("The truck is hauling cargo.")


class Motorcycle(Vehicle):
    def __init__(self, make, model, year, weight, num_wheels, has_sidecar):
        super().__init__(make, model, year, weight)
        self.num_wheels = num_wheels
        self.has_sidecar = has_sidecar

    def start_engine(self):
        print("The motorcycle's engine is starting...")

    def ride(self):
        print("The motorcycle is riding.")


my_car = Car("Tesla", "Model 3", 2023, 1765, 4, 5)
my_truck = Truck("Rivian", "R1T", 2023, 3206, 800, 5000)
my_motorcycle = Motorcycle("Yamaha", "MT-07", 2023, 184, 2, False)

my_car.info()
my_car.start_engine()
my_car.drive()

my_truck.info()
my_truck.start_engine()
my_truck.haul()

my_motorcycle.info()
my_motorcycle.start_engine()
my_motorcycle.ride()

vehicles = [my_car, my_truck, my_motorcycle]
for vehicle in vehicles:
    vehicle.start_engine()
