variable "spotify_api_key" {
  description = "Spotify API Key (OAuth token)"
  type        = string
  sensitive   = true
}

variable "playlist_name" {
  description = "Name of the Spotify playlist"
  type        = string
  default     = "Terraform Vibes"
}

variable "playlist_description" {
  description = "Description of the Spotify playlist"
  type        = string
  default     = "A playlist managed by Terraform 🎵"
}