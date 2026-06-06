"""
Multi-city image downloader.
Reads city and places from resources/*.txt files.
Downloads images to images/{city}/{place}/ folders.
"""

import os
import time
import re
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from urllib.parse import quote
import requests
from pathlib import Path

def load_cities_and_places(resources_dir='resources'):
    """Load cities and their places from text files."""
    cities = {}
    resources_path = Path(resources_dir)
    
    if not resources_path.exists():
        print(f"❌ Resources directory not found: {resources_dir}")
        return cities
    
    for txt_file in resources_path.glob('*.txt'):
        city_name = txt_file.stem  # Filename without .txt
        places = []
        
        with open(txt_file, 'r', encoding='utf-8') as f:
            for line in f:
                place = line.strip()
                if place and not place.startswith('#'):  # Skip empty lines and comments
                    places.append(place)
        
        if places:
            cities[city_name] = places
            print(f"✅ Loaded {len(places)} places for {city_name}")
    
    return cities

def sanitize_folder_name(name):
    """Convert name to valid folder name."""
    sanitized = re.sub(r'[<>:"/\\|?*]', '', name)
    sanitized = sanitized.replace(' - ', '_').replace(', ', '_').replace(' ', '_')
    return sanitized

def get_image_urls(search_query, num_images=6):
    """Get image URLs from Google Images."""
    chrome_options = Options()
    chrome_options.add_argument('--headless=new')
    chrome_options.add_argument('--no-sandbox')
    chrome_options.add_argument('--disable-dev-shm-usage')
    
    driver = webdriver.Chrome(options=chrome_options)
    
    try:
        search_url = f"https://www.google.com/search?q={quote(search_query)}&tbm=isch"
        driver.get(search_url)
        time.sleep(2)
        
        # Scroll to load more images
        for _ in range(3):
            driver.execute_script("window.scrollBy(0, 1000);")
            time.sleep(0.5)
        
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
        return good_urls[:num_images]
        
    except Exception as e:
        print(f"    ❌ Error: {e}")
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

def download_place(city_name, place_name, images_dir='images', num_images=6):
    """Download images for a place in a city."""
    folder_name = sanitize_folder_name(place_name)
    city_folder = sanitize_folder_name(city_name)
    place_folder = os.path.join(images_dir, city_folder, folder_name)
    os.makedirs(place_folder, exist_ok=True)
    
    # Check existing
    existing = [f for f in os.listdir(place_folder) if f.endswith(('.jpg', '.png', '.webp'))]
    if len(existing) >= num_images:
        print(f"    ✅ Already has {len(existing)} images")
        return True
    
    # Get URLs
    search_query = f"{place_name} {city_name} Japan"
    print(f"    🌐 Searching: {search_query}")
    urls = get_image_urls(search_query, num_images)
    
    if not urls:
        print(f"    ❌ No URLs found")
        return False
    
    # Download
    print(f"    📥 Downloading {len(urls)} images...")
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
        
        if download_image(url, save_path):
            if os.path.exists(save_path) and os.path.getsize(save_path) > 1000:
                downloaded += 1
        
        time.sleep(0.1)
    
    print(f"    ✨ Downloaded {downloaded} images")
    return downloaded > 0

def main():
    """Main function."""
    print("=" * 60)
    print("🌏 MULTI-CITY IMAGE DOWNLOADER")
    print("=" * 60)
    
    # Load cities and places
    cities = load_cities_and_places('resources')
    
    if not cities:
        print("❌ No cities found! Add .txt files to resources/ folder.")
        return
    
    print(f"\n📋 Found {len(cities)} cities: {', '.join(cities.keys())}")
    print()
    
    # Ask which city to download
    print("Which city would you like to download?")
    city_list = list(cities.keys())
    for idx, city in enumerate(city_list, 1):
        print(f"  {idx}. {city} ({len(cities[city])} places)")
    print(f"  {len(city_list) + 1}. All cities")
    
    choice = input("\nEnter number: ").strip()
    
    try:
        choice_num = int(choice)
        if choice_num == len(city_list) + 1:
            selected_cities = cities
        elif 1 <= choice_num <= len(city_list):
            city_name = city_list[choice_num - 1]
            selected_cities = {city_name: cities[city_name]}
        else:
            print("❌ Invalid choice")
            return
    except:
        print("❌ Invalid input")
        return
    
    # Download images
    images_dir = 'images'
    os.makedirs(images_dir, exist_ok=True)
    
    total_places = sum(len(places) for places in selected_cities.values())
    current = 0
    
    for city_name, places in selected_cities.items():
        print(f"\n{'=' * 60}")
        print(f"🏙️ {city_name.upper()} ({len(places)} places)")
        print('=' * 60)
        
        successful = 0
        for idx, place in enumerate(places, 1):
            current += 1
            print(f"\n[{current}/{total_places}] 📍 {place}")
            if download_place(city_name, place, images_dir, num_images=6):
                successful += 1
            time.sleep(1)
        
        print(f"\n✅ {city_name}: {successful}/{len(places)} places downloaded")
    
    print("\n" + "=" * 60)
    print("✨ DOWNLOAD COMPLETE!")
    print("=" * 60)

if __name__ == "__main__":
    main()
