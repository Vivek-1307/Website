from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class Product(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.String(500), nullable=False)
    price = db.Column(db.Float, nullable=False)
    image_url = db.Column(db.String(200), nullable=True)
    category = db.Column(db.String(50), nullable=False) # e.g., 'Cake', 'Pastry', 'Cookie'
    is_eggless = db.Column(db.Boolean, default=False)
    flavor = db.Column(db.String(50), nullable=True) # e.g., 'Chocolate', 'Vanilla'
    is_gift = db.Column(db.Boolean, default=False)
    weight = db.Column(db.String(20), nullable=True) # e.g., '500gm', '1kg'

    def __repr__(self):
        return f'<Product {self.name}>'

class Contact(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), nullable=False)
    phone = db.Column(db.String(20), nullable=False)
    message = db.Column(db.Text, nullable=False)
    date_posted = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<Contact {self.name}>'

class Order(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    customer_name = db.Column(db.String(100), nullable=False)
    phone = db.Column(db.String(20), nullable=False)
    address = db.Column(db.String(200), nullable=False)
    items = db.Column(db.Text, nullable=False) # JSON string of items or simplified text
    total_price = db.Column(db.Float, nullable=False)
    payment_method = db.Column(db.String(50), default='Cash on Delivery')
    status = db.Column(db.String(20), default='Pending')
    date_ordered = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<Order {self.id}>'
