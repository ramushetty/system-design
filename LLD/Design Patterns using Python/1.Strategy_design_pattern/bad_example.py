class Vehicle:
    def __init__(self, vehicle_type):
        self.vehicle_type = vehicle_type
    
    def drive(self):
        # Violates Open-Closed Principle - needs modification for new vehicle types
        if self.vehicle_type == "sports":
            print("Sports Vehicle Drive:")
            print("- High-performance engine engaged")
            print("- Sport mode activated")
            print("- Aggressive acceleration")
            print("- Dynamic handling")
            
        elif self.vehicle_type == "passenger":
            print("Passenger Vehicle Drive:")
            print("- Comfort mode enabled")
            print("- Smooth acceleration")
            print("- Fuel-efficient driving")
            print("- Stability prioritized")
            
        elif self.vehicle_type == "off_road":
            print("Off-Road Vehicle Drive:")
            print("- 4WD system activated")
            print("- All-terrain mode")
            print("- High ground clearance utilized")
            print("- Traction control engaged")
            
        # Adding new vehicle type requires modifying this method
        elif self.vehicle_type == "electric":
            print("Electric Vehicle Drive:")
            print("- Silent electric motor")
            print("- Regenerative braking")
            print("- Eco mode enabled")
            print("- Battery optimization")
        else:
            raise ValueError(f"Unsupported vehicle type: {self.vehicle_type}")

# Usage
sports_car = Vehicle("sports")
sports_car.drive()

family_car = Vehicle("passenger")
family_car.drive()

suv = Vehicle("off_road")
suv.drive()
