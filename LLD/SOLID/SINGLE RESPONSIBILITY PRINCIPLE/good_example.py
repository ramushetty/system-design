import datetime
import sqlite3

# A class should have only 1 responsibility or reason to change


# This makes code easier to understand, test, and maintain 

class Marker:
    """Correctly focused - only marker attributes"""
    def __init__(self, name, color, price, mfd_date, brand, ink_type):
        self.name = name
        self.color = color
        self.price = price
        self.mfd_date = mfd_date
        self.brand = brand
        self.ink_type = ink_type

class Invoice:
    """Now only responsible for storing invoice data"""
    def __init__(self, invoice_id, marker, quantity):
        self.invoice_id = invoice_id
        self.marker = marker
        self.quantity = quantity
        self.date_created = datetime.datetime.now()

# Responsibility 1: ONLY calculation logic
class InvoiceCalculator:
    def calculate_total(self, invoice):
        base_price = invoice.marker.price * invoice.quantity
        discount = self._calculate_discount(base_price, invoice.quantity)
        tax = self._calculate_tax(base_price, discount)
        return base_price - discount + tax
    
    def _calculate_discount(self, base_price, quantity):
        if quantity > 100:
            return base_price * 0.15
        elif quantity > 50:
            return base_price * 0.10
        elif quantity > 20:
            return base_price * 0.05
        return 0
    
    def _calculate_tax(self, base_price, discount):
        return (base_price - discount) * 0.08

# Responsibility 2: ONLY database operations
class InvoiceRepository:
    def __init__(self, db_name='invoices.db'):
        self.db_name = db_name
        self._setup_database()
    
    def _setup_database(self):
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS invoices (
                id INTEGER PRIMARY KEY,
                marker_name TEXT,
                quantity INTEGER,
                total REAL,
                date_created TEXT
            )
        ''')
        conn.commit()
        conn.close()
    
    def save_invoice(self, invoice, total):
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO invoices (id, marker_name, quantity, total, date_created)
            VALUES (?, ?, ?, ?, ?)
        ''', (invoice.invoice_id, invoice.marker.name, invoice.quantity, total, str(invoice.date_created)))
        
        conn.commit()
        conn.close()
        print(f"Invoice {invoice.invoice_id} saved to database!")

# Responsibility 3: ONLY printing/formatting
class InvoicePrinter:
    def __init__(self, calculator):
        self.calculator = calculator
    
    def print_invoice(self, invoice):
        total = self.calculator.calculate_total(invoice)
        print("\n" + "="*50)
        print("                INVOICE")
        print("="*50)
        print(f"Invoice ID: {invoice.invoice_id}")
        print(f"Date: {invoice.date_created.strftime('%Y-%m-%d %H:%M:%S')}")
        print("-"*50)
        print(f"Item: {invoice.marker.name}")
        print(f"Brand: {invoice.marker.brand}")
        print(f"Color: {invoice.marker.color}")
        print(f"Ink Type: {invoice.marker.ink_type}")
        print(f"MFD: {invoice.marker.mfd_date}")
        print(f"Unit Price: ${invoice.marker.price:.2f}")
        print(f"Quantity: {invoice.quantity}")
        print("-"*50)
        print(f"Total Amount: ${total:.2f}")
        print("="*50)

# Responsibility 4: ONLY email notifications
class EmailNotificationService:
    def send_invoice_email(self, invoice, email):
        print(f"Sending invoice {invoice.invoice_id} to {email}")
        # Email sending logic would go here
        print("Email sent successfully!")

# Usage of GOOD example
marker = Marker("Sharpie Fine Point", "Blue", 2.99, "2024-01-15", "Sharpie", "permanent")
invoice = Invoice(1001, marker, 75)

# Each service handles its own responsibility
calculator = InvoiceCalculator()
repository = InvoiceRepository()
printer = InvoicePrinter(calculator)
email_service = EmailNotificationService()

# Use them independently
total = calculator.calculate_total(invoice)
printer.print_invoice(invoice)
repository.save_invoice(invoice, total)
email_service.send_invoice_email(invoice, "customer@example.com")
