"""
Role-based access control decorators and utilities.
"""

from functools import wraps
from flask import abort, flash, redirect, url_for
from flask_login import current_user


def admin_required(f):
    """
    Decorator that restricts access to Admin users only.
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated:
            flash('Please log in to access this page.', 'warning')
            return redirect(url_for('auth.login'))
        
        if current_user.role.name != 'Admin':
            flash('Access denied. Admin privileges required.', 'danger')
            return redirect(url_for('main.index'))
        
        return f(*args, **kwargs)
    return decorated_function


def manager_or_admin_required(f):
    """
    Decorator that restricts access to Manager and Admin users.
    Viewers are denied access.
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated:
            flash('Please log in to access this page.', 'warning')
            return redirect(url_for('auth.login'))
        
        if current_user.role.name not in ['Admin', 'Manager']:
            flash('Access denied. Manager or Admin privileges required.', 'danger')
            return redirect(url_for('main.index'))
        
        return f(*args, **kwargs)
    return decorated_function


def authenticated_required(f):
    """
    Decorator that requires user to be authenticated but allows all roles.
    This is for read-only operations that all users can access.
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated:
            flash('Please log in to access this page.', 'warning')
            return redirect(url_for('auth.login'))
        
        return f(*args, **kwargs)
    return decorated_function


def check_permission(action):
    """
    Check if current user has permission for specific action.
    
    Actions:
    - 'add_donor': Admin only
    - 'edit_donor': Admin and Manager
    - 'delete_donor': Admin only
    - 'add_donation': Admin and Manager
    - 'edit_donation': Admin and Manager
    - 'add_expense': Admin and Manager
    - 'edit_expense': Admin and Manager
    - 'view': All authenticated users
    """
    if not current_user.is_authenticated:
        return False
    
    role = current_user.role.name
    
    # Admin has all permissions
    if role == 'Admin':
        return True
    
    # Manager permissions
    if role == 'Manager':
        manager_actions = [
            'edit_donor', 'add_donation', 'edit_donation', 
            'add_expense', 'edit_expense', 'view'
        ]
        return action in manager_actions
    
    # Viewer permissions (read-only)
    if role == 'Viewer':
        return action == 'view'
    
    return False
