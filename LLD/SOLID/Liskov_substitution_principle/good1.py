from abc import ABC, abstractmethod

# Base class for all vehicles
class Vehicle(ABC):
    @abstractmethod
    def number_of_wheels(self):
        """Returns the number of wheels"""
        pass

# Separate hierarchy for motorized vehicles
class MotorVehicle(Vehicle):
    @abstractmethod
    def has_engine(self):
        """Returns True - all motor vehicles have engines"""
        return True
    
    @abstractmethod
    def start_engine(self):
        """Start the engine"""
        pass

# Separate hierarchy for human-powered vehicles
class HumanPoweredVehicle(Vehicle):
    @abstractmethod
    def pedal(self):
        """Pedal the vehicle"""
        pass

# Motor vehicle implementations
class Car(MotorVehicle):
    def has_engine(self):
        return True
    
    def number_of_wheels(self):
        return 4
    
    def start_engine(self):
        print("Car engine started")

class Motorcycle(MotorVehicle):
    def has_engine(self):
        return True
    
    def number_of_wheels(self):
        return 2
    
    def start_engine(self):
        print("Motorcycle engine started")

# Human-powered vehicle implementation
class Bicycle(HumanPoweredVehicle):
    def number_of_wheels(self):
        return 2
    
    def pedal(self):
        print("Pedaling the bicycle")

# Client code for motor vehicles only
def service_motor_vehicle(vehicle: MotorVehicle):
    print(f"Servicing engine for {vehicle.__class__.__name__}")
    vehicle.start_engine()
    print(f"Motor vehicle has {vehicle.number_of_wheels()} wheels")

# Client code for human-powered vehicles
def ride_human_powered_vehicle(vehicle: HumanPoweredVehicle):
    print(f"Riding {vehicle.__class__.__name__}")
    vehicle.pedal()
    print(f"Vehicle has {vehicle.number_of_wheels()} wheels")

# Client code for any vehicle (only common behavior)
def count_wheels(vehicle: Vehicle):
    print(f"{vehicle.__class__.__name__} has {vehicle.number_of_wheels()} wheels")

# Usage
car = Car()
motorcycle = Motorcycle()
bicycle = Bicycle()

# Motor vehicles can be substituted safely
service_motor_vehicle(car)        # Works
service_motor_vehicle(motorcycle) # Works

# Human-powered vehicles work with their specific methods
ride_human_powered_vehicle(bicycle) # Works

# All vehicles can be counted safely
count_wheels(car)      # Works
count_wheels(motorcycle) # Works  
count_wheels(bicycle)    # Works
