class Invoice:
    def __init__(self, invoice_id, marker, quantity):
        self.invoice_id = invoice_id
        self.marker = marker
        self.quantity = quantity

    def calculate_total(self):
        return self.marker.price * self.quantity

    def apply_discount(self, discount_type):
        total = self.calculate_total()
        if discount_type == 'seasonal':
            return total * 0.90
        elif discount_type == 'clearance':
            return total * 0.80
        # New discount type requires modifying this method
        elif discount_type == 'bulk':
            return total * 0.85
        else:
            return total
# To add a new discount type (e.g., “member”), you must modify apply_discount(), risking existing logic.