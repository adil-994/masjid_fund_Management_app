# Masjid Fund Management System

A comprehensive web application for managing mosque donations, expenses, and donor information.

## Features

- **User Authentication**: Secure login/logout with role-based access
- **Donor Management**: Track donor information, monthly pledges, and contact preferences
- **Donation Tracking**: Record and manage all donations with receipt numbers
- **Expense Management**: Track expenses by category with detailed records
- **Financial Dashboard**: Real-time overview of donations, expenses, and balance
- **Reports**: Generate financial summaries and reports
- **Audit Logging**: Track all changes for accountability

## Technology Stack

- **Backend**: Flask (Python)
- **Database**: SQLAlchemy (supports SQLite, PostgreSQL)
- **Frontend**: Bootstrap 5 with responsive design
- **Authentication**: Flask-Login
- **Forms**: Flask-WTF with validation

## Project Structure

```
fund_Management_app/
├── app/
│   ├── __init__.py           # Application factory
│   ├── extensions.py         # Flask extensions
│   ├── auth/                 # Authentication blueprint
│   │   ├── __init__.py
│   │   ├── routes.py
│   │   └── forms.py
│   ├── main/                 # Main application blueprint
│   │   ├── __init__.py
│   │   ├── routes.py
│   │   └── forms.py
│   ├── models/               # Database models
│   │   ├── __init__.py
│   │   ├── user.py
│   │   ├── donor.py
│   │   ├── funds.py
│   │   └── logs.py
│   ├── templates/            # HTML templates
│   │   ├── base.html
│   │   ├── auth/
│   │   └── main/
│   └── static/               # CSS, JS, images
│       ├── css/
│       └── js/
├── migrations/               # Database migrations
├── config.py                 # Configuration settings
├── run.py                   # Application entry point
├── requirements.txt          # Python dependencies
├── .env.example             # Environment variables template
├── .flaskenv                # Flask environment settings
└── README.md                # This file
```

## Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)
- Virtual environment (recommended)

### Setup Steps

1. **Clone or download the project**

2. **Create a virtual environment**

   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**

   - Windows PowerShell:
     ```powershell
     .\venv\Scripts\Activate.ps1
     ```
   - Windows CMD:
     ```cmd
     venv\Scripts\activate.bat
     ```
   - Linux/Mac:
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

5. **Set up environment variables**

   - Copy `.env.example` to `.env`
   - Update the values in `.env` with your configuration

   ```bash
   copy .env.example .env
   ```

6. **Initialize the database**

   ```bash
   flask db init
   flask db migrate -m "Initial migration"
   flask db upgrade
   ```

7. **Create initial user and roles (optional)**

   ```bash
   flask shell
   ```

   Then in the Python shell:

   ```python
   from app import db
   from app.models.user import User, Role

   # Create roles
   admin_role = Role(name='Admin')
   viewer_role = Role(name='Viewer')
   db.session.add(admin_role)
   db.session.add(viewer_role)
   db.session.commit()

   # Create admin user
   admin = User(name='Admin User', email='admin@example.com', role=admin_role)
   admin.set_password('admin123')  # Change this password!
   db.session.add(admin)
   db.session.commit()

   exit()
   ```

8. **Run the application**

   ```bash
   flask run
   ```

9. **Access the application**
   Open your browser and navigate to: `http://localhost:5000`

## Usage

### First Login

1. Navigate to `http://localhost:5000/auth/login`
2. Login with the admin credentials you created
3. You'll be redirected to the dashboard

### Managing Donors

- **Add Donor**: Click "Donors" → "Add New Donor"
- **View Donors**: Click "Donors" to see the list
- **Edit Donor**: Click the edit icon next to a donor
- **View Details**: Click on a donor's name to see their donation history

### Recording Donations

- **Add Donation**: Click "Donations" → "Record Donation"
- Select the donor, enter amount, date, and method
- The donation will be reflected in the dashboard totals

### Recording Expenses

- **Add Expense**: Click "Expenses" → "Record Expense"
- Select category, enter amount, payee, and date
- Expenses reduce the overall balance

### Viewing Reports

- Click "Reports" to see financial summaries
- Current month donations and expenses are displayed
- More detailed reports coming soon

## Database Migrations

When you make changes to the models:

```bash
# Create a new migration
flask db migrate -m "Description of changes"

# Apply the migration
flask db upgrade

# Rollback if needed
flask db downgrade
```

## Configuration

Key configuration options in `config.py`:

- **SECRET_KEY**: Used for session security (change in production!)
- **SQLALCHEMY_DATABASE_URI**: Database connection string
- **Twilio Settings**: For SMS/WhatsApp notifications (future feature)

## Security Notes

- **Change the SECRET_KEY** in production
- **Use strong passwords** for all users
- **Use HTTPS** in production
- **Regular backups** of the database
- **Keep dependencies updated**

## Future Enhancements

- SMS/WhatsApp reminders for monthly pledges
- Advanced reporting with charts
- PDF export for reports
- Automated monthly pledge tracking
- Multi-language support
- Mobile app integration

## Troubleshooting

### Database Issues

If you encounter database errors:

```bash
flask db stamp head
flask db migrate
flask db upgrade
```

### Import Errors

Make sure you're in the project directory and virtual environment is activated.

### Port Already in Use

Change the port in the run command:

```bash
flask run --port 5001
```

## Support

For issues or questions, please check the documentation or contact the development team.

## License

This project is developed for internal use by mosque management.

---

**Last Updated**: October 2025
