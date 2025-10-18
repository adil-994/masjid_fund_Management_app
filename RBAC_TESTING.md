# Role-Based Access Control (RBAC) Testing Guide

## Overview

The Fund Management App now has proper role-based access control implemented. This document provides a comprehensive guide to test the permissions for each role.

## User Accounts for Testing

| Role    | Email               | Password   | Permissions                          |
| ------- | ------------------- | ---------- | ------------------------------------ |
| Admin   | admin@example.com   | admin123   | Full system access                   |
| Manager | manager@example.com | manager123 | Add/edit donors, donations, expenses |
| Viewer  | viewer@example.com  | viewer123  | Read-only access                     |

## Permission Matrix

### Admin Role (Full Access)

✅ **CAN DO:**

- Add new donors (ONLY Admin)
- Edit donor information
- Delete donors (ONLY Admin)
- Record donations
- Edit donations
- Record expenses
- Edit expenses
- View all data and reports

❌ **CANNOT DO:**

- Nothing - full access

### Manager Role (Operations)

✅ **CAN DO:**

- Edit donor information (cannot add new donors)
- Record donations
- Edit donations
- Record expenses
- Edit expenses
- View all data and reports

❌ **CANNOT DO:**

- Add new donors (Admin only)
- Delete donors (Admin only)

### Viewer Role (Read-Only)

✅ **CAN DO:**

- View dashboard
- View donor list
- View donor details
- View donations list
- View expenses list
- View reports

❌ **CANNOT DO:**

- Add new donors
- Edit donors
- Delete donors
- Record donations
- Edit donations
- Record expenses
- Edit expenses

## Testing Procedure

### 1. Test Viewer Role (viewer@example.com)

**Expected Behavior:**

1. Login successfully
2. Dashboard displays all summary cards (read-only)
3. **Donors Page:**
   - Can see donor list
   - NO "Add New Donor" button visible
   - NO "Edit" button on donor rows (only View button)
4. **Donor Detail Page:**
   - Can view donor information
   - NO "Edit" button at the top
5. **Donations Page:**
   - Can see donations list
   - NO "Record Donation" button visible
   - NO "Edit" buttons on donation rows (shows "-" instead)
6. **Expenses Page:**
   - Can see expenses list
   - NO "Record Expense" button visible
   - NO "Edit" buttons on expense rows (shows "-" instead)
7. **Attempting Direct URL Access:**
   - Try: `http://localhost:5000/donor/add`
   - Expected: Redirected to dashboard with error message "Access denied. Admin privileges required."
   - Try: `http://localhost:5000/donation/add`
   - Expected: Redirected to dashboard with error message "Access denied. Manager or Admin privileges required."

### 2. Test Manager Role (manager@example.com)

**Expected Behavior:**

1. Login successfully
2. Dashboard displays all summary cards
3. **Donors Page:**
   - Can see donor list
   - NO "Add New Donor" button visible (Admin only)
   - "Edit" button IS visible on donor rows
4. **Donor Detail Page:**
   - "Edit" button IS visible at the top
   - Can successfully edit donor information
5. **Donations Page:**
   - "Record Donation" button IS visible
   - Can add new donations
   - "Edit" buttons visible on donation rows
   - Can successfully edit donations
6. **Expenses Page:**
   - "Record Expense" button IS visible
   - Can add new expenses
   - "Edit" buttons visible on expense rows
   - Can successfully edit expenses
7. **Attempting Direct URL Access:**
   - Try: `http://localhost:5000/donor/add`
   - Expected: Redirected to dashboard with error message "Access denied. Admin privileges required."
   - Try: `http://localhost:5000/donation/add`
   - Expected: Form loads successfully (Manager has permission)

### 3. Test Admin Role (admin@example.com)

**Expected Behavior:**

1. Login successfully
2. Full access to all features
3. **Donors Page:**
   - "Add New Donor" button IS visible
   - Can add new donors
   - "Edit" button visible on all donors
   - Can edit any donor
4. **Donor Detail Page:**
   - "Edit" button visible
   - Can edit donor information
5. **Donations & Expenses:**
   - All buttons visible
   - Can add, edit, and view all records
6. **All Routes:**
   - No restrictions - can access any URL directly

## Server-Side Protection

All routes are protected with decorators:

```python
@admin_required              # Admin only routes
@manager_or_admin_required   # Manager and Admin routes
@authenticated_required      # All authenticated users (read-only)
```

### Protected Routes:

**Admin Only:**

- `/donor/add` - Add new donor
- `/donor/delete/<id>` - Delete donor

**Manager or Admin:**

- `/donor/edit/<id>` - Edit donor
- `/donation/add` - Record donation
- `/donation/edit/<id>` - Edit donation
- `/expense/add` - Record expense
- `/expense/edit/<id>` - Edit expense

**All Authenticated Users:**

- `/` or `/index` - Dashboard
- `/donors` - Donors list
- `/donor/<id>` - Donor detail
- `/donations` - Donations list
- `/expenses` - Expenses list
- `/reports` - Reports page

## Quick Test Commands

After starting the Flask server (`flask run`):

1. **Open browser to:** http://localhost:5000

2. **Test Viewer:**

   ```
   Email: viewer@example.com
   Password: viewer123
   ```

   - Verify no action buttons are visible
   - Try accessing: http://localhost:5000/donor/add (should be blocked)

3. **Test Manager:**

   ```
   Email: manager@example.com
   Password: manager123
   ```

   - Verify can edit but not add donors
   - Try accessing: http://localhost:5000/donor/add (should be blocked)
   - Verify can add donations: http://localhost:5000/donation/add (should work)

4. **Test Admin:**
   ```
   Email: admin@example.com
   Password: admin123
   ```
   - Verify full access to all features
   - All buttons visible and functional

## Troubleshooting

### Issue: All users have same permissions

**Solution:** Make sure you've restarted the Flask server after implementing RBAC changes.

### Issue: Getting "Access denied" for valid permissions

**Solution:** Check that the user's role is correctly set in the database. Run `create_users.py` again if needed.

### Issue: UI buttons not hiding

**Solution:** Clear browser cache and refresh the page. Check that templates were updated correctly.

### Issue: Can still access restricted routes via URL

**Solution:** Verify that decorators are properly applied to routes in `app/main/routes.py`. Check that `app/permissions.py` is imported correctly.

## Implementation Files

### Core Files:

- **`app/permissions.py`** - Permission decorators and utilities
- **`app/main/routes.py`** - Route protection applied
- **`app/templates/main/donors.html`** - UI conditionals for donor actions
- **`app/templates/main/donor_detail.html`** - UI conditionals for donor detail
- **`app/templates/main/donations.html`** - UI conditionals for donation actions
- **`app/templates/main/expenses.html`** - UI conditionals for expense actions

## Success Criteria

✅ Viewer can only view data, no action buttons visible  
✅ Viewer blocked from accessing add/edit routes via URL  
✅ Manager cannot add new donors (blocked at both UI and server level)  
✅ Manager can add/edit donations and expenses  
✅ Admin has full access to all features  
✅ Flash messages display appropriate error messages for denied access  
✅ Users redirected to dashboard when access is denied

## Notes

- Permission checks are performed at **both server-side (decorators) and client-side (UI)**
- Server-side protection is the primary security mechanism
- UI hiding improves user experience but is not a security measure
- All audit logs still record user actions (check `AuditLog` table)
- Role assignments are stored in the database and loaded via Flask-Login's `current_user`
