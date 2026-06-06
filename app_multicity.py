"""
Multi-City Places Guide - Streamlit App
Displays images for multiple cities loaded from resources/*.txt files
"""

import streamlit as st
from PIL import Image
import os
from pathlib import Path
import re

# Page configuration
st.set_page_config(page_title="Japan Places Guide", layout="wide", page_icon="🗾")

def load_cities_and_places(resources_dir='resources'):
    """Load cities and their places from text files."""
    cities = {}
    resources_path = Path(resources_dir)
    
    if not resources_path.exists():
        return cities
    
    for txt_file in sorted(resources_path.glob('*.txt')):
        city_name = txt_file.stem
        places = []
        
        with open(txt_file, 'r', encoding='utf-8') as f:
            for line in f:
                place = line.strip()
                if place and not place.startswith('#'):
                    places.append(place)
        
        if places:
            cities[city_name] = places
    
    return cities

def sanitize_folder_name(name):
    """Convert name to valid folder name."""
    sanitized = re.sub(r'[<>:"/\\|?*]', '', name)
    sanitized = sanitized.replace(' - ', '_').replace(', ', '_').replace(' ', '_')
    return sanitized

def get_local_images(city_name, place_name, images_dir='images'):
    """Get local image paths for a place in a city."""
    city_folder = sanitize_folder_name(city_name)
    place_folder = sanitize_folder_name(place_name)
    full_path = os.path.join(images_dir, city_folder, place_folder)
    
    if not os.path.exists(full_path):
        return []
    
    image_extensions = ('.jpg', '.jpeg', '.png', '.webp')
    image_files = []
    
    try:
        for file in sorted(os.listdir(full_path)):
            if file.lower().endswith(image_extensions):
                image_files.append(os.path.join(full_path, file))
    except:
        return []
    
    return image_files

def load_image(image_path):
    """Load an image safely."""
    try:
        return Image.open(image_path)
    except:
        return None

# Custom CSS
st.markdown("""
    <style>
    .main {
        background-color: #f5f5f5;
    }
    .stTabs [data-baseweb="tab-list"] {
        gap: 2px;
    }
    .stTabs [data-baseweb="tab"] {
        padding: 10px 20px;
    }
    h1 {
        color: #8B4513;
        text-align: center;
        padding: 20px;
    }
    .stats-box {
        background-color: white;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        text-align: center;
    }
    .place-info {
        background-color: white;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        margin-bottom: 20px;
    }
    </style>
    """, unsafe_allow_html=True)

# Title
st.markdown("# 🗾 Japan Places Guide")
st.markdown("### Explore Beautiful Locations Across Japan")

# Load cities and places
cities = load_cities_and_places('resources')
images_dir = 'images'

if not cities:
    st.error("""
    ⚠️ **No city data found!**
    
    Please add city files to the `resources/` folder:
    - `resources/Kyoto.txt`
    - `resources/Tokyo.txt`
    - etc.
    
    Each file should contain one place name per line.
    """)
    st.stop()

# Sidebar - City Selection
st.sidebar.title("🏙️ Select City")
selected_city = st.sidebar.selectbox(
    "Choose a city:",
    options=list(cities.keys()),
    index=0
)

# Get places for selected city
places = cities[selected_city]

# Count available images for this city
total_images = 0
places_with_images = 0
for place in places:
    images = get_local_images(selected_city, place, images_dir)
    if images:
        places_with_images += 1
        total_images += len(images)

# Display stats
col1, col2, col3 = st.columns(3)
with col1:
    st.markdown(f"""
    <div class="stats-box">
        <h3 style="margin:0; color:#8B4513;">📍 {len(places)}</h3>
        <p style="margin:0; color:#666;">Total Places</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="stats-box">
        <h3 style="margin:0; color:#8B4513;">✅ {places_with_images}</h3>
        <p style="margin:0; color:#666;">With Images</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class="stats-box">
        <h3 style="margin:0; color:#8B4513;">🖼️ {total_images}</h3>
        <p style="margin:0; color:#666;">Total Images</p>
    </div>
    """, unsafe_allow_html=True)

# Search and filter
st.sidebar.markdown("---")
search_term = st.sidebar.text_input("🔍 Search places:", "")
show_only_with_images = st.sidebar.checkbox("Show only places with images", value=False)

# Filter places
filtered_places = places.copy()

if search_term:
    filtered_places = [p for p in filtered_places if search_term.lower() in p.lower()]

if show_only_with_images:
    filtered_places = [p for p in filtered_places if get_local_images(selected_city, p, images_dir)]

st.sidebar.markdown(f"**Showing {len(filtered_places)} of {len(places)} places**")

# Display places
if not filtered_places:
    st.warning("No places match your filters.")
else:
    # Split into pages if too many
    tabs_per_page = 10
    num_pages = (len(filtered_places) + tabs_per_page - 1) // tabs_per_page
    
    if num_pages > 1:
        page = st.selectbox(
            "Page:",
            range(1, num_pages + 1),
            format_func=lambda x: f"Places {(x-1)*tabs_per_page + 1}-{min(x*tabs_per_page, len(filtered_places))}"
        )
        start_idx = (page - 1) * tabs_per_page
        end_idx = min(start_idx + tabs_per_page, len(filtered_places))
        current_places = filtered_places[start_idx:end_idx]
    else:
        current_places = filtered_places
    
    # Create tabs
    tabs = st.tabs([f"{i+1}. {place[:30]}..." if len(place) > 30 else f"{i+1}. {place}" 
                    for i, place in enumerate(current_places)])
    
    for idx, tab in enumerate(tabs):
        place_name = current_places[idx]
        
        with tab:
            st.markdown(f'<div class="place-info">', unsafe_allow_html=True)
            st.header(f"📍 {place_name}")
            
            st.markdown(f"""
            <p style='font-size: 16px; color: #555;'>
            {place_name} in {selected_city}, Japan. Known for its beauty and cultural significance.
            </p>
            """, unsafe_allow_html=True)
            
            # Display images
            st.subheader("🖼️ Gallery")
            
            image_paths = get_local_images(selected_city, place_name, images_dir)
            
            if image_paths:
                st.markdown(f"*{len(image_paths)} images available*")
                
                # Grid layout (3 columns)
                num_images = len(image_paths)
                rows = (num_images + 2) // 3
                
                for row in range(rows):
                    cols = st.columns(3)
                    for col_idx in range(3):
                        img_idx = row * 3 + col_idx
                        if img_idx < num_images:
                            with cols[col_idx]:
                                img = load_image(image_paths[img_idx])
                                if img:
                                    st.image(img, caption=f"{place_name} - View {img_idx + 1}", 
                                           use_container_width=True)
            else:
                st.warning(f"""
                ⚠️ **No images available for {place_name}**
                
                Run the download script:
                ```
                python download_multicity.py
                ```
                """)
            
            st.markdown('</div>', unsafe_allow_html=True)
            
            # Additional info
            with st.expander("ℹ️ More Information"):
                st.markdown(f"""
                **About {place_name}:**
                - 🏙️ City: {selected_city}
                - 📍 Location: Japan
                - 🖼️ Images available: {len(image_paths)}
                
                *Add more details by editing the app or using external data sources.*
                """)

# Footer
st.markdown("---")
st.markdown(f"""
    <div style='text-align: center; color: #666; padding: 20px;'>
        <p>🗾 Japan Places Guide - {len(cities)} Cities Available</p>
        <p style='font-size: 12px;'>
            To add more cities: Create <code>resources/CityName.txt</code> with place names (one per line)
        </p>
    </div>
    """, unsafe_allow_html=True)
