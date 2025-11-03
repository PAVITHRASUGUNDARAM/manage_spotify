variable "playlist_name" {
  description = "Name of the Spotify playlist"
  type        = string
  default     = "Terraform Vibes"

  validation {
    condition     = length(var.playlist_name) > 0
    error_message = "The playlist name cannot be empty."
  }
}

variable "playlist_description" {
  description = "Description of the Spotify playlist"
  type        = string
  default     = "A playlist managed by Terraform ðŸŽµ"

  validation {
    condition     = length(var.playlist_description) > 0
    error_message = "The playlist description cannot be empty."
  }
}

variable "spotify_api_key" {
  description = "Spotify API key (OAuth token)"
  type        = string
  sensitive   = true
}

# Note: auth_server is hardcoded to http://localhost:8080 in main.tf
# This matches the Docker port mapping