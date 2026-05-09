
from apps import db
from apps.Product.models import Product
from apps.warehouse.models import Warehouse

class Inventory(db.Model):
    __tablename__ = 'Inventory'
    ProductID = db.Column(db.Integer, db.ForeignKey('Product.ProductID'), primary_key=True)
    WarehouseID = db.Column(db.Integer, db.ForeignKey('Warehouse.WarehouseID'), primary_key=True)
    Quantity = db.Column(db.Integer, nullable=False)
    EntryDate = db.Column(db.Date, nullable=False)

    product = db.relationship('Product', backref='inventory_items')
    warehouse = db.relationship('Warehouse', backref='inventory_items')
