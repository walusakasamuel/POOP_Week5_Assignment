#ACTIVITY 2:  Polymorphism Challenge! 🎭

#Create a program that includes animals or vehicles with the same action (like move()).
#However, make each class define move() differently (for example, Car.move()
#  prints "Driving" 🚗, while Plane.move() prints "Flying" ✈️).


#Vehicles.py
class Vehicle:
    def move(self):
        pass

class Car(Vehicle):
    def move(self):
        print("Driving 🚗")

class Plane(Vehicle):
    def move(self):
        print("Flying ✈️")

class Boat(Vehicle):
    def move(self):
        print("Sailing ⛵")

# Create instances of the classes
car = Car()
plane = Plane()
boat = Boat()

# Call the move() method on each instance
print("Demonstrating polymorphism:")
for vehicle in [car, plane, boat]:
    vehicle.move()