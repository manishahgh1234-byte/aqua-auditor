# Aqua-Auditor Instant Public Showcase Tool
# Uses Pinggy (secure, zero-installation SSH tunnel) to expose local ports publicly.

Clear-Host
Write-Host "=========================================================" -ForegroundColor Cyan
Write-Host "       💧 AQUA-AUDITOR PUBLIC SHOWCASE ASSISTANT" -ForegroundColor Cyan
Write-Host "=========================================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "This helper exposes your local running services to the public internet" -ForegroundColor Yellow
Write-Host "so end users can access your project from anywhere without any setup!" -ForegroundColor Yellow
Write-Host ""
Write-Host "Make sure you have started your local servers first:" -ForegroundColor White
Write-Host " - Backend should be running on Port 8000" -ForegroundColor White
Write-Host " - Frontend should be running on Port 8501" -ForegroundColor White
Write-Host ""
Write-Host "---------------------------------------------------------"
Write-Host "Select an action:" -ForegroundColor White
Write-Host "1) Expose Backend (Port 8000) -> Get public API URL"
Write-Host "2) Launch & Expose Frontend (Port 8501) -> Connect to public API URL"
Write-Host "3) Exit"
Write-Host "---------------------------------------------------------"
Write-Host ""

$choice = Read-Host "Enter option (1-3)"

if ($choice -eq "1") {
    Write-Host ""
    Write-Host "🚀 Launching public tunnel for Backend (Port 8000)..." -ForegroundColor Green
    Write-Host "👉 IMPORTANT: Look for the HTTPS URL ending in '.pinggy.link' in the tunnel output below." -ForegroundColor Yellow
    Write-Host "👉 Keep this window open to maintain the connection!" -ForegroundColor Yellow
    Write-Host ""
    ssh -o StrictHostKeyChecking=no -R 80:localhost:8000 a.pinggy.io
}
elseif ($choice -eq "2") {
    Write-Host ""
    $backend_url = Read-Host "🔗 Paste your public Backend URL (e.g., https://rplxt-8000.a.pinggy.link)"
    if ([string]::IsNullOrWhiteSpace($backend_url)) {
        Write-Host "⚠️ No public backend URL provided. Defaulting to localhost:8000." -ForegroundColor Red
    } else {
        # Clean trailing slash if present
        $backend_url = $backend_url.Trim().TrimEnd('/')
        $env:AQUA_BACKEND_URL = $backend_url
        Write-Host "✅ Configured AQUA_BACKEND_URL to: $backend_url" -ForegroundColor Green
    }
    
    Write-Host ""
    Write-Host "🚀 Starting Streamlit frontend..." -ForegroundColor Green
    Start-Process -NoNewWindow streamlit -ArgumentList "run app.py --server.port 8501" -WorkingDirectory "aqua-auditor-frontend"
    
    Write-Host "🚀 Launching public tunnel for Frontend (Port 8501)..." -ForegroundColor Green
    Write-Host "👉 IMPORTANT: Share the '.pinggy.link' HTTPS URL with your users so they can access the app!" -ForegroundColor Yellow
    Write-Host "👉 Keep this window open to maintain the connection!" -ForegroundColor Yellow
    Write-Host ""
    ssh -o StrictHostKeyChecking=no -R 80:localhost:8501 a.pinggy.io
}
else {
    Write-Host "Exiting showcase assistant." -ForegroundColor Gray
}
