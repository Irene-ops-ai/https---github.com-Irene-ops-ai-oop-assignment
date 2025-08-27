# ============================================================
# Assignment 1: Design Your Own Class! 🏗️
# Topic: Smartphone & GamingPhone Example
# Covers: Attributes, Methods, Constructors, Inheritance, Encapsulation
# ============================================================

class Smartphone:
    def __init__(self, brand, model, battery):
        # Attributes
        self.brand = brand
        self.model = model
        self.__battery = battery   # private attribute (encapsulation)

    # Method: show phone info
    def phone_info(self):
        return f"{self.brand} {self.model} with {self.__battery}% battery"

    # Method: safely charge battery
    def charge(self, amount):
        if amount > 0:
            self.__battery = min(100, self.__battery + amount)  # max 100%
            print(f"🔋 Charged! Battery is now {self.__battery}%")
        else:
            print("⚠️ Invalid charge amount.")


# Inheritance: GamingPhone extends Smartphone
class GamingPhone(Smartphone):
    def __init__(self, brand, model, battery, cooling_system):
        # Call parent constructor
        super().__init__(brand, model, battery)
        self.cooling_system = cooling_system

    # Polymorphism: override phone_info()
    def phone_info(self):
        return f"{self.brand} {self.model} [Gaming Edition] with {self.cooling_system} cooling"


# Test Assignment 1
print("=== Assignment 1: Smartphone Classes ===")
phone1 = Smartphone("Samsung", "S24", 70)
print(phone1.phone_info())
phone1.charge(20)

gaming_phone = GamingPhone("Asus", "ROG 6", 90, "LiquidCool")
print(gaming_phone.phone_info())


# ============================================================
# Activity 2: Polymorphism Challenge 🎭
# Topic: Vehicles Example
# Covers: Polymorphism (same method, different behaviors)
# ============================================================

class Vehicle:
    def move(self):
        print("This vehicle moves in some way.")

class Car(Vehicle):
    def move(self):
        print("🚗 Driving on the road.")

class Plane(Vehicle):
    def move(self):
        print("✈️ Flying in the sky.")

class Boat(Vehicle):
    def move(self):
        print("🚤 Sailing on water.")


# Test Activity 2
print("\n=== Activity 2: Vehicle Polymorphism ===")
vehicles = [Car(), Plane(), Boat()]
for v in vehicles:
    v.move()
