# Assignment: Object-Oriented Programming in Python
# Student: Glory Mukami
# Course: Python OOP Concepts
# Date: August 2025

# -----------------------------------------------------------
# Part 1: Design Your Own Class 🏗️
# Example: Smartphone Class with attributes and methods
# -----------------------------------------------------------

class Smartphone:
    def __init__(self, brand, model, battery):
        # Attributes (characteristics)
        self.brand = brand
        self.model = model
        self.battery = battery  # battery % left

    # Method (behavior)
    def call(self, number):
        print(f"{self.brand} {self.model} is calling {number}...")

    def charge(self, amount):
        self.battery += amount
        if self.battery > 100:
            self.battery = 100
        print(f"Battery charged to {self.battery}%")

# Create objects of Smartphone
phone1 = Smartphone("Samsung", "Galaxy S23", 80)
phone2 = Smartphone("iPhone", "14 Pro", 50)

print("\n--- Smartphone Demo ---")
phone1.call("0748242309")
phone2.charge(30)


# -----------------------------------------------------------
# Part 2: Inheritance Example 👑
# Smartwatch inherits from Smartphone
# -----------------------------------------------------------

class Smartwatch(Smartphone):
    def __init__(self, brand, model, battery, strap_color):
        super().__init__(brand, model, battery)  # inherit from Smartphone
        self.strap_color = strap_color

    def track_steps(self):
        print(f"{self.brand} {self.model} is tracking steps 🏃‍♀️")

print("\n--- Smartwatch Demo ---")
watch1 = Smartwatch("Apple", "Watch 8", 90, "Black")
watch1.track_steps()
watch1.charge(5)


# -----------------------------------------------------------
# Part 3: Polymorphism Challenge 🎭
# Vehicles with same method name move(), but different outputs
# -----------------------------------------------------------

class Vehicle:
    def move(self):
        print("Vehicle is moving...")

class Car(Vehicle):
    def move(self):
        print("🚗 Driving on the road")

class Plane(Vehicle):
    def move(self):
        print("✈️ Flying in the sky")

class Boat(Vehicle):
    def move(self):
        print("🚤 Sailing on the water")

print("\n--- Polymorphism Demo ---")
vehicles = [Car(), Plane(), Boat()]

for v in vehicles:
    v.move()  # each class prints its own version of move()
