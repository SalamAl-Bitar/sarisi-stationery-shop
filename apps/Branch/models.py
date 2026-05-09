from apps import db

class Branch(db.Model):
    __tablename__ = 'Branch'
    BranchID = db.Column(db.Integer, primary_key=True)
    BranchName = db.Column(db.String(100), nullable=False)  # ✅ Correct name
    City = db.Column(db.String(100), nullable=False)
    Address = db.Column(db.String(255))
    PhoneNumber = db.Column(db.String(20))
    OperatingHours = db.Column(db.String(50))
    WarehouseID = db.Column(db.Integer, db.ForeignKey('Warehouse.WarehouseID'))
    ManagerID = db.Column(db.Integer, unique=True)
