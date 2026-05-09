from apps import db

class Customer(db.Model):
    __tablename__ = 'Customer'

    CustomerID = db.Column(db.Integer, primary_key=True)
    Name = db.Column(db.String(100), nullable=False)
    Email = db.Column(db.String(100), nullable=False)
    Phone = db.Column(db.String(20), nullable=False)
    CustomerType = db.Column(db.String(50), nullable=False)

    @property
    def id(self):
        return self.CustomerID