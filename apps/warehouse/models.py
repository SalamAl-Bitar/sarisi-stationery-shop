# apps/warehouse/models.py
from apps import db

class Warehouse(db.Model):
    __tablename__ = 'Warehouse'
    WarehouseID = db.Column(db.Integer, primary_key=True,autoincrement=True)
    Name = db.Column(db.String(100), nullable=False)
    Location = db.Column(db.String(150), nullable=False)