from abc import ABC, abstractmethod

class Vehicle(ABC):
    @abstractmethod
    def has_engine(self):
        """Returns True if vehicle has an engine"""
        pass
    
    @abstractmethod
    def number_of_wheels(self):
        """Returns the number of wheels"""
        pass

class Car(Vehicle):
    def has_engine(self):
        return True
    
    def number_of_wheels(self):
        return 4

class Motorcycle(Vehicle):
    def has_engine(self):
        return True
    
    def number_of_wheels(self):
        return 2

class Bicycle(Vehicle):
    def has_engine(self):
        # Violates LSP: unexpected return for a "Vehicle"
        return False
    
    def number_of_wheels(self):
        return 2

# Client code that expects all vehicles to have engines
def service_vehicle(vehicle: Vehicle):
    if vehicle.has_engine():
        print(f"Servicing engine for {vehicle.__class__.__name__}")
        print(f"Vehicle has {vehicle.number_of_wheels()} wheels")
    else:
        # This should never happen according to our assumption
        raise Exception("Cannot service vehicle without engine!")

# Usage
car = Car()
motorcycle = Motorcycle()
bicycle = Bicycle()

service_vehicle(car)        # Works fine
service_vehicle(motorcycle) # Works fine
service_vehicle(bicycle)    # Raises exception - breaks LSP!
