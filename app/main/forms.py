from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SelectField, DecimalField, DateField, IntegerField, BooleanField, SubmitField
from wtforms.validators import DataRequired, Email, NumberRange, Optional, Length, ValidationError
from datetime import date


class DonorForm(FlaskForm):
    """Form for adding or editing a donor."""
    name = StringField('Name', validators=[DataRequired(), Length(max=100)])
    phone = StringField('Phone', validators=[DataRequired(), Length(max=20)])
    monthly_pledge = DecimalField('Monthly Pledge Amount', 
                                 validators=[DataRequired(), NumberRange(min=0)],
                                 places=2,
                                 default=0.00)
    pledge_day_of_month = IntegerField('Pledge Day of Month (1-28)', 
                                      validators=[DataRequired(), NumberRange(min=1, max=28)],
                                      default=5)
    preferred_channel = SelectField('Preferred Contact Channel',
                                   choices=[('sms', 'SMS'), ('whatsapp', 'WhatsApp')],
                                   default='sms')
    start_date = DateField('Start Date', 
                          validators=[DataRequired()],
                          default=date.today)
    is_active = BooleanField('Active', default=True)
    notes = TextAreaField('Notes', validators=[Optional()])
    submit = SubmitField('Save')


class DonationForm(FlaskForm):
    """Form for recording a donation."""
    donor_id = SelectField('Donor', coerce=int, validators=[DataRequired()])
    amount = DecimalField('Amount', 
                         validators=[DataRequired(), NumberRange(min=0.01)],
                         places=2)
    date_received = DateField('Date Received', 
                             validators=[DataRequired()],
                             default=date.today)
    method = SelectField('Payment Method',
                        choices=[('Cash', 'Cash'), 
                                ('Cheque', 'Cheque'), 
                                ('Bank Transfer', 'Bank Transfer'),
                                ('Online', 'Online Payment')],
                        default='Cash')
    receipt_number = StringField('Receipt Number', validators=[Optional(), Length(max=50)])
    notes = TextAreaField('Notes', validators=[Optional()])
    submit = SubmitField('Save')


class ExpenseForm(FlaskForm):
    """Form for recording an expense."""
    category = SelectField('Category',
                          choices=[('Utilities', 'Utilities'),
                                  ('Maintenance', 'Maintenance'),
                                  ('Salaries', 'Salaries'),
                                  ('Supplies', 'Supplies'),
                                  ('Events', 'Events'),
                                  ('Other', 'Other')],
                          validators=[DataRequired()])
    amount = DecimalField('Amount', 
                         validators=[DataRequired(), NumberRange(min=0.01)],
                         places=2)
    date = DateField('Date', 
                    validators=[DataRequired()],
                    default=date.today)
    payee = StringField('Payee', validators=[Optional(), Length(max=100)])
    notes = TextAreaField('Notes', validators=[Optional()])
    submit = SubmitField('Save')
