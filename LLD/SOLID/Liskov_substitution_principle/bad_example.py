class Bike:
    def start(self):
        """Start the bike engine"""
        raise NotImplementedError

class PetrolBike(Bike):
    def start(self):
        print("Petrol engine started with kick or electric start")

class ElectricBike(Bike):
    def __init__(self, battery_level):
        self.battery_level = battery_level

    # Violation: cannot start if battery low, breaking expectation
    def start(self):
        if self.battery_level <= 0:
            raise Exception("Cannot start: battery depleted")
        print("Electric motor started silently")

def ride_bike(bike: Bike):
    bike.start()
    print("Riding the bike now!")

# Usage
petrol = PetrolBike()
electric = ElectricBike(battery_level=0)

ride_bike(petrol)   # Works fine
ride_bike(electric) # Raises Exception unexpectedly – breaks LSP





# from abc import ABC, abstractmethod

# class Bike(ABC):
#     @abstractmethod
#     def start(self):
#         """Start the bike engine"""
#         pass

# class PetrolBike(Bike):
#     def start(self):
#         print("Petrol engine started with kick or electric start")

# class ElectricBike(Bike):
#     def __init__(self, battery_level):
#         self.battery_level = battery_level

#     # Still violating LSP by raising unexpectedly
#     def start(self):
#         if self.battery_level <= 0:
#             raise Exception("Cannot start: battery depleted")
#         print("Electric motor started silently")
