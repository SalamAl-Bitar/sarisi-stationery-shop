from apps import db
from apps.category.models import Category

class Product(db.Model):
    __tablename__ = 'Product'
    __table_args__ = {'extend_existing': True}

    ProductID = db.Column(db.Integer, primary_key=True)
    Name = db.Column(db.String(100), nullable=False)
    Description = db.Column(db.Text)
    UnitPrice = db.Column(db.Numeric(10, 2))
    CategoryID = db.Column(db.Integer, db.ForeignKey('Category.CategoryID'))
    Type = db.Column(db.String(50))
    category = db.relationship('Category', backref='products')