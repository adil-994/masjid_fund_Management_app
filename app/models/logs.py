from app.extensions import db

class Message(db.Model):
    __tablename__ = 'messages'
    id = db.Column(db.Integer, primary_key=True)
    donor_id = db.Column(db.Integer, db.ForeignKey('donors.id'), nullable=False)
    message_type = db.Column(db.String(20), nullable=False) # 'confirmation' or 'reminder'
    channel = db.Column(db.String(10), nullable=False) # 'sms', 'whatsapp'
    text = db.Column(db.Text, nullable=False)
    status = db.Column(db.String(20), default='pending') # e.g., pending, sent, failed
    provider_response = db.Column(db.Text) # Store response from Twilio etc.
    sent_at = db.Column(db.DateTime)
    
    def __repr__(self):
        return f'<Message ID {self.id} to Donor {self.donor_id}>'

class AuditLog(db.Model):
    __tablename__ = 'audit_logs'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    action = db.Column(db.String(50), nullable=False) # e.g., 'create_donor', 'edit_donation'
    target_table = db.Column(db.String(50))
    target_id = db.Column(db.Integer)
    changes = db.Column(db.JSON) # Store dict of changes
    timestamp = db.Column(db.DateTime, server_default=db.func.now())

    user = db.relationship('User', backref='audit_logs')

    def __repr__(self):
        return f'<AuditLog by User {self.user_id} on {self.target_table}>'