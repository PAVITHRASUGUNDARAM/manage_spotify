# Data source to search for tracks
data "spotify_search_track" "tracks" {
  for_each = {
    "lose_yourself"    = { artist = "Eminem", name = "Lose Yourself" }
    "shape_of_you"     = { artist = "Ed Sheeran", name = "Shape of You" }
    "watermelon_sugar" = { artist = "Harry Styles", name = "Watermelon Sugar" }
    # Add more tracks here - just add new entries like above!
    # "bad_guy"         = { artist = "Billie Eilish", name = "bad guy" }
    # "watermelon_sugar" = { artist = "Harry Styles", name = "Watermelon Sugar" }
  }

  artist = each.value.artist
  name   = each.value.name
}

# Create the playlist
resource "spotify_playlist" "terraform_vibes" {
  name        = var.playlist_name
  description = var.playlist_description
  public      = true

  tracks = [for track in data.spotify_search_track.tracks : track.tracks[0].id]
}

# Output the playlist URL
output "playlist_url" {
  value       = "https://open.spotify.com/playlist/${spotify_playlist.terraform_vibes.id}"
  description = "The URL of the created playlist"
}