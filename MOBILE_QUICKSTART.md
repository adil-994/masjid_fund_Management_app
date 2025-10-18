# 📱 QUICK START - Mobile Access

## ⚠️ STOP! Don't use `flask run`

The regular `flask run` command will NOT work for mobile access because it only runs on localhost (127.0.0.1).

---

## ✅ HOW TO START FOR MOBILE ACCESS

### Option 1: Double-Click (EASIEST)

1. **Find** `start_mobile.bat` in the project folder
2. **Double-click** it
3. **Done!** Server is now accessible from mobile

### Option 2: PowerShell Command

```powershell
.\start_mobile.ps1
```

### Option 3: Manual Command

```powershell
conda activate masjid_env
python run.py
```

### Option 4: Flask Run with Host Parameter

```powershell
conda activate masjid_env
flask run --host=0.0.0.0 --port=5000
```

---

## ✅ How to Know It's Working

You should see this in the terminal:

```
* Running on all addresses (0.0.0.0)
* Running on http://127.0.0.1:5000
* Running on http://172.16.17.102:5000
```

**The key is**: You MUST see `Running on all addresses (0.0.0.0)`

---

## 📱 Access from Your Mobile

**Your IP Address**: 172.16.17.102

1. **Connect** your mobile to the SAME WiFi as your PC
2. **Open browser** on your mobile
3. **Type**: `http://172.16.17.102:5000`
4. **Login**:
   - Admin: admin@example.com / admin123
   - Manager: manager@example.com / manager123
   - Viewer: viewer@example.com / viewer123

---

## ❌ Troubleshooting

### "Can't reach this page" on mobile

**Step 1**: Check WiFi

- PC and mobile must be on the SAME WiFi network

**Step 2**: Check server output

- You MUST see "Running on all addresses (0.0.0.0)"
- If you only see "http://127.0.0.1:5000" → Restart with correct method

**Step 3**: Check firewall
Run as Administrator:

```powershell
netsh advfirewall firewall add rule name="Flask Port 5000" dir=in action=allow protocol=TCP localport=5000
```

**Step 4**: Verify IP address
Your IP might have changed. Check with:

```powershell
ipconfig
```

Look for "IPv4 Address" under "Wireless LAN adapter Wi-Fi"

---

## 🔄 If Your IP Changes

If your computer's IP address changes (e.g., after reconnecting to WiFi):

1. **Find new IP**:
   ```powershell
   ipconfig
   ```
2. **Use new IP** on mobile: `http://NEW_IP:5000`

---

## 🛑 Stop the Server

Press **CTRL+C** in the terminal window

---

## 📋 Quick Checklist

Before accessing from mobile:

- [ ] Server started with `start_mobile.bat` OR `python run.py`
- [ ] Terminal shows "Running on all addresses (0.0.0.0)"
- [ ] Terminal shows your network IP (e.g., http://172.16.17.102:5000)
- [ ] Mobile connected to SAME WiFi network
- [ ] Firewall allows port 5000 (if first time)

---

## 🎯 Summary

**DON'T USE**: `flask run` (localhost only)

**USE ONE OF**:

- `start_mobile.bat` (double-click)
- `.\start_mobile.ps1`
- `python run.py`
- `flask run --host=0.0.0.0`

**MOBILE URL**: http://172.16.17.102:5000

**CHECK FOR**: "Running on all addresses (0.0.0.0)"
