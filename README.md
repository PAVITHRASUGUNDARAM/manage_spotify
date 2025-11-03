# Spotify Terraform with Docker CI/CD

This project uses Terraform to manage Spotify playlists with Docker containerization and CI/CD pipeline.

## 🚀 Features

- Terraform-managed Spotify playlists
- Docker containerization for consistent environments
- CI/CD pipeline with GitHub Actions
- Local development with Docker Compose
- Automated testing and validation

## 📋 Prerequisites

- Docker and Docker Compose installed
- Spotify Developer Account (for API credentials)
- GitHub account (for CI/CD)

## 🛠️ Setup

### 1. Clone the Repository

```bash
git clone <your-repo-url>
cd spotify-terraform
```

### 2. Configure Spotify API Credentials

Update `auth_proxy.py` with your Spotify API credentials:
- `CLIENT_ID`: Your Spotify App Client ID
- `CLIENT_SECRET`: Your Spotify App Client Secret

Get these from: https://developer.spotify.com/dashboard

### 3. Set Environment Variables

Create a `.env` file (optional, for docker-compose):

```bash
SPOTIFY_API_KEY=your_api_key_here
```

Or set environment variable directly:
```bash
export SPOTIFY_API_KEY=your_api_key_here
```

## 🐳 Docker Usage

### Build the Docker Image

```bash
docker-compose build
```

### Run Terraform Commands

Using Make (recommended):
```bash
make init      # Initialize Terraform
make plan      # Plan changes
make apply     # Apply changes
make validate  # Validate configuration
make format    # Format Terraform files
```

Or using Docker Compose directly:
```bash
docker-compose run --rm terraform terraform init
docker-compose run --rm terraform terraform plan
docker-compose run --rm terraform terraform apply
```

### Run Auth Proxy Server

```bash
docker-compose up auth-proxy
```

Then visit: http://localhost:8080/authorize

## 🔄 CI/CD Pipeline

The GitHub Actions workflow (`/.github/workflows/ci-cd.yml`) includes:

1. **Terraform Lint & Validate**: Checks formatting and validates configuration
2. **Terraform Plan**: Creates execution plan on PRs and pushes
3. **Terraform Apply**: Automatically applies changes on main/master branch

### Setting up GitHub Secrets

1. Go to your GitHub repository
2. Navigate to Settings → Secrets and variables → Actions
3. Add the following secret:
   - `SPOTIFY_API_KEY`: Your Spotify OAuth token

### Manual Workflow Trigger

You can manually trigger the workflow from the GitHub Actions tab.

## 📁 Project Structure

```
.
├── main.tf              # Main Terraform configuration
├── playlist.tf          # Playlist resource definitions
├── variables.tf         # Variable definitions
├── terraform.tfvars     # Variable values (local, not in git)
├── auth_proxy.py        # OAuth authentication server
├── Dockerfile           # Docker image definition
├── docker-compose.yml   # Docker Compose configuration
├── requirements.txt     # Python dependencies
├── Makefile            # Convenience commands
└── .github/
    └── workflows/
        └── ci-cd.yml    # GitHub Actions workflow
```

## 🔐 Security Notes

- Never commit `terraform.tfvars` with sensitive data
- Use GitHub Secrets for CI/CD credentials
- Keep `SPOTIFY_API_KEY` secure and rotate regularly
- The `.dockerignore` file excludes sensitive files from Docker builds

## 🧪 Testing

Run validation before committing:

```bash
make test
```

This runs:
- `terraform fmt` (format check)
- `terraform validate` (syntax validation)

## 📝 Development Workflow

1. **Local Development**:
   ```bash
   # Make changes to .tf files
   make format
   make validate
   make plan
   make apply
   ```

2. **Before Committing**:
   ```bash
   make test
   git add .
   git commit -m "Your message"
   git push
   ```

3. **CI/CD Pipeline**:
   - Automatically runs on push/PR
   - Validates and plans on PRs
   - Applies on main/master branch

## 🐛 Troubleshooting

### Docker Issues

- **Port 8080 already in use**: Change port in `docker-compose.yml` and `main.tf`
- **Permission denied**: Use `sudo` or add user to docker group
- **Image not found**: Run `docker-compose build` first

### Terraform Issues

- **Provider not found**: Run `make init` or `terraform init`
- **Authentication failed**: Check `SPOTIFY_API_KEY` environment variable
- **State locked**: Remove `.terraform.tfstate.lock.info` if stuck

### Auth Proxy Issues

- **Can't connect to auth server**: Ensure auth-proxy container is running
- **Token expired**: Regenerate token using auth proxy

## 📚 Additional Resources

- [Terraform Documentation](https://www.terraform.io/docs)
- [Spotify Web API](https://developer.spotify.com/documentation/web-api)
- [Docker Documentation](https://docs.docker.com/)
- [GitHub Actions](https://docs.github.com/en/actions)

## 📄 License

[Add your license here]

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Run `make test`
5. Submit a pull request

