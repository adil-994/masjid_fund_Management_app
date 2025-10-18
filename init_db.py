"""
Database initialization script
Run this script to set up initial roles and create an admin user
"""

from app import create_app, db
from app.models.user import User, Role
from getpass import getpass

app = create_app()

def init_db():
    """Initialize the database with roles and admin user."""
    with app.app_context():
        print("Initializing database...")
        
        # Create all tables
        db.create_all()
        
        # Check if roles already exist
        if Role.query.first():
            print("Roles already exist. Skipping role creation.")
        else:
            # Create roles
            print("Creating roles...")
            admin_role = Role(name='Admin')
            manager_role = Role(name='Manager')
            viewer_role = Role(name='Viewer')
            
            db.session.add(admin_role)
            db.session.add(manager_role)
            db.session.add(viewer_role)
            db.session.commit()
            print("✓ Roles created successfully!")
        
        # Check if admin user exists
        if User.query.filter_by(email='admin@masjid.local').first():
            print("Admin user already exists.")
        else:
            # Create admin user
            print("\nCreating admin user...")
            admin_role = Role.query.filter_by(name='Admin').first()
            
            name = input("Enter admin name (default: Admin User): ").strip() or "Admin User"
            email = input("Enter admin email (default: admin@masjid.local): ").strip() or "admin@masjid.local"
            
            while True:
                password = getpass("Enter admin password: ")
                password2 = getpass("Confirm password: ")
                
                if password == password2:
                    if len(password) < 6:
                        print("Password must be at least 6 characters long.")
                        continue
                    break
                else:
                    print("Passwords do not match. Please try again.")
            
            admin = User(name=name, email=email, role=admin_role)
            admin.set_password(password)
            db.session.add(admin)
            db.session.commit()
            
            print(f"✓ Admin user created successfully!")
            print(f"  Email: {email}")
            print(f"  You can now login with these credentials.")
        
        print("\n✓ Database initialization complete!")
        print("\nYou can now run the application with: flask run")

if __name__ == '__main__':
    init_db()
