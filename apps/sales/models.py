from apps import db


class Sales(db.Model):
    __tablename__ = 'Sales'

    SaleID = db.Column(db.Integer, primary_key=True)
    OrderID = db.Column(db.Integer, db.ForeignKey('order.OrderID'))
    ProductID = db.Column(db.Integer, db.ForeignKey('Product.ProductID'))
    Quantity = db.Column(db.Integer)
    SalePrice = db.Column(db.Numeric(10, 2))
