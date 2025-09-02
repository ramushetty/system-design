from abc import ABC, abstractmethod

# Open for extension but closed for Modification 
# : Classes should be closed for modification but open for extension



# Marker remains unchanged
class Marker:
    def __init__(self, name, color, price, mfd_date, brand, ink_type):
        self.name = name
        self.color = color
        self.price = price
        self.mfd_date = mfd_date
        self.brand = brand
        self.ink_type = ink_type

# Invoice holds data only
class Invoice:
    def __init__(self, invoice_id, marker, quantity):
        self.invoice_id = invoice_id
        self.marker = marker
        self.quantity = quantity

# Abstraction for discount strategies
class DiscountStrategy(ABC):
    @abstractmethod
    def apply(self, total: float) -> float:
        pass

# Concrete strategies extend behavior without modifying existing code
class SeasonalDiscount(DiscountStrategy):
    def apply(self, total: float) -> float:
        return total * 0.90

class ClearanceDiscount(DiscountStrategy):
    def apply(self, total: float) -> float:
        return total * 0.80

class BulkDiscount(DiscountStrategy):
    def apply(self, total: float) -> float:
        return total * 0.85

# New discount can be added by creating a new class
class MemberDiscount(DiscountStrategy):
    def apply(self, total: float) -> float:
        return total * 0.88

# Calculator uses composition to apply any discount strategy
class InvoiceCalculator:
    def __init__(self, discount_strategy: DiscountStrategy = None):
        self.discount_strategy = discount_strategy

    def calculate_total(self, invoice: Invoice) -> float:
        base = invoice.marker.price * invoice.quantity
        if self.discount_strategy:
            return self.discount_strategy.apply(base)
        return base

# Usage
marker = Marker("Sharpie Fine Point", "Black", 3.50, "2024-02-01", "Sharpie", "permanent")
invoice = Invoice(2001, marker, 40)

# No discount
calc = InvoiceCalculator()
print(calc.calculate_total(invoice))  # 3.50 * 40 = 140.0

# Apply a clearance discount
calc_clearance = InvoiceCalculator(ClearanceDiscount())
print(calc_clearance.calculate_total(invoice))  # 140.0 * 0.80 = 112.0

# Apply a new member discount without modifying existing classes
calc_member = InvoiceCalculator(MemberDiscount())
print(calc_member.calculate_total(invoice))  # 140.0 * 0.88 = 123.2
