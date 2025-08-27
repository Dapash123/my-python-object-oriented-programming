# Parent class: Car
class Car:
    def __init__(self, brand, model, year):   # fixed constructor
        self.brand = brand
        self.model = model
        self.year = year

    def car_info(self):
        return f"{self.year} {self.brand} {self.model}"
    
    def start_engine(self):
        return f"{self.brand} {self.model}'s engine has started!"
    

# Child class: ElectricCar (inherits from Car)
class ElectricCar(Car):
    def __init__(self, brand, model, year, battery_capacity):  #  fixed constructor
        super().__init__(brand, model, year)   #  call parent constructor
        self.__battery_capacity = battery_capacity   # encapsulated
        self.__charge_level = 100   # start with full charge
    
    def car_info(self):   # Polymorphism: override parent method
        return f"{self.year} {self.brand} {self.model} (Electric) - Battery: {self.__battery_capacity}kWh"
    
    def drive(self, distance):
        usage = distance * 0.5
        if usage <= self.__charge_level:
            self.__charge_level -= usage
            return f"Driving {distance}km... Battery now at {self.__charge_level:.1f}%"
        else:
            return "⚠️ Not enough charge to drive that distance!"
    
    # Getter for encapsulated battery level
    def get_charge_level(self):
        return f"Battery charge: {self.__charge_level:.1f}%"
    

# Child class: SportsCar (inherits from Car)
class SportsCar(Car):
    def __init__(self, brand, model, year, top_speed):  # ✅ fixed constructor
        super().__init__(brand, model, year)
        self.top_speed = top_speed
    
    def car_info(self):  # Polymorphism: override car_info
        return f"{self.year} {self.brand} {self.model} (Sports) - Top Speed: {self.top_speed} km/h"
    
    def race_mode(self):
        return f"{self.brand} {self.model} is now in Race Mode! Speeding up to {self.top_speed} km/h 🚀"
    

# ----------------------
# Testing the classes
# ----------------------

# Normal Car
car1 = Car("Toyota", "Corolla", 2020)
print(car1.car_info())
print(car1.start_engine())

print("\n--- Electric Car Example ---")
e_car = ElectricCar("Tesla", "Model 3", 2023, 75)
print(e_car.car_info())
print(e_car.drive(50))
print(e_car.get_charge_level())

print("\n--- Sports Car Example ---")
s_car = SportsCar("Ferrari", "488 GTB", 2022, 330)
print(s_car.car_info())
print(s_car.race_mode())
