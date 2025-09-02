# If Class B is subtype of ClassA, then we should be able to replace object of A with B
# Without breaking the behaviour of the program 

# Subclass should extend the capability of parent class not narrow it down 



class Bike(ABC):
    @abstractmethod
    def start(self):
        """Start the bike, guaranteed to succeed"""
        pass

class PetrolBike(Bike):
    def start(self):
        print("Petrol engine started with kick or electric start")

class ElectricBike(Bike):
    def __init__(self, battery_level):
        self.battery_level = battery_level

    def start(self):
        if self.battery_level <= 0:
            # Instead of raising, fallback to charging behavior
            print("Battery depleted: switching to auxiliary power")
            self._charge_battery()
        print("Electric motor started silently")

    def _charge_battery(self):
        print("Charging battery to minimum level...")
        self.battery_level = 10

def ride_bike(bike: Bike):
    bike.start()
    print("Riding the bike now!")

# Usage
petrol = PetrolBike()
electric = ElectricBike(battery_level=0)

ride_bike(petrol)    # Petrol engine starts normally
ride_bike(electric)  # ElectricBike charges then starts – no unexpected error
