
# Spotify Terraform with Docker Auth Server

Manage Spotify playlists with Terraform while the Spotify authentication proxy runs in Docker.

## Features

- Terraform-managed Spotify playlist (`main.tf` + `playlist.tf`)
- Dockerized Spotify authentication server exposed on `http://localhost:8080`
- Helper scripts for starting/stopping the auth server
- Docs for testing, adding tracks, and CI workflows

## Prerequisites

- Docker Desktop (running)  
- Spotify developer app (client ID + secret)  
- Terraform CLI installed locally  
- Valid Spotify OAuth token for Terraform (`terraform.tfvars`)

## Repository Layout

```text
.
├── main.tf                     # Terraform provider config
├── playlist.tf                 # Playlist resource definition
├── variables.tf                # Terraform variables
├── terraform.tfvars            # Your secrets/values (not in git)
├── auth_proxy.py               # Spotify auth server (runs in Docker)
├── Dockerfile                  # Terraform Dockerfile (optional)
├── Dockerfile.auth             # Auth server Dockerfile
├── docker-compose.yml          # Services: auth server + optional Terraform
├── docker-compose.auth.yml     # Auth server standalone compose file
├── start-auth-server.ps1       # PowerShell: start auth proxy
├── stop-auth-server.ps1        # PowerShell: stop auth proxy
├── README-DOCKER-AUTH.md       # Detailed auth proxy instructions
├── QUICK-START.md              # One-page quick guide
├── HOW-TO-ADD-TRACKS.md        # Playlist customization
├── TESTING.md                  # Testing instructions
└── SETUP-COMPLETE.md           # Summary of what’s been configured
```

## 1. Configure Spotify Credentials

1. Edit `auth_proxy.py`:
   ```python
   CLIENT_ID = "your_client_id"
   CLIENT_SECRET = "your_client_secret"
   ```
2. Go to https://developer.spotify.com/dashboard → Dashboard → Your App
   - Add `http://localhost:8080/callback` to Redirect URIs

3. In `terraform.tfvars`, set:
   ```hcl
   spotify_api_key = "your_oauth_token"
   playlist_name   = "Terraform Vibes"
   playlist_description = "A playlist managed by Terraform"
   ```

## 2. Start the Auth Server

```powershell
# recommended helper script:
.\start-auth-server.ps1

# or manual compose command:
docker-compose up -d spotify-auth
```

Verify it’s running: http://localhost:8080/authorize

## 3. Run Terraform

Run Terraform commands from your host terminal (auth server must keep running):

```powershell
terraform init
terraform plan
terraform apply
```

Terraform opens the Spotify login page, gets the token via the Docker auth server, and then manages the playlist.

## 4. Add Songs to Playlists

Edit `playlist.tf`:

```hcl
data "spotify_search_track" "tracks" {
  for_each = {
    "lose_yourself"   = { artist = "Eminem", name = "Lose Yourself" }
    "blinding_lights" = { artist = "The Weeknd", name = "Blinding Lights" }
    "levitating"      = { artist = "Dua Lipa", name = "Levitating" }
    "shape_of_you"    = { artist = "Ed Sheeran", name = "Shape of You" } # add here
  }

  artist = each.value.artist
  name   = each.value.name
}

resource "spotify_playlist" "terraform_vibes" {
  name        = var.playlist_name
  description = var.playlist_description
  public      = true

  tracks = [for track in data.spotify_search_track.tracks : track.tracks[0].id]
}
```

Then re-run:

```powershell
terraform plan
terraform apply
```

More guidance is in `HOW-TO-ADD-TRACKS.md`.

## 5. Stop the Auth Server

```powershell
.\stop-auth-server.ps1
# or
docker-compose down
```

## Troubleshooting

- **Auth server not reachable**: ensure Docker Desktop is running and container `spotify-auth` is up (`docker ps`).
- **OAuth callback failing**: check redirect URI matches `http://localhost:8080/callback`.
- **Track not found**: ensure the artist and song name match exactly; search directly in the Spotify app to confirm spelling.

---
