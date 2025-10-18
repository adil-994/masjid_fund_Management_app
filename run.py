# run.py

# Import the factory function and the database instance from our 'app' package
from app import create_app, db

# Import all the database models so we can access them easily
from app.models.user import User, Role
from app.models.donor import Donor
from app.models.funds import Donation, Expense
from app.models.logs import Message, AuditLog

# Create the application instance by calling our factory function
app = create_app()

# This is a Flask helper function called a "shell context processor".
# Its purpose is to make development and debugging easier.
@app.shell_context_processor
def make_shell_context():
    """
    When you run the `flask shell` command in your terminal, this function
    automatically imports the objects listed in the dictionary below.
    This saves you from having to type `from app import db`, `from app.models.user import User`,
    etc., every time you want to work with your database in the terminal.
    """
    return {
        'db': db,
        'User': User,
        'Role': Role,
        'Donor': Donor,
        'Donation': Donation,
        'Expense': Expense,
        'Message': Message,
        'AuditLog': AuditLog
    }

# This is a standard Python construct. The code inside this block will only run
# when you execute this script directly (e.g., `python run.py`).
# It will NOT run if this file is imported by another module.
if __name__ == '__main__':
    # This starts the Flask development server.
    # host='0.0.0.0' allows access from other devices on the same network (like your mobile phone)
    # port=5000 is the default port
    # debug=True enables auto-reload and better error messages
    app.run(host='0.0.0.0', port=5000, debug=True)