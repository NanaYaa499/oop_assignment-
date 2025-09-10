# 🏗️ Assignment 1: Design Your Own Class - Superhero Theme!

class Superhero:
    """Base Superhero class with common attributes and methods"""
    
    def __init__(self, name, real_name, power_level=50):
        # Private attributes (encapsulation)
        self.__name = name
        self.__real_name = real_name
        self.__power_level = power_level
        self.__energy = 100
        self.__is_active = True
    
    # Getter methods (encapsulation)
    def get_name(self):
        return self.__name
    
    def get_power_level(self):
        return self.__power_level
    
    def get_energy(self):
        return self.__energy
    
    # Methods
    def introduce(self):
        return f"I am {self.__name}! Ready to protect the world!"
    
    def use_power(self):
        if self.__energy >= 20:
            self.__energy -= 20
            return f"{self.__name} uses their power! Energy: {self.__energy}%"
        else:
            return f"{self.__name} is too tired to use powers!"
    
    def rest(self):
        self.__energy = min(100, self.__energy + 30)
        return f"{self.__name} rests. Energy restored to {self.__energy}%"
    
    def display_info(self):
        return f"""
🦸 Superhero Info:
Name: {self.__name}
Real Name: {self.__real_name}
Power Level: {self.__power_level}
Energy: {self.__energy}%
Status: {'Active' if self.__is_active else 'Inactive'}
        """

# 🧬 Inheritance Layer - Specialized Superhero Types

class TechHero(Superhero):
    """Tech-based superhero with gadgets"""
    
    def __init__(self, name, real_name, power_level=50, gadget_count=3):
        super().__init__(name, real_name, power_level)
        self.gadget_count = gadget_count
        self.gadgets = ["Smart Suit", "Energy Shield", "Drone Companion"]
    
    def use_power(self):
        # Polymorphism - different implementation of use_power
        if self.get_energy() >= 15 and self.gadget_count > 0:
            base_result = super().use_power()
            self.gadget_count -= 1
            return f"{base_result} 🔧 Used gadget! Remaining: {self.gadget_count}"
        else:
            return f"{self.get_name()} needs to recharge gadgets!"
    
    def repair_gadgets(self):
        self.gadget_count = min(5, self.gadget_count + 2)
        return f"🔧 Gadgets repaired! Count: {self.gadget_count}"

class MysticHero(Superhero):
    """Magic-based superhero with spells"""
    
    def __init__(self, name, real_name, power_level=50, mana=100):
        super().__init__(name, real_name, power_level)
        self.mana = mana
        self.spells = ["Lightning Bolt", "Healing Light", "Force Shield"]
    
    def use_power(self):
        # Polymorphism - different implementation of use_power
        if self.get_energy() >= 10 and self.mana >= 25:
            base_result = super().use_power()
            self.mana -= 25
            spell = self.spells[len(self.spells) % 3]
            return f"{base_result} ✨ Cast {spell}! Mana: {self.mana}"
        else:
            return f"{self.get_name()} needs more mana or energy!"
    
    def meditate(self):
        self.mana = min(100, self.mana + 40)
        return f"🧘 Meditated and restored mana to {self.mana}"

# 🎭 Assignment 2: Polymorphism Challenge - Transportation System

class Vehicle:
    """Base Vehicle class"""
    
    def __init__(self, name, max_speed):
        self.name = name
        self.max_speed = max_speed
    
    def move(self):
        """Base move method - to be overridden by subclasses"""
        return f"{self.name} is moving"
    
    def get_info(self):
        return f"{self.name} (Max Speed: {self.max_speed} km/h)"

class Car(Vehicle):
    """Car class with specific movement"""
    
    def __init__(self, name, max_speed=120, fuel_type="Gasoline"):
        super().__init__(name, max_speed)
        self.fuel_type = fuel_type
    
    def move(self):
        # Polymorphism - Car's specific implementation
        return f"🚗 {self.name} is driving on the road at {self.max_speed} km/h"
    
    def honk(self):
        return f"🚗 {self.name} goes BEEP BEEP!"

class Plane(Vehicle):
    """Plane class with specific movement"""
    
    def __init__(self, name, max_speed=800, altitude=10000):
        super().__init__(name, max_speed)
        self.altitude = altitude
    
    def move(self):
        # Polymorphism - Plane's specific implementation
        return f"✈️ {self.name} is flying at {self.altitude}m altitude, speed {self.max_speed} km/h"
    
    def takeoff(self):
        return f"✈️ {self.name} is taking off! Ready for flight!"

class Boat(Vehicle):
    """Boat class with specific movement"""
    
    def __init__(self, name, max_speed=50, water_type="Ocean"):
        super().__init__(name, max_speed)
        self.water_type = water_type
    
    def move(self):
        # Polymorphism - Boat's specific implementation
        return f"🚢 {self.name} is sailing across the {self.water_type} at {self.max_speed} km/h"
    
    def anchor(self):
        return f"⚓ {self.name} drops anchor!"

class Bicycle(Vehicle):
    """Bicycle class with specific movement"""
    
    def __init__(self, name, max_speed=30, gear_count=21):
        super().__init__(name, max_speed)
        self.gear_count = gear_count
    
    def move(self):
        # Polymorphism - Bicycle's specific implementation
        return f"🚴 {self.name} is pedaling with {self.gear_count} gears at {self.max_speed} km/h"
    
    def ring_bell(self):
        return f"🔔 {self.name} goes RING RING!"

# 🚀 DEMO SECTION - Let's see everything in action!

def main():
    print("=" * 60)
    print("🏗️  ASSIGNMENT 1: SUPERHERO CLASS DEMONSTRATION")
    print("=" * 60)
    
    # Create different types of superheroes
    heroes = [
        Superhero("Captain Courage", "John Smith", 75),
        TechHero("Iron Phoenix", "Sarah Chen", 85, 4),
        MysticHero("Mystic Storm", "Elena Rodriguez", 90, 100)
    ]
    
    # Demonstrate each hero
    for hero in heroes:
        print(hero.display_info())
        print(hero.introduce())
        print(hero.use_power())
        print(hero.use_power())  # Use power again to show energy depletion
        print(hero.rest())
        print("-" * 40)
    
    # Special methods for specialized heroes
    print("\n🔧 Tech Hero Special Actions:")
    tech_hero = heroes[1]
    print(tech_hero.repair_gadgets())
    
    print("\n✨ Mystic Hero Special Actions:")
    mystic_hero = heroes[2]
    print(mystic_hero.meditate())
    
    print("\n" + "=" * 60)
    print("🎭  ASSIGNMENT 2: POLYMORPHISM CHALLENGE")
    print("=" * 60)
    
    # Create different vehicles
    vehicles = [
        Car("Tesla Model S", 250, "Electric"),
        Plane("Boeing 737", 850, 11000),
        Boat("Ocean Explorer", 45, "Pacific Ocean"),
        Bicycle("Mountain Cruiser", 35, 18)
    ]
    
    # Demonstrate polymorphism - same method name, different behavior
    print("🚀 Polymorphism in Action - All vehicles moving:")
    print("-" * 50)
    
    for vehicle in vehicles:
        print(f"📍 {vehicle.get_info()}")
        print(f"   {vehicle.move()}")
        print()
    
    # Demonstrate specific methods for each vehicle type
    print("🎯 Vehicle-Specific Actions:")
    print("-" * 30)
    
    car = vehicles[0]
    print(car.honk())
    
    plane = vehicles[1]
    print(plane.takeoff())
    
    boat = vehicles[2]
    print(boat.anchor())
    
    bicycle = vehicles[3]
    print(bicycle.ring_bell())
    
    print("\n🎉 Demonstration Complete!")
    print("✅ Encapsulation: Private attributes with getter methods")
    print("✅ Inheritance: TechHero and MysticHero inherit from Superhero")
    print("✅ Polymorphism: Same method names, different implementations")
    print("✅ Constructors: All classes use __init__ to initialize objects")

# Run the demonstration
if __name__ == "__main__":
    main()