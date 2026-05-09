# apps/category/models.py
from apps import db

class Category(db.Model):
    __tablename__ = 'Category'
    __table_args__ = {'extend_existing': True}

    CategoryID = db.Column(db.Integer, primary_key=True)
    CategoryName = db.Column(db.String(100), nullable=False)
    Description = db.Column(db.Text)