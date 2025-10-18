from flask import render_template, flash, redirect, url_for, request
from flask_login import login_required, current_user
from app.main import bp
from app.main.forms import DonorForm, DonationForm, ExpenseForm
from app.models.donor import Donor
from app.models.funds import Donation, Expense
from app.models.logs import AuditLog, Message
from app.extensions import db
from app.permissions import admin_required, manager_or_admin_required, authenticated_required
from app.messaging import send_donation_thank_you, send_pledge_reminder_to_donor, send_reminders_to_all_due_donors, MessagingService
from datetime import datetime, timedelta
from sqlalchemy import func


@bp.route('/')
@bp.route('/index')
@login_required
def index():
    """Main dashboard view."""
    # Get summary statistics
    total_donors = Donor.query.filter_by(is_active=True).count()
    total_donations = db.session.query(func.sum(Donation.amount)).scalar() or 0
    total_expenses = db.session.query(func.sum(Expense.amount)).scalar() or 0
    balance = total_donations - total_expenses
    
    # Recent donations
    recent_donations = Donation.query.order_by(Donation.date_received.desc()).limit(5).all()
    
    # Recent expenses
    recent_expenses = Expense.query.order_by(Expense.date.desc()).limit(5).all()
    
    return render_template('main/dashboard.html', 
                         title='Dashboard',
                         total_donors=total_donors,
                         total_donations=total_donations,
                         total_expenses=total_expenses,
                         balance=balance,
                         recent_donations=recent_donations,
                         recent_expenses=recent_expenses)


# ========== DONOR ROUTES ==========

@bp.route('/donors')
@login_required
def donors():
    """List all donors."""
    page = request.args.get('page', 1, type=int)
    donors = Donor.query.order_by(Donor.name).paginate(
        page=page, per_page=20, error_out=False)
    return render_template('main/donors.html', title='Donors', donors=donors)


@bp.route('/donor/<int:id>')
@login_required
def donor_detail(id):
    """View donor details and donation history."""
    donor = Donor.query.get_or_404(id)
    donations = donor.donations.order_by(Donation.date_received.desc()).all()
    total_donated = db.session.query(func.sum(Donation.amount)).filter_by(donor_id=id).scalar() or 0
    return render_template('main/donor_detail.html', 
                         title=f'Donor: {donor.name}',
                         donor=donor, 
                         donations=donations,
                         total_donated=total_donated)


@bp.route('/donor/add', methods=['GET', 'POST'])
@admin_required
def add_donor():
    """Add a new donor. Admin only."""
    form = DonorForm()
    if form.validate_on_submit():
        donor = Donor(
            name=form.name.data,
            phone=form.phone.data,
            monthly_pledge=form.monthly_pledge.data,
            pledge_day_of_month=form.pledge_day_of_month.data,
            preferred_channel=form.preferred_channel.data,
            start_date=form.start_date.data,
            notes=form.notes.data
        )
        db.session.add(donor)
        db.session.commit()
        
        # Log the action
        log = AuditLog(
            user_id=current_user.id,
            action='create_donor',
            target_table='donors',
            target_id=donor.id,
            changes={'name': donor.name, 'phone': donor.phone}
        )
        db.session.add(log)
        db.session.commit()
        
        flash(f'Donor {donor.name} has been added successfully!', 'success')
        return redirect(url_for('main.donors'))
    
    return render_template('main/donor_form.html', title='Add Donor', form=form)


@bp.route('/donor/edit/<int:id>', methods=['GET', 'POST'])
@manager_or_admin_required
def edit_donor(id):
    """Edit donor information. Manager or Admin only."""
    donor = Donor.query.get_or_404(id)
    form = DonorForm(obj=donor)
    
    if form.validate_on_submit():
        changes = {}
        if donor.name != form.name.data:
            changes['name'] = {'old': donor.name, 'new': form.name.data}
        if donor.phone != form.phone.data:
            changes['phone'] = {'old': donor.phone, 'new': form.phone.data}
        
        donor.name = form.name.data
        donor.phone = form.phone.data
        donor.monthly_pledge = form.monthly_pledge.data
        donor.pledge_day_of_month = form.pledge_day_of_month.data
        donor.preferred_channel = form.preferred_channel.data
        donor.start_date = form.start_date.data
        donor.notes = form.notes.data
        donor.is_active = form.is_active.data
        
        db.session.commit()
        
        # Log the action
        if changes:
            log = AuditLog(
                user_id=current_user.id,
                action='edit_donor',
                target_table='donors',
                target_id=donor.id,
                changes=changes
            )
            db.session.add(log)
            db.session.commit()
        
        flash(f'Donor {donor.name} has been updated successfully!', 'success')
        return redirect(url_for('main.donor_detail', id=donor.id))
    
    return render_template('main/donor_form.html', title='Edit Donor', form=form, donor=donor)


@bp.route('/donor/delete/<int:id>', methods=['POST'])
@admin_required
def delete_donor(id):
    """Delete a donor. Admin only."""
    donor = Donor.query.get_or_404(id)
    
    # Log the action before deletion
    log = AuditLog(
        user_id=current_user.id,
        action='delete_donor',
        target_table='donors',
        target_id=donor.id,
        changes={'name': donor.name, 'phone': donor.phone}
    )
    db.session.add(log)
    
    db.session.delete(donor)
    db.session.commit()
    
    flash(f'Donor {donor.name} has been deleted.', 'info')
    return redirect(url_for('main.donors'))


# ========== DONATION ROUTES ==========

@bp.route('/donations')
@login_required
def donations():
    """List all donations."""
    page = request.args.get('page', 1, type=int)
    donations = Donation.query.order_by(Donation.date_received.desc()).paginate(
        page=page, per_page=20, error_out=False)
    return render_template('main/donations.html', title='Donations', donations=donations)


@bp.route('/donation/add', methods=['GET', 'POST'])
@manager_or_admin_required
def add_donation():
    """Record a new donation. Manager or Admin only."""
    form = DonationForm()
    form.donor_id.choices = [(d.id, d.name) for d in Donor.query.filter_by(is_active=True).order_by(Donor.name).all()]
    
    if form.validate_on_submit():
        donation = Donation(
            donor_id=form.donor_id.data,
            amount=form.amount.data,
            date_received=form.date_received.data,
            method=form.method.data,
            receipt_number=form.receipt_number.data,
            recorded_by_id=current_user.id,
            notes=form.notes.data
        )
        db.session.add(donation)
        db.session.commit()
        
        # Log the action
        log = AuditLog(
            user_id=current_user.id,
            action='create_donation',
            target_table='donations',
            target_id=donation.id,
            changes={'amount': float(donation.amount), 'donor_id': donation.donor_id}
        )
        db.session.add(log)
        db.session.commit()
        
        # Send automatic thank you message to donor
        try:
            message = send_donation_thank_you(donation)
            if message:
                flash(f'Donation of PKR {donation.amount:,.2f} has been recorded and thank you message sent!', 'success')
            else:
                flash(f'Donation of PKR {donation.amount:,.2f} has been recorded successfully!', 'success')
        except Exception as e:
            flash(f'Donation recorded but message failed: {str(e)}', 'warning')
        
        return redirect(url_for('main.donations'))
    
    return render_template('main/donation_form.html', title='Add Donation', form=form)


@bp.route('/donation/edit/<int:id>', methods=['GET', 'POST'])
@manager_or_admin_required
def edit_donation(id):
    """Edit a donation record. Manager or Admin only."""
    donation = Donation.query.get_or_404(id)
    form = DonationForm(obj=donation)
    form.donor_id.choices = [(d.id, d.name) for d in Donor.query.filter_by(is_active=True).order_by(Donor.name).all()]
    
    if form.validate_on_submit():
        changes = {}
        if donation.amount != form.amount.data:
            changes['amount'] = {'old': float(donation.amount), 'new': float(form.amount.data)}
        
        donation.donor_id = form.donor_id.data
        donation.amount = form.amount.data
        donation.date_received = form.date_received.data
        donation.method = form.method.data
        donation.receipt_number = form.receipt_number.data
        donation.notes = form.notes.data
        
        db.session.commit()
        
        # Log the action
        if changes:
            log = AuditLog(
                user_id=current_user.id,
                action='edit_donation',
                target_table='donations',
                target_id=donation.id,
                changes=changes
            )
            db.session.add(log)
            db.session.commit()
        
        flash('Donation has been updated successfully!', 'success')
        return redirect(url_for('main.donations'))
    
    return render_template('main/donation_form.html', title='Edit Donation', form=form, donation=donation)


# ========== EXPENSE ROUTES ==========

@bp.route('/expenses')
@login_required
def expenses():
    """List all expenses."""
    page = request.args.get('page', 1, type=int)
    expenses = Expense.query.order_by(Expense.date.desc()).paginate(
        page=page, per_page=20, error_out=False)
    return render_template('main/expenses.html', title='Expenses', expenses=expenses)


@bp.route('/expense/add', methods=['GET', 'POST'])
@manager_or_admin_required
def add_expense():
    """Record a new expense. Manager or Admin only."""
    form = ExpenseForm()
    
    if form.validate_on_submit():
        expense = Expense(
            category=form.category.data,
            amount=form.amount.data,
            date=form.date.data,
            payee=form.payee.data,
            recorded_by_id=current_user.id,
            notes=form.notes.data
        )
        db.session.add(expense)
        db.session.commit()
        
        # Log the action
        log = AuditLog(
            user_id=current_user.id,
            action='create_expense',
            target_table='expenses',
            target_id=expense.id,
            changes={'amount': float(expense.amount), 'category': expense.category}
        )
        db.session.add(log)
        db.session.commit()
        
        flash(f'Expense of PKR {expense.amount:,.2f} has been recorded successfully!', 'success')
        return redirect(url_for('main.expenses'))
    
    return render_template('main/expense_form.html', title='Add Expense', form=form)


@bp.route('/expense/edit/<int:id>', methods=['GET', 'POST'])
@manager_or_admin_required
def edit_expense(id):
    """Edit an expense record. Manager or Admin only."""
    expense = Expense.query.get_or_404(id)
    form = ExpenseForm(obj=expense)
    
    if form.validate_on_submit():
        changes = {}
        if expense.amount != form.amount.data:
            changes['amount'] = {'old': float(expense.amount), 'new': float(form.amount.data)}
        
        expense.category = form.category.data
        expense.amount = form.amount.data
        expense.date = form.date.data
        expense.payee = form.payee.data
        expense.notes = form.notes.data
        
        db.session.commit()
        
        # Log the action
        if changes:
            log = AuditLog(
                user_id=current_user.id,
                action='edit_expense',
                target_table='expenses',
                target_id=expense.id,
                changes=changes
            )
            db.session.add(log)
            db.session.commit()
        
        flash('Expense has been updated successfully!', 'success')
        return redirect(url_for('main.expenses'))
    
    return render_template('main/expense_form.html', title='Edit Expense', form=form, expense=expense)


# ========== REPORTS ROUTE ==========

@bp.route('/reports')
@login_required
def reports():
    """View financial reports."""
    # Monthly summary
    current_month = datetime.now().replace(day=1)
    
    monthly_donations = db.session.query(func.sum(Donation.amount)).filter(
        Donation.date_received >= current_month
    ).scalar() or 0
    
    monthly_expenses = db.session.query(func.sum(Expense.amount)).filter(
        Expense.date >= current_month
    ).scalar() or 0
    
    return render_template('main/reports.html', 
                         title='Reports',
                         monthly_donations=monthly_donations,
                         monthly_expenses=monthly_expenses)


# ========== MESSAGING ROUTES ==========

@bp.route('/messages')
@login_required
def messages():
    """View message history and statistics."""
    page = request.args.get('page', 1, type=int)
    messages_list = Message.query.order_by(Message.id.desc()).paginate(
        page=page, per_page=20, error_out=False)
    
    # Get messaging statistics
    stats = MessagingService.get_message_stats()
    
    return render_template('main/messages.html', 
                         title='Messages',
                         messages=messages_list,
                         stats=stats)


@bp.route('/messages/donor/<int:donor_id>')
@login_required
def donor_messages(donor_id):
    """View message history for specific donor."""
    donor = Donor.query.get_or_404(donor_id)
    messages_list = Message.query.filter_by(donor_id=donor_id).order_by(Message.id.desc()).all()
    
    return render_template('main/donor_messages.html',
                         title=f'Messages - {donor.name}',
                         donor=donor,
                         messages=messages_list)


@bp.route('/messages/send-reminder/<int:donor_id>', methods=['POST'])
@manager_or_admin_required
def send_reminder(donor_id):
    """Send pledge reminder to specific donor. Manager or Admin only."""
    donor = Donor.query.get_or_404(donor_id)
    
    try:
        message = send_pledge_reminder_to_donor(donor)
        if message:
            flash(f'Reminder sent to {donor.name} via {message.channel}!', 'success')
        else:
            flash(f'Could not send reminder to {donor.name}. Check donor status and recent messages.', 'warning')
    except Exception as e:
        flash(f'Error sending reminder: {str(e)}', 'danger')
    
    return redirect(request.referrer or url_for('main.donor_detail', id=donor_id))


@bp.route('/messages/send-bulk-reminders', methods=['POST'])
@manager_or_admin_required
def send_bulk_reminders():
    """Send reminders to all donors who need them. Manager or Admin only."""
    try:
        messages_sent = send_reminders_to_all_due_donors()
        count = len(messages_sent)
        
        if count > 0:
            flash(f'Successfully sent {count} reminder(s)!', 'success')
        else:
            flash('No donors currently need reminders.', 'info')
    except Exception as e:
        flash(f'Error sending bulk reminders: {str(e)}', 'danger')
    
    return redirect(url_for('main.messages'))


@bp.route('/messages/preview/<int:message_id>')
@login_required
def preview_message(message_id):
    """Preview a message."""
    message = Message.query.get_or_404(message_id)
    
    return render_template('main/message_preview.html',
                         title='Message Preview',
                         message=message)
