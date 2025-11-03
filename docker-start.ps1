# PowerShell script for Windows users
# Quick start script for Docker-based Spotify Terraform

Write-Host "🚀 Starting Spotify Terraform with Docker..." -ForegroundColor Cyan

# Check if Docker is running
try {
    docker info | Out-Null
} catch {
    Write-Host "❌ Error: Docker is not running. Please start Docker and try again." -ForegroundColor Red
    exit 1
}

# Build Docker images
Write-Host "📦 Building Docker images..." -ForegroundColor Yellow
docker-compose build

# Check if SPOTIFY_API_KEY is set
if (-not $env:SPOTIFY_API_KEY) {
    Write-Host "⚠️  Warning: SPOTIFY_API_KEY environment variable is not set." -ForegroundColor Yellow
    Write-Host "   You can set it with: `$env:SPOTIFY_API_KEY='your_token_here'" -ForegroundColor Yellow
    Write-Host "   Or start the auth proxy: docker-compose up auth-proxy" -ForegroundColor Yellow
}

# Initialize Terraform
Write-Host "🔧 Initializing Terraform..." -ForegroundColor Yellow
docker-compose run --rm terraform terraform init

Write-Host "✅ Setup complete!" -ForegroundColor Green
Write-Host ""
Write-Host "Available commands:" -ForegroundColor Cyan
Write-Host "  make plan      - Plan Terraform changes"
Write-Host "  make apply     - Apply Terraform changes"
Write-Host "  make validate  - Validate Terraform configuration"
Write-Host "  make format    - Format Terraform files"
Write-Host ""
Write-Host "Or use docker-compose directly:" -ForegroundColor Cyan
Write-Host "  docker-compose run --rm terraform terraform <command>"

