# Running Fund Management App on Mobile Phone

## Quick Setup Guide

### Prerequisites

✅ Your computer and mobile phone must be connected to the **same WiFi network**  
✅ Flask development server must be running on your computer

---

## Step-by-Step Instructions

### Step 1: Find Your Computer's IP Address

Your computer's local IP address is: **172.16.17.102**

(If your IP changes, run `ipconfig` in PowerShell and look for "IPv4 Address" under "Wireless LAN adapter Wi-Fi")

### Step 2: Start Flask Server with Network Access

⚠️ **IMPORTANT**: Regular `flask run` command will NOT work for mobile access!

**Choose ONE of these methods:**

#### Method 1: Double-click the batch file (EASIEST)

Simply double-click `start_mobile.bat` in the project folder

#### Method 2: Run PowerShell script

```powershell
.\start_mobile.ps1
```

#### Method 3: Manual command

```powershell
# Activate environment first
conda activate masjid_env

# Run using run.py (configured for network access)
python run.py
```

#### Method 4: Using flask run command

```powershell
# Activate environment first
conda activate masjid_env

# Run Flask on all network interfaces
flask run --host=0.0.0.0 --port=5000
```

✅ **You'll know it's working when you see**:

```
* Running on all addresses (0.0.0.0)
* Running on http://172.16.17.102:5000
```

❌ **If you only see this, mobile WON'T work**:

```
* Running on http://127.0.0.1:5000
```

### Step 3: Access from Mobile Phone

1. **Make sure both devices are on the same WiFi network**

2. **Open browser on your mobile phone** (Chrome, Safari, Firefox, etc.)

3. **Enter this URL**:

   ```
   http://172.16.17.102:5000
   ```

4. **Login with any of these accounts**:
   - Admin: admin@example.com / admin123
   - Manager: manager@example.com / manager123
   - Viewer: viewer@example.com / viewer123

---

## Troubleshooting

### Issue: Cannot connect from mobile

**Solutions:**

1. ✅ Verify both devices on same WiFi
2. ✅ Check Windows Firewall isn't blocking port 5000:
   ```powershell
   # Run as Administrator
   netsh advfirewall firewall add rule name="Flask Port 5000" dir=in action=allow protocol=TCP localport=5000
   ```
3. ✅ Try pinging your computer from mobile using a ping app
4. ✅ Make sure Flask is running with `--host=0.0.0.0`

### Issue: IP address changed

**Solution:** Run `ipconfig` again to get the new IP address, then use that in your mobile browser.

### Issue: Connection refused

**Solution:** Verify Flask server is running and listening on 0.0.0.0:5000 (check terminal output)

### Issue: Firewall blocking

**Solution (Windows Defender Firewall):**

1. Go to Windows Settings → Update & Security → Windows Security
2. Click "Firewall & network protection"
3. Click "Allow an app through firewall"
4. Click "Change settings" → "Allow another app"
5. Browse and add Python executable
6. Allow both Private and Public networks

---

## Alternative Methods

### Option 1: Using ngrok (Access from anywhere)

If you want to access the app from anywhere (not just local network):

1. **Download ngrok**: https://ngrok.com/download
2. **Run Flask** on port 5000
3. **Run ngrok**:
   ```powershell
   ngrok http 5000
   ```
4. **Use the public URL** provided by ngrok on your mobile

⚠️ **Warning**: Only use ngrok for testing. Don't share the URL publicly as it exposes your local server.

### Option 2: Deploy to Cloud

For production use, deploy to:

- **Heroku** (Free tier available)
- **PythonAnywhere** (Free tier available)
- **Railway** (Free tier available)
- **Render** (Free tier available)

---

## Security Notes

⚠️ **Important**: The Flask development server (`flask run`) is NOT suitable for production use.

**For testing on mobile (same WiFi)**: Safe ✅  
**For production deployment**: Use proper WSGI server (Gunicorn, uWSGI) ⚠️  
**For public internet access**: Use HTTPS and proper security measures 🔒

---

## Quick Reference

**Your Computer's IP**: 172.16.17.102

**Start Server**:

```powershell
conda activate masjid_env
flask run --host=0.0.0.0 --port=5000
```

**Mobile Browser URL**:

```
http://172.16.17.102:5000
```

**Test Accounts**:

- Admin: admin@example.com / admin123
- Manager: manager@example.com / manager123
- Viewer: viewer@example.com / viewer123

---

## Responsive Design

The app uses Bootstrap 5, which is mobile-responsive! The interface will automatically adapt to your mobile screen size for:

- ✅ Navigation menu (hamburger menu on mobile)
- ✅ Tables (scrollable on small screens)
- ✅ Forms (mobile-friendly inputs)
- ✅ Cards (stacked layout on mobile)

---

## Performance Tips

1. **Use WiFi, not mobile data** for faster loading
2. **Close other apps** on your phone for better performance
3. **Use Chrome or Safari** for best compatibility
4. **Bookmark the URL** for quick access

---

## What Works on Mobile

✅ Login and authentication  
✅ View dashboard with summary cards  
✅ Browse donors, donations, expenses  
✅ Add/edit records (based on your role)  
✅ View reports  
✅ All RBAC permissions work  
✅ Responsive UI adapts to screen size

The entire application is fully functional on mobile devices!
