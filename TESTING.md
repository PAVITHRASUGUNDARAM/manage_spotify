# Testing Guide for Docker CI/CD Setup

This guide shows you how to verify that your Docker CI/CD setup is working correctly.

## 🧪 Quick Verification Steps

### 1. Check Docker Installation

```bash
# Verify Docker is installed and running
docker --version
docker-compose --version
docker info
```

### 2. Test Docker Build

```bash
# Build the Docker image
docker-compose build

# Or using Make
make build
```

**Expected output:** Should successfully build without errors.

### 3. Test Terraform in Docker

```bash
# Check Terraform version
docker-compose run --rm terraform terraform version

# Initialize Terraform
docker-compose run --rm terraform terraform init

# Validate configuration
docker-compose run --rm terraform terraform validate

# Format check
docker-compose run --rm terraform terraform fmt -check
```

### 4. Test Make Commands

```bash
# Test format
make format

# Test validation
make validate

# Test initialization
make init
```

### 5. Test Auth Proxy in Docker

```bash
# Start auth proxy in background
docker-compose up -d auth-proxy

# Check if it's running
docker-compose ps

# Check logs
docker-compose logs auth-proxy

# Test the endpoint (should return error or token info)
curl http://localhost:8080

# Stop it
docker-compose down
```

### 6. Full End-to-End Test

```bash
# Set your API key (if you have one)
export SPOTIFY_API_KEY="your_token_here"

# Or create .env file with:
# SPOTIFY_API_KEY=your_token_here

# Build and test
docker-compose build
docker-compose run --rm terraform terraform init
docker-compose run --rm terraform terraform validate

# Test plan (this will use your API key)
docker-compose run --rm terraform terraform plan
```

## 🔍 Detailed Verification Checklist

### ✅ Docker Setup
- [ ] Docker image builds successfully
- [ ] Containers can start without errors
- [ ] Terraform binary is accessible in container
- [ ] Python and dependencies are installed

### ✅ Terraform Configuration
- [ ] `terraform init` works in Docker
- [ ] `terraform validate` passes
- [ ] `terraform fmt` formats correctly
- [ ] Variables are accessible via environment variables

### ✅ Network Configuration
- [ ] Terraform container can reach auth-proxy container
- [ ] Port 8080 is accessible from host
- [ ] Docker network is created correctly

### ✅ CI/CD Pipeline (GitHub Actions)
- [ ] Workflow file syntax is correct
- [ ] Secrets are configured in GitHub
- [ ] Pipeline runs on push/PR

## 🐛 Troubleshooting Tests

### Test 1: Check if files are mounted correctly

```bash
docker-compose run --rm terraform ls -la /app
```

Should show your Terraform files.

### Test 2: Check environment variables

```bash
# Set variable
export SPOTIFY_API_KEY="test_key"

# Run container and check
docker-compose run --rm terraform env | grep TF_VAR
```

Should show `TF_VAR_spotify_api_key=test_key`.

### Test 3: Check network connectivity

```bash
# Start auth-proxy
docker-compose up -d auth-proxy

# From terraform container, test connection
docker-compose run --rm terraform curl http://auth-proxy:8080
```

Should connect to auth-proxy service.

## 📊 Expected Results

### Successful Build Output:
```
Building terraform
Step 1/6 : FROM python:3.11-slim as terraform-base
...
Successfully built abc123def456
Successfully tagged spotify-terraform:latest
```

### Successful Terraform Init:
```
Initializing provider plugins...
- Finding conradludgate/spotify versions matching ">= 0.2.0, < 0.3.0"...
- Installing conradludgate/spotify v0.2.x...
Terraform has been successfully initialized!
```

### Successful Validation:
```
Success! The configuration is valid.
```

## 🚀 Next Steps After Testing

Once all tests pass:

1. **Commit your changes:**
   ```bash
   git add .
   git commit -m "Add Docker CI/CD setup"
   git push
   ```

2. **Set up GitHub Secrets:**
   - Go to your repo → Settings → Secrets → Actions
   - Add `SPOTIFY_API_KEY`

3. **Monitor CI/CD Pipeline:**
   - Go to Actions tab in GitHub
   - Watch the workflow run

## ⚠️ Common Issues

### Issue: "Cannot connect to Docker daemon"
**Solution:** Start Docker Desktop or Docker service

### Issue: "Port 8080 already in use"
**Solution:** Change port in `docker-compose.yml` or stop other service

### Issue: "Terraform provider not found"
**Solution:** Run `terraform init` first

### Issue: "Permission denied"
**Solution:** Check file permissions or use `sudo` (Linux) or run as administrator (Windows)


