# PowerShell script to start the Spotify Auth Server in Docker

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Starting Spotify Auth Server" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Check if Docker is running
Write-Host "[1/3] Checking Docker..." -ForegroundColor Yellow
try {
    docker info | Out-Null
    Write-Host "  ✅ Docker is running" -ForegroundColor Green
} catch {
    Write-Host "  ❌ Docker is not running! Please start Docker Desktop." -ForegroundColor Red
    exit 1
}

# Build the image
Write-Host "[2/3] Building Docker image..." -ForegroundColor Yellow
docker-compose -f docker-compose.auth.yml build
if ($LASTEXITCODE -ne 0) {
    Write-Host "  ❌ Build failed!" -ForegroundColor Red
    exit 1
}
Write-Host "  ✅ Build successful" -ForegroundColor Green

# Start the container
Write-Host "[3/3] Starting auth server..." -ForegroundColor Yellow
docker-compose -f docker-compose.auth.yml up -d
if ($LASTEXITCODE -ne 0) {
    Write-Host "  ❌ Failed to start container!" -ForegroundColor Red
    exit 1
}
Write-Host "  ✅ Auth server is running!" -ForegroundColor Green

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "✅ Spotify Auth Server is Ready!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "The auth server is now running at:" -ForegroundColor Yellow
Write-Host "  http://localhost:8080" -ForegroundColor White
Write-Host ""
Write-Host "You can now run Terraform commands:" -ForegroundColor Yellow
Write-Host "  terraform init" -ForegroundColor White
Write-Host "  terraform plan" -ForegroundColor White
Write-Host "  terraform apply" -ForegroundColor White
Write-Host ""
Write-Host "To stop the server:" -ForegroundColor Gray
Write-Host "  docker-compose -f docker-compose.auth.yml down" -ForegroundColor White
Write-Host ""
Write-Host "To view logs:" -ForegroundColor Gray
Write-Host "  docker-compose -f docker-compose.auth.yml logs -f" -ForegroundColor White

