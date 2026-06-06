# Kyoto Places Guide - Usage Instructions

## Overview
This application displays beautiful images of 50+ Kyoto places. Images are stored locally for fast loading and offline access.

## Setup

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Download Images
Run the download script to fetch images from Bing Image Search:

```bash
python download_images.py
```

This script will:
- Download 6 images per place (50+ places total)
- Save images to the `images/` folder
- Create organized subfolders for each place
- Show progress and summary statistics

**Time estimate:** 5-10 minutes depending on internet speed

### 3. Run the Application
```bash
streamlit run app.py
```

Or use the alternative version with more features:
```bash
streamlit run app_local.py
```

## Features

### Main App (`app.py`)
- ✅ Display 50+ Kyoto places
- ✅ Local image loading (fast)
- ✅ Search/filter functionality
- ✅ Gallery view with multiple images per place
- ✅ Automatic fallback for missing images

### Enhanced App (`app_local.py`)
- ✅ All features from main app
- ✅ Statistics dashboard (total places, images)
- ✅ Filter to show only places with images
- ✅ Image information panel
- ✅ Detailed sidebar instructions

## File Structure

```
KyotoPlaces/
├── app.py                 # Main Streamlit application
├── app_local.py          # Enhanced version with stats
├── download_images.py    # Image download script
├── requirements.txt      # Python dependencies
├── USAGE.md             # This file
└── images/              # Downloaded images (created by script)
    ├── Arashiyama/
    │   ├── image_1.jpg
    │   ├── image_2.jpg
    │   └── ...
    ├── Kiyomizu-dera/
    │   └── ...
    └── ...
```

## How It Works

### Image Download Process
1. **Script**: `download_images.py`
2. **Method**: Scrapes Bing Image Search
3. **Storage**: Images saved to `images/{place_name}/`
4. **Naming**: Sequential (`image_1.jpg`, `image_2.jpg`, etc.)

### Image Display
1. App looks for images in `images/` folder
2. Matches place name to folder name
3. Displays all available images in gallery
4. Shows warning if no images found

## Customization

### Download More/Fewer Images
Edit `download_images.py`:
```python
# Change this line (default is 6)
download_images_for_place(place, images_dir, num_images=6)
```

### Add New Places
Edit the `PLACES` list in both `app.py` and `download_images.py`:
```python
PLACES = [
    "Arashiyama",
    "Your New Place Name",
    # ...
]
```

## Troubleshooting

### No Images Showing
- Run `python download_images.py` to download images
- Check that `images/` folder exists
- Verify subfolders contain image files

### Download Fails
- Check internet connection
- Some places may have fewer images available
- Script will skip places that already have images

### Slow Loading
- Images are loaded locally (should be fast)
- If slow, check disk speed
- Reduce image quality in download script if needed

## Advanced Usage

### Re-download Specific Place
Delete the folder in `images/` and re-run the download script:
```bash
Remove-Item -Recurse images/Arashiyama
python download_images.py
```

### Batch Processing
The download script processes all places automatically. To process specific places:
1. Edit `PLACES` list in `download_images.py`
2. Comment out places you don't want
3. Run the script

## Notes

- **Image Source**: Bing Image Search (public images)
- **Storage**: Local filesystem (`images/` folder)
- **Performance**: Fast loading (no network requests during display)
- **Offline**: Works offline after images are downloaded
- **Updates**: Re-run download script to refresh images

## Tips

1. **First Time Setup**: Run download script before first use
2. **Disk Space**: ~300-500 MB for all images
3. **Image Quality**: Download script fetches high-quality images
4. **Search**: Use search box to find specific places
5. **Pagination**: App splits into pages when showing many places

## Support

For issues or questions:
1. Check `images/` folder exists and has content
2. Verify all dependencies installed
3. Try re-downloading images for problematic places
4. Check console output for error messages
