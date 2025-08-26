#Assignment 1: Design Your Own Class! 🏗️
#1. Create a class representing anything you like (a Smartphone, Book, or even a Superhero!).
#2. Add attributes and methods to bring the class to life!
#3. Use constructors to initialize each object with unique values.
#4. Add an inheritance layer to explore polymorphism or encapsulation.

# smartphone.py

class Smartphone: #Create a class named Smartphone
    """A class representing a smartphone."""
    def __init__(self, model, brand, storage, battery):  #attributes
        self.brand = brand
        self.model = model
        self.storage = storage
        self.__battery = battery  # Encapsulation: private attribute

    def get_battery(self):
        """Getter for battery level."""
        return self.__battery

    def charge(self, amount):
        """Charge the phone by a certain amount."""
        self.__battery = min(100, self.__battery + amount)
        print(f"{self.model} charged to {self.__battery}%.")

    def use(self, hours):
        """Use the phone for a number of hours, reducing battery."""
        usage = hours * 10
        self.__battery = max(0, self.__battery - usage)
        print(f"{self.model} used for {hours} hours. Battery: {self.__battery}%.")

    def phone_info(self):
        """Display phone information."""
        print(f"Brand: {self.brand}, Model: {self.model}, Storage: {self.storage}GB, Battery: {self.__battery}%")

# Subclass to demonstrate inheritance
class GamingPhone(Smartphone):
    def __init__(self, brand, model, storage, battery, cooling_system):
        super().__init__(brand, model, storage, battery)
        self.cooling_system = cooling_system

    def use(self, hours):
        """Override use to consume more battery for gaming."""
        usage = hours * 20
        self._Smartphone__battery = max(0, self._Smartphone__battery - usage)
        print(f"{self.model} (Gaming Mode) used for {hours} hours. Battery: {self.get_battery()}%. Cooling system: {self.cooling_system}")


