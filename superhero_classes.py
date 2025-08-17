class Superhero:
    def __init__(self, name, power, strength):
        self.name = name
        self.power = power
        self.strength = strength
        self.health = 100
    
    def attack(self):
        return f"{self.name} uses {self.power}!"
    
    def defend(self):
        return f"{self.name} defends with strength {self.strength}!"

class FlyingHero(Superhero):
    def __init__(self, name, power, strength, flight_speed):
        super().__init__(name, power, strength)
        self.flight_speed = flight_speed
    
    def move(self):
        return f"{self.name} flies at {self.flight_speed} mph!"

class GroundHero(Superhero):
    def __init__(self, name, power, strength, running_speed):
        super().__init__(name, power, strength)
        self.running_speed = running_speed
    
    def move(self):
        return f"{self.name} runs at {self.running_speed} mph!"

class WaterHero(Superhero):
    def __init__(self, name, power, strength, swim_speed):
        super().__init__(name, power, strength)
        self.swim_speed = swim_speed
    
    def move(self):
        return f"{self.name} swims at {self.swim_speed} mph!"

# Create superhero instances
superman = FlyingHero("Superman", "Heat Vision", 95, 1000)
flash = GroundHero("Flash", "Super Speed", 70, 2000)
aquaman = WaterHero("Aquaman", "Water Control", 85, 150)

# Demonstrate polymorphism
heroes = [superman, flash, aquaman]

print("=== Superhero Demonstration ===")
for hero in heroes:
    print(f"Hero: {hero.name}")
    print(f"Power: {hero.power}")
    print(f"Attack: {hero.attack()}")
    print(f"Movement: {hero.move()}")
    print("-" * 30)