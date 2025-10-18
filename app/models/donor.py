from app.extensions import db

class Donor(db.Model):
    __tablename__ = 'donors'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    phone = db.Column(db.String(20), unique=True, nullable=False)
    monthly_pledge = db.Column(db.Numeric(10, 2), nullable=False, default=0.00)
    pledge_day_of_month = db.Column(db.Integer, default=5) # Default pledge day
    preferred_channel = db.Column(db.String(10), default='sms') # 'whatsapp' or 'sms'
    start_date = db.Column(db.Date, nullable=False, server_default=db.func.current_date())
    is_active = db.Column(db.Boolean, default=True)
    notes = db.Column(db.Text)
    
    donations = db.relationship('Donation', backref='donor', lazy='dynamic', cascade="all, delete-orphan")
    messages = db.relationship('Message', backref='donor', lazy='dynamic', cascade="all, delete-orphan")
    
    def __repr__(self):
        return f'<Donor {self.name}>'