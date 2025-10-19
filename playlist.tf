# Data source to search for tracks
data "spotify_search_track" "lose_yourself" {
  artist = "Eminem"
  name   = "Lose Yourself"
}

data "spotify_search_track" "blinding_lights" {
  artist = "The Weeknd"
  name   = "Blinding Lights"
}

data "spotify_search_track" "levitating" {
  artist = "Dua Lipa"
  name   = "Levitating"
}

# Create the playlist
resource "spotify_playlist" "terraform_vibes" {
  name        = var.playlist_name
  description = var.playlist_description
  public      = true

  tracks = [
    data.spotify_search_track.lose_yourself.tracks[0].id,
    data.spotify_search_track.blinding_lights.tracks[0].id,
    data.spotify_search_track.levitating.tracks[0].id,
  ]
}

# Output the playlist URL
output "playlist_url" {
  value       = "https://open.spotify.com/playlist/${spotify_playlist.terraform_vibes.id}"
  description = "The URL of the created playlist"
}