"""
Simple image downloader using Google Images with Selenium.
Extracts URLs from page source instead of clicking thumbnails.
"""

import os
import time
import re
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from urllib.parse import quote
import requests

# List of places
PLACES = [
    "Arashiyama",
    "Eikan-do",
    "Tofuku-ji",
    "Kiyomizu-dera",
    "Kitano Tenmangu",
    "Kōyōzan Jingo-ji",
    "Kibune Area",
    "Enkō-ji",
    "Kōdai-ji",
    "Kōmyō-ji",
    "The Philosopher's Path",
    "Sanzen-in Monzeki",
    "Shimei-in",
    "Shimogamo Shrine",
    "Jōruri-ji",
    "Ryōan-ji",
    "Kuwayama Shrine",
    "Bishamon-dō",
    "Umekoji Park",
    "Daigo-ji",
    "Jōjakkō-ji",
    "Tenryu-ji",
    "Ninna-ji",
    "Hozu Gorge",
    "Kyoto Prefectural Botanical Garden",
    "Byodō-in",
    "Kamo-wake-ikazuchi Shrine",
    "Hōkyō-in",
    "Myōshin-ji Taizō-in",
    "Shōbō-ji",
    "Sanjūsangen-dō",
    "Zenrin-ji",
    "Nijo Castle",
    "Kōngō-in",
    "Jōnan-miya Shrine",
    "Kasagi-yama Momiji Park",
    "Nison-in",
    "Iwashimizu Hachimangū",
    "Kōshō-ji",
    "Mukaijima Shrine",
    "Chōan-ji",
    "Keihanna Memorial Park",
    "Former Saga Gosho",
    "Maruyama Park",
    "Senyū-ji",
    "Narai-ji",
    "Iwakura Jissō-in Monzeki",
    "Zui-shin-in",
    "Chion-in",
    "Kan'jū-ji",
    "Ankokū-ji",
    "Yamashina Waterway"
]

def sanitize_folder_name(name):
    """Convert place name to valid folder name."""
    sanitized = re.sub(r'[<>:"/\\|?*]', '', name)
    sanitized = sanitized.replace(' - ', '_').replace(', ', '_').replace(' ', '_')
    return sanitized

def get_image_urls(search_query, num_images=6):
    """Get image URLs from Google Images."""
    print(f"  🌐 Opening browser...")
    
    chrome_options = Options()
    chrome_options.add_argument('--headless=new')
    chrome_options.add_argument('--no-sandbox')
    chrome_options.add_argument('--disable-dev-shm-usage')
    
    driver = webdriver.Chrome(options=chrome_options)
    
    try:
        # Navigate to Google Images
        search_url = f"https://www.google.com/search?q={quote(search_query)}&tbm=isch"
        driver.get(search_url)
        time.sleep(2)
        
        # Scroll to load more images
        for _ in range(3):
            driver.execute_script("window.scrollBy(0, 1000);")
            time.sleep(0.5)
        
        # Extract URLs from page source
        print(f"  📄 Extracting URLs...")
        page_source = driver.page_source
        
        # Find image URLs
        url_pattern = r'https://[^"\'<>\s]+\.(?:jpg|jpeg|png|webp)'
        found_urls = re.findall(url_pattern, page_source, re.IGNORECASE)
        
        # Filter out thumbnails
        good_urls = []
        seen = set()
        for url in found_urls:
            if url not in seen and 'encrypted-tbn' not in url and 'gstatic' not in url:
                good_urls.append(url)
                seen.add(url)
                if len(good_urls) >= num_images:
                    break
        
        driver.quit()
        print(f"  ✅ Found {len(good_urls)} URLs")
        return good_urls[:num_images]
        
    except Exception as e:
        print(f"  ❌ Error: {e}")
        driver.quit()
        return []

def download_image(url, save_path):
    """Download image from URL."""
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        response = requests.get(url, headers=headers, timeout=(5, 8), stream=True)
        
        if response.status_code == 200:
            with open(save_path, 'wb') as f:
                for chunk in response.iter_content(chunk_size=8192):
                    if chunk:
                        f.write(chunk)
            return True
        return False
    except:
        return False

def download_place(place_name, images_dir='images', num_images=6):
    """Download images for a place."""
    print(f"\n📍 {place_name}")
    
    folder_name = sanitize_folder_name(place_name)
    place_folder = os.path.join(images_dir, folder_name)
    os.makedirs(place_folder, exist_ok=True)
    
    # Check existing
    existing = [f for f in os.listdir(place_folder) if f.endswith(('.jpg', '.png', '.webp'))]
    if len(existing) >= num_images:
        print(f"  ✅ Already has {len(existing)} images")
        return True
    
    # Get URLs
    search_query = f"{place_name} Kyoto Japan"
    urls = get_image_urls(search_query, num_images)
    
    if not urls:
        print(f"  ❌ No URLs found")
        return False
    
    # Download
    print(f"  📥 Downloading...")
    downloaded = 0
    for idx, url in enumerate(urls):
        ext = '.jpg'
        if '.png' in url.lower():
            ext = '.png'
        elif '.webp' in url.lower():
            ext = '.webp'
        
        save_path = os.path.join(place_folder, f"image_{downloaded + 1}{ext}")
        
        if os.path.exists(save_path):
            downloaded += 1
            continue
        
        print(f"    {downloaded + 1}/{num_images}...", end=' ', flush=True)
        if download_image(url, save_path):
            if os.path.exists(save_path) and os.path.getsize(save_path) > 1000:
                print("✅")
                downloaded += 1
            else:
                print("❌")
                if os.path.exists(save_path):
                    os.remove(save_path)
        else:
            print("⏭️")
        
        time.sleep(0.1)
    
    print(f"  ✨ Downloaded {downloaded} images")
    return downloaded > 0

def main():
    """Main function."""
    print("=" * 50)
    print("🏯 KYOTO PLACES IMAGE DOWNLOADER (SIMPLE)")
    print("=" * 50)
    
    images_dir = 'images'
    os.makedirs(images_dir, exist_ok=True)
    
    successful = 0
    for idx, place in enumerate(PLACES, 1):
        print(f"\n[{idx}/{len(PLACES)}]", end=" ")
        if download_place(place, images_dir, num_images=6):
            successful += 1
        time.sleep(1)
    
    print("\n" + "=" * 50)
    print(f"✅ Successful: {successful}/{len(PLACES)}")
    print("=" * 50)

if __name__ == "__main__":
    main()
