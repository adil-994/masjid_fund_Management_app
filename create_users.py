"""
Create users for the Fund Management System.
Run this script to create admin and other users with valid emails.
"""

from app import create_app, db
from app.models.user import User, Role


def create_user(name, email, password, role_name):
    """Create a single user."""
    role = Role.query.filter_by(name=role_name).first()
    if not role:
        print(f"Creating role: {role_name}")
        role = Role(name=role_name)
        db.session.add(role)
        db.session.commit()
    
    existing_user = User.query.filter_by(email=email).first()
    if existing_user:
        print(f"⚠ User with email {email} already exists. Skipping.")
        return False
    
    user = User(name=name, email=email, role=role)
    user.set_password(password)
    db.session.add(user)
    db.session.commit()
    print(f"✓ Created {role_name}: {name} ({email})")
    return True


def main():
    app = create_app()
    with app.app_context():
        print("\n" + "="*60)
        print("Creating Users for Fund Management System")
        print("="*60 + "\n")
        
        # Create roles if they don't exist
        roles = ['Admin', 'Manager', 'Viewer']
        for role_name in roles:
            if not Role.query.filter_by(name=role_name).first():
                role = Role(name=role_name)
                db.session.add(role)
        db.session.commit()
        print("✓ Roles initialized\n")
        
        # Create users
        users_to_create = [
            # (Name, Email, Password, Role)
            ("Admin User", "admin@example.com", "admin123", "Admin"),
            ("Manager User", "manager@example.com", "manager123", "Manager"),
            ("Viewer User", "viewer@example.com", "viewer123", "Viewer"),
        ]
        
        print("Creating default users...\n")
        created_count = 0
        for name, email, password, role in users_to_create:
            if create_user(name, email, password, role):
                created_count += 1
        
        print("\n" + "="*60)
        print(f"User Creation Complete! ({created_count} users created)")
        print("="*60 + "\n")
        
        # Display all users
        print("Current Users in Database:")
        print("-" * 60)
        all_users = User.query.all()
        for user in all_users:
            print(f"  • {user.name:20s} | {user.email:25s} | {user.role.name}")
        print("-" * 60)
        
        print("\n✓ You can now login with any of these credentials!")
        print("\nDefault Passwords:")
        print("  Admin:   admin123")
        print("  Manager: manager123")
        print("  Viewer:  viewer123")
        print("\n⚠ Remember to change these passwords after first login!\n")


if __name__ == '__main__':
    main()
