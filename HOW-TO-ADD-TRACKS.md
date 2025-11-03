# How to Add Tracks to Your Spotify Playlist

Your Terraform setup is working correctly! Here's how to add more tracks to your playlist.

## 📝 Step-by-Step Guide

### 1. Edit `playlist.tf`

Open `playlist.tf` and find the `data "spotify_search_track" "tracks"` block.

### 2. Add More Tracks

Add entries to the `for_each` map. Format:

```hcl
"track_key" = { artist = "Artist Name", name = "Song Name" }
```

**Example:**
```hcl
data "spotify_search_track" "tracks" {
  for_each = {
    "lose_yourself"    = { artist = "Eminem", name = "Lose Yourself" }
    "blinding_lights"  = { artist = "The Weeknd", name = "Blinding Lights" }
    "levitating"       = { artist = "Dua Lipa", name = "Levitating" }
    "shape_of_you"     = { artist = "Ed Sheeran", name = "Shape of You" }
    "bad_guy"          = { artist = "Billie Eilish", name = "bad guy" }
    "watermelon_sugar" = { artist = "Harry Styles", name = "Watermelon Sugar" }
  }

  artist = each.value.artist
  name   = each.value.name
}
```

### 3. Apply Changes

```powershell
terraform plan    # Preview changes
terraform apply   # Apply changes
```

## 🎵 Popular Track Examples

Here are some examples you can add:

```hcl
"shape_of_you"      = { artist = "Ed Sheeran", name = "Shape of You" }
"bad_guy"           = { artist = "Billie Eilish", name = "bad guy" }
"watermelon_sugar"  = { artist = "Harry Styles", name = "Watermelon Sugar" }
"driver_license"    = { artist = "Olivia Rodrigo", name = "drivers license" }
"good_4_u"          = { artist = "Olivia Rodrigo", name = "good 4 u" }
"stay"              = { artist = "The Kid LAROI", name = "STAY" }
"as_it_was"         = { artist = "Harry Styles", name = "As It Was" }
```

## ⚠️ Important Notes

1. **Track Key**: Must be unique (use lowercase with underscores)
2. **Artist Name**: Must match Spotify's artist name exactly
3. **Song Name**: Must match Spotify's track name exactly
4. **Search**: Terraform searches Spotify, so slight variations might work

## 🔍 Finding Exact Track Names

If a track isn't found:
1. Search on Spotify first
2. Use the exact artist and track name as shown on Spotify
3. Check for special characters, capitalization, etc.

## 📋 Current Status

✅ **Your setup is working!**
- Terraform is connected to Spotify ✅
- Playlist exists and is being managed ✅
- Current tracks: Lose Yourself, Blinding Lights, Levitating ✅

## 🚀 Quick Example

To add "Shape of You" by Ed Sheeran:

1. Edit `playlist.tf`
2. Add this line inside the `for_each` block:
   ```hcl
   "shape_of_you" = { artist = "Ed Sheeran", name = "Shape of You" },
   ```
3. Run `terraform plan` to see the changes
4. Run `terraform apply` to add it to your playlist

## 🎯 Result

After running `terraform apply`, your playlist will be updated on Spotify with all the tracks you specified!

