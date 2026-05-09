from apps import db

class Staff(db.Model):
    __tablename__ = 'Staff'
    __table_args__ = {'extend_existing': True}

    StaffID = db.Column(db.Integer, primary_key=True)
    Name = db.Column(db.String(100), nullable=False)
    Position = db.Column(db.String(100), nullable=False)
    BranchID = db.Column(db.Integer, db.ForeignKey('Branch.BranchID'), nullable=False)
