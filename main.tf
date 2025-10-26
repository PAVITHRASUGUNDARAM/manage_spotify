terraform {
  required_providers {
    spotify = {
      source  = "conradludgate/spotify"
      version = ">= 0.2.0, < 0.3.0"
    }
  }
}

provider "spotify" {
  api_key     = var.spotify_api_key
  auth_server = "http://localhost:8080"
}