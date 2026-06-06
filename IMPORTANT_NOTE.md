# Important Note about google_images_download

## Current Issue

The `google_images_download` library is **currently not working** properly due to changes in how Google Images works. Google has implemented measures that prevent automated downloading without using a full browser (Selenium + ChromeDriver).

### Why It's Not Working

The library shows errors like:
```
Unfortunately all 6 could not be downloaded because some images were not downloadable. 0 is all we got for this search filter!
```

This happens because:
1. Google Images changed their page structure
2. The library tries to download without a proper browser driver
3. Google blocks automated requests

## Solutions

### Option 1: Use Selenium ChromeDriver (Recommended for google_images_download)

You would need to:
1. Install Selenium: `pip install selenium`
2. Download ChromeDriver: https://chromedriver.chromium.org/
3. Add chromedriver path to the script

**Update the script:**
```python
arguments = {
    "keywords": search_query,
    "limit": num_images,
    "chromedriver": "path/to/chromedriver.exe",  # Add this
    # ... other arguments
}
```

### Option 2: Use Alternative Library - google-images-search (Better)

Install: `pip install Google-Images-Search`

This uses Google Custom Search API (requires API key from Google Cloud Console).

### Option 3: Use Bing Image Search (Easiest - Already Implemented)

I've created a backup script that uses Bing Image Search with simple web scraping:

**File:** `download_images_bing.py`

This is more reliable and doesn't require API keys or ChromeDriver.

### Option 4: Use Unsplash or Pexels API

These services have free APIs for downloading images:
- Unsplash API: https://unsplash.com/developers
- Pexels API: https://www.pexels.com/api/

## Recommended Approach

**Use the Bing-based downloader** (I'll create it for you) which:
- ✅ No API keys needed
- ✅ No ChromeDriver required  
- ✅ Works reliably
- ✅ Simple to use
- ⚠️ May have some rate limiting

**OR**

**Get Google Custom Search API key** and use that with proper google-images-search library.

## Current Script Status

The `download_images.py` script uses `google_images_download` as requested, but it **will not download any images** without ChromeDriver setup.

To make it work:
1. Download ChromeDriver for your browser version
2. Update the script with the path
3. This may still have limitations (Google blocks it)

**Better solution:** Use a different approach (Bing, API-based, or Selenium with full browser automation).
