# Start Flask server with mobile access enabled
Write-Host "================================================" -ForegroundColor Cyan
Write-Host "Starting Fund Management App with Mobile Access" -ForegroundColor Cyan
Write-Host "================================================" -ForegroundColor Cyan
Write-Host ""

# Get current IP address
$ipAddress = (Get-NetIPAddress -AddressFamily IPv4 | Where-Object {$_.InterfaceAlias -like '*Wi-Fi*'}).IPAddress

if ($ipAddress) {
    Write-Host "Your WiFi IP Address: $ipAddress" -ForegroundColor Green
} else {
    Write-Host "Warning: Could not detect WiFi IP. Make sure you're connected to WiFi." -ForegroundColor Yellow
    $ipAddress = "YOUR_IP_ADDRESS"
}

Write-Host ""
Write-Host "Server will be accessible at:" -ForegroundColor Yellow
Write-Host "- On this PC: http://127.0.0.1:5000" -ForegroundColor White
Write-Host "- On mobile: http://${ipAddress}:5000" -ForegroundColor White
Write-Host ""
Write-Host "Make sure your mobile is on the same WiFi network!" -ForegroundColor Cyan
Write-Host "Press CTRL+C to stop the server." -ForegroundColor Cyan
Write-Host ""

# Activate conda environment and start server
conda activate masjid_env
if ($LASTEXITCODE -eq 0) {
    python run.py
} else {
    Write-Host "Error: Could not activate conda environment 'masjid_env'" -ForegroundColor Red
    Write-Host "Please run: conda activate masjid_env" -ForegroundColor Yellow
}
