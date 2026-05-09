# apps/refund/models.py

from apps import db

class Refund(db.Model):
    __tablename__ = 'Refund'
    RefundID = db.Column(db.Integer, primary_key=True)
    SaleID = db.Column(db.Integer, db.ForeignKey('Sales.SaleID'), nullable=False)
    RefundDate = db.Column(db.Date, nullable=False)

    refund_details = db.relationship('RefundDetails', backref='refund', cascade="all, delete-orphan")

# apps/refund/models.py

class RefundDetails(db.Model):
    __tablename__ = 'RefundDetails'
    RefundID = db.Column(db.Integer, db.ForeignKey('Refund.RefundID'), primary_key=True)
    ProductID = db.Column(db.Integer, db.ForeignKey('Product.ProductID'), primary_key=True)
    Quantity = db.Column(db.Integer, nullable=False)
    Reason = db.Column(db.String(255))


    product = db.relationship('Product', backref='refund_details')
