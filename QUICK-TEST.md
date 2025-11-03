# Quick Test Commands

Follow these commands in order to test your Docker CI/CD setup:

## Step 1: Start Docker Desktop
**IMPORTANT:** Make sure Docker Desktop is running before proceeding!

## Step 2: Build the Docker Image

```powershell
# In PowerShell (Windows)
docker-compose build
```

```bash
# In Bash (Linux/Mac)
docker-compose build
```

## Step 3: Test Basic Commands

```powershell
# Check Terraform version
docker-compose run --rm terraform terraform version

# Initialize Terraform
docker-compose run --rm terraform terraform init

# Validate configuration
docker-compose run --rm terraform terraform validate

# Format check
docker-compose run --rm terraform terraform fmt -check
```

## Step 4: Test with Make (if available)

If you have Make installed on Windows:

```powershell
# Install Make for Windows: choco install make
# Or use WSL: wsl make

make build
make init
make validate
make format
```

## Step 5: Test Auth Proxy

```powershell
# Start auth proxy
docker-compose up auth-proxy

# In another terminal, test it's running
curl http://localhost:8080
# Or open browser: http://localhost:8080

# Stop it
docker-compose down
```

## Step 6: Full Test with API Key

```powershell
# Set your API key (optional, for full test)
$env:SPOTIFY_API_KEY = "your_token_here"

# Run plan
docker-compose run --rm terraform terraform plan
```

## ✅ Success Indicators

- ✅ Docker image builds without errors
- ✅ `terraform version` shows Terraform installed
- ✅ `terraform init` downloads providers successfully
- ✅ `terraform validate` returns "Success!"
- ✅ Auth proxy starts and listens on port 8080

## ❌ Common Issues

**Error: "Docker Desktop is not running"**
- Solution: Start Docker Desktop application

**Error: "Cannot find docker-compose"**
- Solution: Use `docker compose` (without hyphen) for newer versions

**Error: "Port 8080 already in use"**
- Solution: Stop other services on port 8080 or change port in docker-compose.yml

**Warning: "SPOTIFY_API_KEY variable is not set"**
- This is OK for testing - you only need it for actual Terraform operations

