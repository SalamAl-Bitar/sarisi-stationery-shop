from apps import db

from apps.staff.models import Staff

class Manager(db.Model):
    __tablename__ = 'Manager'
    ManagerID = db.Column(db.Integer, db.ForeignKey('Staff.StaffID'), primary_key=True)
    StartDate = db.Column(db.Date)
    EndDate = db.Column(db.Date, nullable=True)

    staff = db.relationship('Staff', backref='manager', uselist=False)
