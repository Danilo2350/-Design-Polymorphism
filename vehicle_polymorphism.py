class Vehicle:
    def __init__(self, name, speed):
        self.name = name
        self.speed = speed
    
    def move(self):
        pass

class Car(Vehicle):
    def move(self):
        return f"{self.name} is driving at {self.speed} mph 🚗"

class Plane(Vehicle):
    def move(self):
        return f"{self.name} is flying at {self.speed} mph ✈️"

class Boat(Vehicle):
    def move(self):
        return f"{self.name} is sailing at {self.speed} mph ⛵"

class Bicycle(Vehicle):
    def move(self):
        return f"{self.name} is pedaling at {self.speed} mph 🚴"

# Create vehicle instances
vehicles = [
    Car("Tesla", 120),
    Plane("Boeing 747", 550),
    Boat("Yacht", 25),
    Bicycle("Mountain Bike", 15)
]

print("=== Vehicle Movement Demonstration ===")
for vehicle in vehicles:
    print(vehicle.move())
    
print("\n=== Polymorphism in Action ===")
def demonstrate_movement(vehicle):
    return vehicle.move()

for vehicle in vehicles:
    print(demonstrate_movement(vehicle))