from abc import ABC, abstractmethod

# Step 1: Define Strategy Interface
class DriveStrategy(ABC):
    @abstractmethod
    def drive(self) -> None:
        pass

# Step 2: Implement Concrete Strategies for Different Vehicle Types
class SportsVehicleDriveStrategy(DriveStrategy):
    def drive(self) -> None:
        print("Sports Vehicle Drive:")
        print("- High-performance engine engaged")
        print("- Sport mode activated")
        print("- Aggressive acceleration")
        print("- Dynamic handling")

class PassengerVehicleDriveStrategy(DriveStrategy):
    def drive(self) -> None:
        print("Passenger Vehicle Drive:")
        print("- Comfort mode enabled")
        print("- Smooth acceleration")
        print("- Fuel-efficient driving")
        print("- Stability prioritized")

class OffRoadVehicleDriveStrategy(DriveStrategy):
    def drive(self) -> None:
        print("Off-Road Vehicle Drive:")
        print("- 4WD system activated")
        print("- All-terrain mode")
        print("- High ground clearance utilized")
        print("- Traction control engaged")

# New strategy can be added without modifying existing code
class ElectricVehicleDriveStrategy(DriveStrategy):
    def drive(self) -> None:
        print("Electric Vehicle Drive:")
        print("- Silent electric motor")
        print("- Regenerative braking")
        print("- Eco mode enabled")
        print("- Battery optimization")

# Step 3: Base Vehicle Class (Context)
class Vehicle:
    def __init__(self, drive_strategy: DriveStrategy):
        self.drive_strategy = drive_strategy
    
    def set_drive_strategy(self, drive_strategy: DriveStrategy):
        """Change driving behavior at runtime"""
        self.drive_strategy = drive_strategy
    
    def drive(self):
        """Delegate driving behavior to the strategy"""
        self.drive_strategy.drive()

# Step 4: Specific Vehicle Classes
class SportsVehicle(Vehicle):
    def __init__(self):
        super().__init__(SportsVehicleDriveStrategy())   # similar as vehicle(SportsVehicleDriveStrategy())

class PassengerVehicle(Vehicle):
    def __init__(self):
        super().__init__(PassengerVehicleDriveStrategy())

class OffRoadVehicle(Vehicle):
    def __init__(self):
        super().__init__(OffRoadVehicleDriveStrategy())

# Usage
print("=== Creating Different Vehicles ===")
sports_car = SportsVehicle()
family_car = PassengerVehicle()
jeep = OffRoadVehicle()

print("\n=== Testing Drive Behaviors ===")
sports_car.drive()
print()
family_car.drive()
print()
jeep.drive()

print("\n=== Runtime Strategy Switching ===")
# A sports car can switch to passenger mode for city driving
print("Sports car switching to passenger mode:")
sports_car.set_drive_strategy(PassengerVehicleDriveStrategy())
sports_car.drive()

print("\n=== Adding New Vehicle Type ===")
# New electric vehicle strategy without modifying existing code
electric_strategy = ElectricVehicleDriveStrategy()
tesla = Vehicle(electric_strategy)
tesla.drive()
