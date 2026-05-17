from abc import ABC, abstractmethod

class Vehicle(ABC):
    number_of_vehicles = 0 # class attribute
    def __init__(self, brand, miles):
        self._brand = brand
        self._miles = miles
        Vehicle.number_of_vehicles += 1 # increment 1 to number_of_vehicles each time a vehicle is created

    @abstractmethod # abstract method which must be implemented in child classes
    def honk(self):
        pass
    @classmethod
    def get_number_of_vehicles(cls): # class method which returns the number of vehicles created
        return cls.number_of_vehicles
    @staticmethod
    def is_valid_color(color): # checks  if color is valid if it's in list of colors
        colors = ["red", "yellow", "green", "blue", "black", "white"]
        return color in colors
    def show_info(self):
        return f"{self._brand}, {self._miles}"
class Car(Vehicle):
    def __init__(self, brand, miles):
        super().__init__(brand, miles)
    def honk(self):
        print("beep")
class Truck(Vehicle):
    def __init__(self, brand, miles):
        super().__init__(brand, miles)
    def honk(self):
        print("BEEEEP")
class Motorcycle(Vehicle):
    def __init__(self, brand, miles):
        super().__init__(brand, miles)
    def honk(self):
        print("HONK HONK HONK")


car = Car("Genesis", 100)
truck = Truck("Ford", 125)
motorcycle = Motorcycle("Harley", 75)

vehicles = [car, truck, motorcycle]
for vehicle in vehicles: # each vehicle does something else when honk is called on that object
    vehicle.honk()

print(car.show_info())
print(truck.show_info())
print(motorcycle.show_info())
print(Vehicle.is_valid_color("red")) # True - in list of colors
print(Vehicle.is_valid_color("pink")) # False - not in list of colors
print(Vehicle.get_number_of_vehicles()) # 3 - car, truck, motorcycle
