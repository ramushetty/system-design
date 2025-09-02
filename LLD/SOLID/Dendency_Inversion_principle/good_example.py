from abc import ABC, abstractmethod
# Class should depend on interfaces rather than concrete classes
# Step 1: Define abstractions for peripherals
class Keyboard(ABC):
    @abstractmethod
    def connect(self):
        pass

class Mouse(ABC):
    @abstractmethod
    def connect(self):
        pass

# Step 2: Low-level implementations depend on abstractions
class WiredKeyboard(Keyboard):
    def connect(self):
        print("Wired keyboard connected via USB")

class WirelessKeyboard(Keyboard):
    def connect(self):
        print("Wireless keyboard connected via Bluetooth")

class WiredMouse(Mouse):
    def connect(self):
        print("Wired mouse connected via USB")

class WirelessMouse(Mouse):
    def connect(self):
        print("Wireless mouse connected via Bluetooth")

# Step 3: High-level MacBook depends only on abstractions
class MacBook:
    def __init__(self, keyboard: Keyboard, mouse: Mouse):
        self.keyboard = keyboard
        self.mouse = mouse

    def initialize_peripherals(self):
        self.keyboard.connect()
        self.mouse.connect()

# Usage with dependency injection
wired_kb = WiredKeyboard()
wired_mouse = WiredMouse()
mac1 = MacBook(wired_kb, wired_mouse)
mac1.initialize_peripherals()
# Output:
# Wired keyboard connected via USB
# Wired mouse connected via USB

bluetooth_kb = WirelessKeyboard()
bluetooth_mouse = WirelessMouse()
mac2 = MacBook(bluetooth_kb, bluetooth_mouse)
mac2.initialize_peripherals()
# Output:
# Wireless keyboard connected via Bluetooth
# Wireless mouse connected via Bluetooth
