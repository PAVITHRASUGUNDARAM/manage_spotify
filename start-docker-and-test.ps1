# Script to start Docker Desktop and run tests
# This script will attempt to start Docker Desktop and then run the test

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Starting Docker Desktop and Testing" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Step 1: Check if Docker Desktop process is running
Write-Host "[Step 1] Checking Docker Desktop status..." -ForegroundColor Yellow
$dockerProcess = Get-Process "Docker Desktop" -ErrorAction SilentlyContinue

if ($dockerProcess) {
    Write-Host "  ℹ️  Docker Desktop process found" -ForegroundColor Cyan
} else {
    Write-Host "  ℹ️  Docker Desktop process not found" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "Please start Docker Desktop manually:" -ForegroundColor Yellow
    Write-Host "  1. Look for Docker Desktop icon in your Start Menu" -ForegroundColor White
    Write-Host "  2. Or search 'Docker Desktop' in Windows Search" -ForegroundColor White
    Write-Host "  3. Launch it and wait for it to fully start (green whale icon)" -ForegroundColor White
    Write-Host ""
    
    # Try to start Docker Desktop if it's installed
    $dockerPath = "C:\Program Files\Docker\Docker\Docker Desktop.exe"
    if (Test-Path $dockerPath) {
        Write-Host "  Attempting to start Docker Desktop..." -ForegroundColor Yellow
        Start-Process $dockerPath
        Write-Host "  ✅ Docker Desktop launch command sent" -ForegroundColor Green
        Write-Host ""
        Write-Host "  ⏳ Waiting for Docker Desktop to start (this may take 30-60 seconds)..." -ForegroundColor Yellow
        
        # Wait for Docker to be ready (max 2 minutes)
        $maxWait = 120
        $waited = 0
        $dockerReady = $false
        
        while ($waited -lt $maxWait) {
            Start-Sleep -Seconds 5
            $waited += 5
            try {
                docker info 2>&1 | Out-Null
                if ($LASTEXITCODE -eq 0) {
                    $dockerReady = $true
                    break
                }
            } catch {
                # Continue waiting
            }
            Write-Host "    Waiting... ($waited seconds)" -ForegroundColor Gray
        }
        
        if ($dockerReady) {
            Write-Host "  ✅ Docker Desktop is now running!" -ForegroundColor Green
        } else {
            Write-Host "  ⚠️  Docker Desktop is starting but not ready yet" -ForegroundColor Yellow
            Write-Host "     Please wait a bit longer and check the Docker Desktop window" -ForegroundColor Yellow
            Write-Host "     Then run: .\test-docker.ps1" -ForegroundColor Yellow
            exit 0
        }
    } else {
        Write-Host "  ❌ Docker Desktop not found at default location" -ForegroundColor Red
        Write-Host "     Please start Docker Desktop manually and then run: .\test-docker.ps1" -ForegroundColor Yellow
        exit 1
    }
}

# Step 2: Verify Docker is actually running
Write-Host ""
Write-Host "[Step 2] Verifying Docker engine is running..." -ForegroundColor Yellow
try {
    docker info | Out-Null
    if ($LASTEXITCODE -eq 0) {
        Write-Host "  ✅ Docker engine is running!" -ForegroundColor Green
    } else {
        Write-Host "  ❌ Docker engine is not responding" -ForegroundColor Red
        Write-Host "     Please ensure Docker Desktop is fully started (green icon)" -ForegroundColor Yellow
        exit 1
    }
} catch {
    Write-Host "  ❌ Cannot connect to Docker engine" -ForegroundColor Red
    Write-Host "     Error: $_" -ForegroundColor Red
    Write-Host ""
    Write-Host "  Please ensure:" -ForegroundColor Yellow
    Write-Host "    1. Docker Desktop is fully started" -ForegroundColor White
    Write-Host "    2. Wait for the green whale icon in system tray" -ForegroundColor White
    Write-Host "    3. Check Docker Desktop window for any errors" -ForegroundColor White
    exit 1
}

# Step 3: Run the test script
Write-Host ""
Write-Host "[Step 3] Running Docker tests..." -ForegroundColor Yellow
Write-Host ""

if (Test-Path ".\test-docker.ps1") {
    & ".\test-docker.ps1"
} else {
    Write-Host "  ❌ test-docker.ps1 not found!" -ForegroundColor Red
    Write-Host "     Current directory: $(Get-Location)" -ForegroundColor Yellow
}

