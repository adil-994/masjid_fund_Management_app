from app.extensions import db

class Donation(db.Model):
    __tablename__ = 'donations'
    id = db.Column(db.Integer, primary_key=True)
    donor_id = db.Column(db.Integer, db.ForeignKey('donors.id'), nullable=False)
    amount = db.Column(db.Numeric(10, 2), nullable=False)
    date_received = db.Column(db.Date, nullable=False)
    method = db.Column(db.String(20), default='Cash') # e.g., Cash, Cheque
    receipt_number = db.Column(db.String(50))
    recorded_by_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    notes = db.Column(db.Text)
    created_at = db.Column(db.DateTime, server_default=db.func.now())
    
    recorded_by = db.relationship('User', backref='recorded_donations')

    def __repr__(self):
        return f'<Donation ID {self.id} Amount {self.amount}>'

class Expense(db.Model):
    __tablename__ = 'expenses'
    id = db.Column(db.Integer, primary_key=True)
    category = db.Column(db.String(100), nullable=False)
    amount = db.Column(db.Numeric(10, 2), nullable=False)
    date = db.Column(db.Date, nullable=False)
    payee = db.Column(db.String(100))
    receipt_file_path = db.Column(db.String(255)) # Path to uploaded file
    recorded_by_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    notes = db.Column(db.Text)
    created_at = db.Column(db.DateTime, server_default=db.func.now())

    recorded_by = db.relationship('User', backref='recorded_expenses')
    
    def __repr__(self):
        return f'<Expense ID {self.id} Amount {self.amount}>'