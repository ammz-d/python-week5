
class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    def vehicle_info(self):
        return f"{self.brand} {self.model}"
class Car(Vehicle):
    def __init__(self, brand, model, year, fuel_type):
        super().__init__(brand, model)
        self.year = year
        self.fuel_type = fuel_type
        self.fuel_level = 100  
    def drive(self, distance):
        fuel_used = distance * 0.2  
        self.fuel_level -= fuel_used
        if self.fuel_level < 0:
            self.fuel_level = 0
        print(f" {self.brand} {self.model} drove {distance} km. Fuel left: {self.fuel_level:.1f}%")
    def refuel(self):
        self.fuel_level = 100
        print(f" {self.brand} {self.model} is refueled to full tank.")
    def vehicle_info(self):
        return f"Car: {self.brand} {self.model} ({self.year}) - Fuel: {self.fuel_type}"
car1 = Car("Toyota", "Corolla", 2020, "Petrol")
car2 = Car("Tesla", "Model 3", 2023, "Electric")
print(car1.vehicle_info())
car1.drive(50)
car1.refuel()
print()
print(car2.vehicle_info())
car2.drive(120)
