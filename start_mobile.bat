@echo off
REM Start Flask server with mobile access enabled
echo ================================================
echo Starting Fund Management App with Mobile Access
echo ================================================
echo.

REM Activate conda environment
call conda activate masjid_env

REM Start Flask server on all network interfaces
echo Starting server...
echo.
echo Server will be accessible at:
echo - On this PC: http://127.0.0.1:5000
echo - On mobile: http://172.16.17.102:5000
echo.
echo Make sure your mobile is on the same WiFi network!
echo Press CTRL+C to stop the server.
echo.

python run.py
