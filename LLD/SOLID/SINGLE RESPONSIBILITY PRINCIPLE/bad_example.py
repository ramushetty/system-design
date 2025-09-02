import datetime
import sqlite3

class Marker:
    """Only stores marker attributes - this part is correct"""
    def __init__(self, name, color, price, mfd_date, brand, ink_type):
        self.name = name
        self.color = color
        self.price = price
        self.mfd_date = mfd_date  # Manufacturing date
        self.brand = brand
        self.ink_type = ink_type  # permanent, washable, etc.

class Invoice:
    """BAD: This class is doing EVERYTHING - violates SRP"""
    def __init__(self, invoice_id, marker, quantity):
        self.invoice_id = invoice_id
        self.marker = marker
        self.quantity = quantity
        self.date_created = datetime.datetime.now()
    
    # Responsibility 1: Calculate total (business logic)
    def calculate_total(self):
        base_price = self.marker.price * self.quantity
        discount = 0
        
        # Bulk discount logic
        if self.quantity > 100:
            discount = base_price * 0.15
        elif self.quantity > 50:
            discount = base_price * 0.10
        elif self.quantity > 20:
            discount = base_price * 0.05
            
        # Tax calculation
        tax = (base_price - discount) * 0.08
        return base_price - discount + tax
    
    # Responsibility 2: Save to database (persistence)
    def save_to_database(self):
        conn = sqlite3.connect('invoices.db')
        cursor = conn.cursor()
        
        # Create table if not exists
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS invoices (
                id INTEGER PRIMARY KEY,
                marker_name TEXT,
                quantity INTEGER,
                total REAL,
                date_created TEXT
            )
        ''')
        
        total = self.calculate_total()
        cursor.execute('''
            INSERT INTO invoices (id, marker_name, quantity, total, date_created)
            VALUES (?, ?, ?, ?, ?)
        ''', (self.invoice_id, self.marker.name, self.quantity, total, str(self.date_created)))
        
        conn.commit()
        conn.close()
        print(f"Invoice {self.invoice_id} saved to database!")
    
    # Responsibility 3: Print invoice (presentation)
    def print_invoice(self):
        total = self.calculate_total()
        print("\n" + "="*50)
        print("                INVOICE")
        print("="*50)
        print(f"Invoice ID: {self.invoice_id}")
        print(f"Date: {self.date_created.strftime('%Y-%m-%d %H:%M:%S')}")
        print("-"*50)
        print(f"Item: {self.marker.name}")
        print(f"Brand: {self.marker.brand}")
        print(f"Color: {self.marker.color}")
        print(f"Ink Type: {self.marker.ink_type}")
        print(f"MFD: {self.marker.mfd_date}")
        print(f"Unit Price: ${self.marker.price:.2f}")
        print(f"Quantity: {self.quantity}")
        print("-"*50)
        print(f"Total Amount: ${total:.2f}")
        print("="*50)
    
    # Responsibility 4: Send email (notification)
    def send_email_notification(self, email):
        # Email sending logic
        print(f"Sending invoice {self.invoice_id} to {email}")
        print("Email sent successfully!")

# Usage of BAD example
marker = Marker("Sharpie Fine Point", "Blue", 2.99, "2024-01-15", "Sharpie", "permanent")
invoice = Invoice(1001, marker, 75)

invoice.print_invoice()
invoice.calculate_total()
invoice.save_to_database()
invoice.send_email_notification("customer@example.com")
