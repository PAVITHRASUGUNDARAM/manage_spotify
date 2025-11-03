# Quick Start Guide

## 🚀 Start the Spotify Auth Server in Docker

### Option 1: Using the helper script (Recommended)
```powershell
.\start-auth-server.ps1
```

### Option 2: Using Docker Compose directly
```powershell
# Build and start the auth server
docker-compose up -d spotify-auth
```

### Option 3: Using the dedicated compose file
```powershell
docker-compose -f docker-compose.auth.yml up -d
```

## ✅ Verify the Server is Running

Open your browser:
```
http://localhost:8080/authorize
```

You should see the Spotify authorization page.

## 🎯 Run Terraform

Now run Terraform commands normally (not in Docker):

```powershell
terraform init
terraform plan
terraform apply
```

When you run `terraform apply`:
1. ✅ Browser opens asking you to log in to Spotify
2. ✅ Token is sent to the Docker auth server on port 8080
3. ✅ Terraform authenticates and manages your Spotify resources

## 🛑 Stop the Auth Server

```powershell
.\stop-auth-server.ps1
```

Or:
```powershell
docker-compose down spotify-auth
```

## 📋 Summary

**One line:** Docker runs the Spotify authentication server so Terraform can log in to your Spotify account and work properly.

**Steps:**
1. ✅ Start auth server: `.\start-auth-server.ps1`
2. ✅ Run Terraform: `terraform apply`
3. ✅ Authenticate via browser
4. ✅ Done!

