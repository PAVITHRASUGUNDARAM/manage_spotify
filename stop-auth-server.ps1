# PowerShell script to stop the Spotify Auth Server

Write-Host "Stopping Spotify Auth Server..." -ForegroundColor Yellow
docker-compose -f docker-compose.auth.yml down
Write-Host "✅ Auth server stopped" -ForegroundColor Green

