from apps import db

class Supplier(db.Model):
    __tablename__ = 'Supplier'
    __table_args__ = {'extend_existing': True}

    SupplierID = db.Column(db.Integer, primary_key=True)
    Name = db.Column(db.String(100), nullable=False)
    Phone = db.Column(db.String(20), nullable=False)
    Email = db.Column(db.String(100), nullable=False)
