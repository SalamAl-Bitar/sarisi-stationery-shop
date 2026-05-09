# apps/purchase/models.py
from apps import db
from apps.Product.models import Product

class Purchase(db.Model):
    PurchaseID = db.Column(db.Integer, primary_key=True)
    SupplierID = db.Column(db.Integer, db.ForeignKey('Supplier.SupplierID'))
    WarehouseID = db.Column(db.Integer, db.ForeignKey('Warehouse.WarehouseID'))
    PurchaseDate = db.Column(db.Date)
    purchase_details = db.relationship('PurchaseDetails', backref='purchase', lazy=True)
    supplier = db.relationship('Supplier', backref='purchases')
    warehouse = db.relationship('Warehouse', backref='purchases')
class PurchaseDetails(db.Model):
    PurchaseID = db.Column(db.Integer, db.ForeignKey('purchase.PurchaseID'), primary_key=True)
    ProductID = db.Column(db.Integer, db.ForeignKey('Product.ProductID'), primary_key=True)
    Quantity = db.Column(db.Integer)
    UnitCost = db.Column(db.Numeric(10, 2))


