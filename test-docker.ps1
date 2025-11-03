# Docker CI/CD Test Script for Windows PowerShell
# Run this script to verify your Docker setup is working

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Docker CI/CD Setup Verification" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Test 1: Check Docker
Write-Host "[1/6] Checking Docker installation..." -ForegroundColor Yellow
try {
    $dockerVersion = docker --version
    Write-Host "  ✅ Docker found: $dockerVersion" -ForegroundColor Green
} catch {
    Write-Host "  ❌ Docker not found! Please install Docker Desktop." -ForegroundColor Red
    exit 1
}

# Test 2: Check Docker Compose
Write-Host "[2/6] Checking Docker Compose..." -ForegroundColor Yellow
try {
    $composeVersion = docker-compose --version
    Write-Host "  ✅ Docker Compose found: $composeVersion" -ForegroundColor Green
} catch {
    Write-Host "  ❌ Docker Compose not found!" -ForegroundColor Red
}

# Test 3: Check if Docker is running
Write-Host "[3/6] Checking if Docker is running..." -ForegroundColor Yellow
try {
    docker info | Out-Null
    Write-Host "  ✅ Docker is running" -ForegroundColor Green
} catch {
    Write-Host "  ❌ Docker is not running! Please start Docker Desktop." -ForegroundColor Red
    Write-Host "     Start Docker Desktop and run this script again." -ForegroundColor Yellow
    exit 1
}

# Test 4: Build Docker image
Write-Host "[4/6] Building Docker image..." -ForegroundColor Yellow
Write-Host "  (This may take a few minutes on first build)..." -ForegroundColor Gray
try {
    $buildOutput = docker-compose build 2>&1 | Tee-Object -Variable buildOutputVar
    $exitCode = $LASTEXITCODE
    if ($exitCode -eq 0) {
        Write-Host "  ✅ Docker image built successfully" -ForegroundColor Green
    } else {
        Write-Host "  ❌ Docker build failed (exit code: $exitCode)" -ForegroundColor Red
        Write-Host "  Last lines of output:" -ForegroundColor Yellow
        $buildOutput | Select-Object -Last 5 | ForEach-Object { Write-Host "    $_" -ForegroundColor Gray }
        exit 1
    }
} catch {
    Write-Host "  ❌ Docker build error: $_" -ForegroundColor Red
    exit 1
}

# Test 5: Test Terraform in Docker
Write-Host "[5/6] Testing Terraform in Docker..." -ForegroundColor Yellow
try {
    $tfVersion = docker-compose run --rm terraform terraform version 2>&1
    if ($LASTEXITCODE -eq 0) {
        Write-Host "  ✅ Terraform works in Docker" -ForegroundColor Green
        Write-Host "     $($tfVersion | Select-Object -First 1)" -ForegroundColor Gray
    } else {
        Write-Host "  ❌ Terraform test failed" -ForegroundColor Red
    }
} catch {
    Write-Host "  ❌ Error running Terraform: $_" -ForegroundColor Red
}

# Test 6: Initialize Terraform
Write-Host "[6/6] Initializing Terraform..." -ForegroundColor Yellow
try {
    docker-compose run --rm terraform terraform init 2>&1 | Out-Null
    if ($LASTEXITCODE -eq 0) {
        Write-Host "  ✅ Terraform initialized successfully" -ForegroundColor Green
    } else {
        Write-Host "  ⚠️  Terraform init had warnings (this may be OK)" -ForegroundColor Yellow
    }
} catch {
    Write-Host "  ⚠️  Terraform init error (may need API key): $_" -ForegroundColor Yellow
}

# Final summary
Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Test Summary" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Next steps:" -ForegroundColor Yellow
Write-Host "  1. Test validation: docker-compose run --rm terraform terraform validate" -ForegroundColor White
Write-Host "  2. Test format:     docker-compose run --rm terraform terraform fmt -check" -ForegroundColor White
Write-Host "  3. Set API key:     `$env:SPOTIFY_API_KEY = 'your_token'" -ForegroundColor White
Write-Host "  4. Test plan:       docker-compose run --rm terraform terraform plan" -ForegroundColor White
Write-Host ""
Write-Host "For more details, see: QUICK-TEST.md or TESTING.md" -ForegroundColor Gray

