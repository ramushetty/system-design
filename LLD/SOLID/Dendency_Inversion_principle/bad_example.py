class WiredKeyboard:
    def connect(self):
        print("Wired keyboard connected via USB")

class WiredMouse:
    def connect(self):
        print("Wired mouse connected via USB")

class MacBook:
    def __init__(self):
        # High-level class depends directly on low-level classes
        self.keyboard = WiredKeyboard()
        self.mouse = WiredMouse()

    def initialize_peripherals(self):
        self.keyboard.connect()
        self.mouse.connect()

# Usage
mac = MacBook()
mac.initialize_peripherals()
