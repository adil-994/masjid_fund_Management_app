# Quick Start Guide

## For First-Time Setup

Follow these steps to get the Fund Management System running:

### 1. Install Python Dependencies

Make sure you're in the project directory and have activated your virtual environment, then run:

```powershell
pip install -r requirements.txt
```

### 2. Set Up Environment Variables

Create a `.env` file by copying the example:

```powershell
copy .env.example .env
```

Edit `.env` and set your SECRET_KEY:

```
SECRET_KEY=your-secure-random-key-here-make-it-long-and-random
```

### 3. Initialize the Database

Run these commands in order:

```powershell
# Initialize migration repository
flask db init

# Create initial migration
flask db migrate -m "Initial database setup"

# Apply migrations to create tables
flask db upgrade
```

### 4. Create Admin User

Use the initialization script:

```powershell
python init_db.py
```

This will:

- Create user roles (Admin, Manager, Viewer)
- Prompt you to create an admin user
- Set up the initial database

### 5. Run the Application

```powershell
flask run
```

The application will be available at: `http://localhost:5000`

### 6. Login

1. Go to `http://localhost:5000/auth/login`
2. Use the email and password you created in step 4
3. You'll be redirected to the dashboard

## Common Commands

### Run the Application

```powershell
flask run
```

### Access Flask Shell

```powershell
flask shell
```

### Create a New Migration (after model changes)

```powershell
flask db migrate -m "Description of changes"
flask db upgrade
```

### Reset Database (CAUTION: Deletes all data!)

```powershell
# Delete the database file
Remove-Item fund_management.db

# Recreate migrations
Remove-Item -Recurse -Force migrations
flask db init
flask db migrate -m "Initial setup"
flask db upgrade

# Reinitialize data
python init_db.py
```

## Troubleshooting

### "Module not found" errors

Make sure virtual environment is activated:

```powershell
.\venv\Scripts\Activate.ps1
```

### Database locked errors

Close any other connections to the database and try again.

### Port already in use

Run on a different port:

```powershell
flask run --port 5001
```

## Next Steps

1. **Add Donors**: Navigate to Donors → Add New Donor
2. **Record Donations**: Go to Donations → Record Donation
3. **Track Expenses**: Visit Expenses → Record Expense
4. **View Dashboard**: Check the main dashboard for summaries

## Default User Roles

- **Admin**: Full access to all features
- **Manager**: Can add/edit donors, donations, and expenses
- **Viewer**: Read-only access

## Need Help?

Check the main README.md file for detailed documentation.
