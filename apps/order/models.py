from apps import db


class Order(db.Model):
    __tablename__ = 'order'

    OrderID = db.Column(db.Integer, primary_key=True)
    CustomerID = db.Column(db.Integer, db.ForeignKey('Customer.CustomerID'), nullable=False)
    BranchID = db.Column(db.Integer, db.ForeignKey('Branch.BranchID'), nullable=False)
    OrderDate = db.Column(db.Date, nullable=False)
    Branch = db.relationship('Branch', backref="order")
    order_details = db.relationship(
        'OrderDetails',
        backref='order',
        lazy=True,
        cascade='all, delete-orphan'
    )
    customer = db.relationship('Customer', primaryjoin='Order.CustomerID == Customer.CustomerID', backref='orders')

