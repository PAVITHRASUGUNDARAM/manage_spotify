# Docker Setup for Spotify Auth Server

This guide shows you how to run the Spotify authentication server in Docker, so Terraform can authenticate with Spotify.

## 🎯 Overview

The Spotify OAuth flow requires the auth server to run on `http://localhost:8080`. Docker runs this server in a container and maps it to your host machine's port 8080.

## 🚀 Quick Start

### Step 1: Build and Start the Auth Server

```powershell
# Build the Docker image
docker-compose -f docker-compose.auth.yml build

# Start the auth server
docker-compose -f docker-compose.auth.yml up -d
```

Or use the simplified compose file:

```powershell
docker-compose up -d spotify-auth
```

### Step 2: Verify the Server is Running

Open your browser and go to:
```
http://localhost:8080/authorize
```

You should see the Spotify authorization page.

### Step 3: Run Terraform

With the auth server running in Docker, you can now use Terraform normally:

```powershell
# Initialize Terraform
terraform init

# Plan your changes
terraform plan

# Apply your changes
terraform apply
```

When you run `terraform apply`, it will:
1. Open a browser window asking you to log in to Spotify
2. Send the OAuth token to the Docker auth server on port 8080
3. Complete authentication and proceed with your Terraform operations

### Step 4: Stop the Auth Server (when done)

```powershell
docker-compose -f docker-compose.auth.yml down
```

## 📁 Files

- `Dockerfile.auth` - Docker image for the auth server
- `docker-compose.auth.yml` - Docker Compose configuration for auth server
- `auth_proxy.py` - The Python authentication server script
- `main.tf` - Your Terraform configuration (uses `http://localhost:8080`)

## 🔧 Configuration

### Update Spotify Credentials

Edit `auth_proxy.py` and update:
```python
CLIENT_ID = "your_client_id_here"
CLIENT_SECRET = "your_client_secret_here"
```

Get these from: https://developer.spotify.com/dashboard

### Check Logs

View the auth server logs:
```powershell
docker-compose -f docker-compose.auth.yml logs -f
```

## ✅ Verification Checklist

- [ ] Docker Desktop is running
- [ ] Auth server container is running (`docker ps`)
- [ ] Can access http://localhost:8080/authorize in browser
- [ ] Terraform can connect to auth server
- [ ] OAuth flow completes successfully

## 🐛 Troubleshooting

### Port 8080 already in use
```powershell
# Find what's using port 8080
netstat -ano | findstr :8080

# Or change the port in docker-compose.auth.yml:
ports:
  - "8081:8080"  # Use 8081 on host instead
```

### Auth server not starting
```powershell
# Check logs
docker-compose -f docker-compose.auth.yml logs

# Rebuild the image
docker-compose -f docker-compose.auth.yml build --no-cache
docker-compose -f docker-compose.auth.yml up -d
```

### Terraform can't connect
- Ensure the auth server container is running: `docker ps`
- Check the container logs: `docker-compose logs spotify-auth`
- Verify port mapping: `docker port spotify-auth`

## 📝 Summary

**In one line:** Docker runs the Spotify authentication server so Terraform can log in to your Spotify account and work properly.

**Workflow:**
1. Start auth server: `docker-compose -f docker-compose.auth.yml up -d`
2. Run Terraform: `terraform apply`
3. Authenticate via browser
4. Terraform manages Spotify resources ✅

