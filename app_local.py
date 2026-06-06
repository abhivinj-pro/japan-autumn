"""
Streamlit app to display Kyoto places using locally downloaded images.
"""

import streamlit as st
from PIL import Image
import os
from pathlib import Path
import re

# Page configuration
st.set_page_config(page_title="Kyoto Places Guide", layout="wide", page_icon="🏯")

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
    """Convert place name to valid folder name (same as download script)."""
    sanitized = re.sub(r'[<>:"/\\|?*]', '', name)
    sanitized = sanitized.replace(' - ', '_').replace(', ', '_').replace(' ', '_')
    return sanitized

def get_local_images(place_name, images_dir='images'):
    """Get local image paths for a place."""
    folder_name = sanitize_folder_name(place_name)
    place_folder = os.path.join(images_dir, folder_name)
    
    if not os.path.exists(place_folder):
        return []
    
    # Get all image files
    image_extensions = ('.jpg', '.jpeg', '.png', '.webp')
    image_files = []
    
    try:
        for file in sorted(os.listdir(place_folder)):
            if file.lower().endswith(image_extensions):
                image_files.append(os.path.join(place_folder, file))
    except Exception as e:
        print(f"Error reading folder {place_folder}: {e}")
        return []
    
    return image_files

def load_image(image_path):
    """Load an image safely."""
    try:
        return Image.open(image_path)
    except Exception as e:
        print(f"Error loading image {image_path}: {e}")
        return None

# Custom CSS
st.markdown("""
    <style>
    .main {
        background-color: #f5f5f5;
    }
    .stTabs [data-baseweb="tab-list"] {
        gap: 2px;
        overflow-x: auto;
    }
    .stTabs [data-baseweb="tab"] {
        padding: 10px 20px;
        white-space: nowrap;
    }
    h1 {
        color: #8B4513;
        text-align: center;
        padding: 20px;
    }
    h2 {
        color: #A0522D;
    }
    .place-info {
        background-color: white;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        margin-bottom: 20px;
    }
    .stats-box {
        background-color: #e8f4f8;
        padding: 15px;
        border-radius: 8px;
        border-left: 4px solid #8B4513;
        margin: 10px 0;
    }
    </style>
    """, unsafe_allow_html=True)

# Title
st.markdown("# 🏯 Kyoto Places Guide")
st.markdown("### Explore the Beautiful Locations of Kyoto, Japan")

# Check if images directory exists
images_dir = 'images'
if not os.path.exists(images_dir):
    st.error(f"""
    ❌ **Images directory not found!**
    
    Please run the image download script first:
    ```
    python download_images.py
    ```
    """)
    st.stop()

# Count available images
total_images = 0
places_with_images = 0
for place in PLACES:
    images = get_local_images(place, images_dir)
    if images:
        places_with_images += 1
        total_images += len(images)

# Display stats
col1, col2, col3 = st.columns(3)
with col1:
    st.markdown(f"""
    <div class="stats-box">
        <h3 style="margin:0; color:#8B4513;">📍 {len(PLACES)}</h3>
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

# Sidebar for navigation
st.sidebar.title("Navigation")
st.sidebar.markdown("Select a place from the tabs above or use the quick links below:")

# Create search/filter
search_term = st.sidebar.text_input("🔍 Search places:", "")

# Filter options
show_only_with_images = st.sidebar.checkbox("Show only places with images", value=False)

# Filter places based on search and options
filtered_places = PLACES.copy()

if search_term:
    filtered_places = [p for p in filtered_places if search_term.lower() in p.lower()]

if show_only_with_images:
    filtered_places = [p for p in filtered_places if get_local_images(p, images_dir)]

st.sidebar.markdown(f"**Showing {len(filtered_places)} of {len(PLACES)} places**")

# Create tabs for each place (limit to filtered places)
if filtered_places:
    # Split into chunks for better tab management (max 10 tabs at a time)
    tabs_per_group = 10
    num_groups = (len(filtered_places) + tabs_per_group - 1) // tabs_per_group
    
    if num_groups > 1:
        st.info(f"📍 Found {len(filtered_places)} places. Use the page selector below to navigate.")
        page = st.selectbox("Select page:", range(1, num_groups + 1), 
                          format_func=lambda x: f"Places {(x-1)*tabs_per_group + 1}-{min(x*tabs_per_group, len(filtered_places))}")
        start_idx = (page - 1) * tabs_per_group
        end_idx = min(start_idx + tabs_per_group, len(filtered_places))
        current_places = filtered_places[start_idx:end_idx]
    else:
        current_places = filtered_places
    
    tabs = st.tabs([f"{i+1}. {place[:30]}..." if len(place) > 30 else f"{i+1}. {place}" 
                    for i, place in enumerate(current_places)])
    
    for idx, tab in enumerate(tabs):
        place_name = current_places[idx]
        
        with tab:
            st.markdown(f'<div class="place-info">', unsafe_allow_html=True)
            st.header(f"📍 {place_name}")
            
            st.markdown(f"""
            <p style='font-size: 16px; color: #555;'>
            {place_name} is one of the beautiful locations in Kyoto, Japan. 
            Known for its historical significance and natural beauty, it attracts visitors from around the world.
            </p>
            """, unsafe_allow_html=True)
            
            # Get local images
            image_paths = get_local_images(place_name, images_dir)
            
            if image_paths:
                st.subheader(f"🖼️ Gallery ({len(image_paths)} images)")
                
                # Display images in a grid (3 columns)
                num_images = len(image_paths)
                rows = (num_images + 2) // 3  # Calculate number of rows needed
                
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
                                    st.warning(f"⚠️ Failed to load image {img_idx + 1}")
            else:
                st.warning(f"""
                ⚠️ **No images available for {place_name}**
                
                Run the download script to fetch images:
                ```
                python download_images.py
                ```
                """)
            
            st.markdown('</div>', unsafe_allow_html=True)
            
            # Additional information section
            with st.expander("ℹ️ More Information"):
                st.markdown(f"""
                **About {place_name}:**
                - 📍 Location: Kyoto, Japan
                - 🏛️ Type: Historical/Cultural Site
                - 🌸 Best time to visit: Spring (Cherry Blossoms) and Autumn (Fall Colors)
                - 🖼️ Images available: {len(image_paths)}
                
                *Note: This is a prototype application showcasing Kyoto's beautiful places.*
                """)
            
            # Download info
            if image_paths:
                with st.expander("📥 Image Information"):
                    folder_name = sanitize_folder_name(place_name)
                    st.markdown(f"""
                    **Image Details:**
                    - Folder: `images/{folder_name}/`
                    - Total images: {len(image_paths)}
                    - Image files:
                    """)
                    for img_path in image_paths:
                        file_name = os.path.basename(img_path)
                        file_size = os.path.getsize(img_path) / 1024  # KB
                        st.text(f"  • {file_name} ({file_size:.1f} KB)")
else:
    st.warning("No places found matching your search criteria.")

# Footer
st.markdown("---")
st.markdown("""
    <div style='text-align: center; color: #666; padding: 20px;'>
        <p>🌸 Kyoto Places Guide - Showcasing Local Images 🌸</p>
        <p style='font-size: 12px;'>Images downloaded from Bing Image Search</p>
    </div>
    """, unsafe_allow_html=True)

# Sidebar footer with instructions
st.sidebar.markdown("---")
st.sidebar.markdown("""
### 📝 Instructions

**To download images:**
```bash
python download_images.py
```

**To run this app:**
```bash
streamlit run app_local.py
```

**Features:**
- ✅ Local image storage
- ✅ Fast loading
- ✅ No internet required
- ✅ 6 images per place
""")
