#!/bin/bash
# Quick start script for Docker-based Spotify Terraform

set -e

echo "🚀 Starting Spotify Terraform with Docker..."

# Check if Docker is running
if ! docker info > /dev/null 2>&1; then
    echo "❌ Error: Docker is not running. Please start Docker and try again."
    exit 1
fi

# Build Docker images
echo "📦 Building Docker images..."
docker-compose build

# Check if SPOTIFY_API_KEY is set
if [ -z "$SPOTIFY_API_KEY" ]; then
    echo "⚠️  Warning: SPOTIFY_API_KEY environment variable is not set."
    echo "   You can set it with: export SPOTIFY_API_KEY=your_token_here"
    echo "   Or start the auth proxy: docker-compose up auth-proxy"
fi

# Initialize Terraform
echo "🔧 Initializing Terraform..."
docker-compose run --rm terraform terraform init

echo "✅ Setup complete!"
echo ""
echo "Available commands:"
echo "  make plan      - Plan Terraform changes"
echo "  make apply     - Apply Terraform changes"
echo "  make validate  - Validate Terraform configuration"
echo "  make format    - Format Terraform files"
echo ""
echo "Or use docker-compose directly:"
echo "  docker-compose run --rm terraform terraform <command>"

