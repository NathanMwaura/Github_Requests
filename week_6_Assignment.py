#!/usr/bin/env python3
"""
Ubuntu-Inspired Image Fetcher
"I am because we are" - Ubuntu Philosophy

This script embodies the Ubuntu philosophy by:
- Connecting respectfully to the global web community
- Handling shared resources with care
- Organizing downloads for community benefit
- Gracefully handling errors without disruption
"""

import os
import requests
from urllib.parse import urlparse, unquote
from pathlib import Path
import time
import mimetypes

def create_directory():
    """Create the Fetched_Images directory if it doesn't exist."""
    directory = Path("Fetched_Images")
    directory.mkdir(exist_ok=True)
    return directory

def extract_filename_from_url(url):
    """
    Extract filename from URL or generate one if not available.
    Respects the original naming while ensuring compatibility.
    """
    parsed_url = urlparse(url)
    filename = unquote(os.path.basename(parsed_url.path))
    
    # If no filename in URL, generate one based on timestamp
    if not filename or '.' not in filename:
        timestamp = int(time.time())
        filename = f"image_{timestamp}.jpg"  # Default to jpg
    
    # Ensure filename is safe for filesystem
    filename = "".join(c for c in filename if c.isalnum() or c in "._-")
    
    return filename

def get_file_extension_from_headers(response):
    """
    Determine file extension from Content-Type header.
    Respects the server's indication of file type.
    """
    content_type = response.headers.get('content-type', '').lower()
    
    if 'jpeg' in content_type or 'jpg' in content_type:
        return '.jpg'
    elif 'png' in content_type:
        return '.png'
    elif 'gif' in content_type:
        return '.gif'
    elif 'webp' in content_type:
        return '.webp'
    elif 'bmp' in content_type:
        return '.bmp'
    else:
        return '.jpg'  # Default fallback

def fetch_image(url, directory):
    """
    Fetch image from URL with Ubuntu principles:
    - Respect server resources with proper headers
    - Handle errors gracefully
    - Provide clear communication
    """
    try:
        print(f"🌐 Connecting to the web community at: {url}")
        
        # Respectful headers - identify ourselves properly
        headers = {
            'User-Agent': 'Ubuntu-Image-Fetcher/1.0 (Respectful Community Tool)',
            'Accept': 'image/*',
        }
        
        # Make request with timeout to respect server resources
        response = requests.get(url, headers=headers, timeout=30, stream=True)
        response.raise_for_status()  # Raise exception for HTTP errors
        
        # Verify we received image content
        content_type = response.headers.get('content-type', '').lower()
        if not content_type.startswith('image/'):
            print(f"⚠️  Warning: Content may not be an image (type: {content_type})")
            proceed = input("Continue anyway? (y/n): ").lower().strip()
            if proceed != 'y':
                print("📋 Respecting your choice. Fetch cancelled.")
                return False
        
        # Extract and prepare filename
        filename = extract_filename_from_url(url)
        
        # Ensure proper file extension based on content type
        if '.' not in filename or not any(filename.lower().endswith(ext) 
                                        for ext in ['.jpg', '.jpeg', '.png', '.gif', '.webp', '.bmp']):
            extension = get_file_extension_from_headers(response)
            filename = filename.split('.')[0] + extension
        
        filepath = directory / filename
        
        # Handle filename conflicts gracefully
        counter = 1
        original_filepath = filepath
        while filepath.exists():
            name_part = original_filepath.stem
            extension_part = original_filepath.suffix
            filepath = directory / f"{name_part}_{counter}{extension_part}"
            counter += 1
        
        # Download and save the image
        print(f"📥 Downloading image...")
        with open(filepath, 'wb') as file:
            for chunk in response.iter_content(chunk_size=8192):
                if chunk:  # Filter out keep-alive chunks
                    file.write(chunk)
        
        # Success message with Ubuntu spirit
        file_size = filepath.stat().st_size
        print(f"✅ Image successfully saved to: {filepath}")
        print(f"📊 File size: {file_size:,} bytes")
        print(f"🤝 Thank you for practicing Ubuntu - sharing and community!")
        
        return True
        
    except requests.exceptions.Timeout:
        print("⏰ Connection timed out. The server may be busy - let's respect their resources.")
        return False
        
    except requests.exceptions.ConnectionError:
        print("🌐 Could not connect to the server. The community link may be temporarily unavailable.")
        return False
        
    except requests.exceptions.HTTPError as e:
        status_code = e.response.status_code
        if status_code == 404:
            print("🔍 Image not found (404). The resource may have been moved or removed.")
        elif status_code == 403:
            print("🚫 Access forbidden (403). Respecting the server's boundaries.")
        elif status_code == 429:
            print("⏸️  Rate limited (429). Taking a respectful pause as requested by the server.")
        else:
            print(f"📡 HTTP Error {status_code}: {e}")
        return False
        
    except requests.exceptions.RequestException as e:
        print(f"🌐 Network error occurred: {e}")
        return False
        
    except OSError as e:
        print(f"💾 File system error: {e}")
        return False
        
    except Exception as e:
        print(f"🤔 Unexpected error (let's learn from this): {e}")
        return False

def main():
    """
    Main function embodying Ubuntu principles:
    "I am because we are" - We connect, share, and grow together
    """
    print("🌍 Ubuntu Image Fetcher")
    print("=" * 50)
    print("💭 'I am because we are' - Ubuntu Philosophy")
    print("🤝 Connecting respectfully to our global community")
    print("")
    
    # Create directory for our community collection
    try:
        directory = create_directory()
        print(f"📁 Community collection ready at: {directory.absolute()}")
    except Exception as e:
        print(f"📁 Could not create directory: {e}")
        return
    
    while True:
        print("\n" + "-" * 50)
        url = input("🌐 Enter image URL (or 'quit' to exit): ").strip()
        
        if url.lower() in ['quit', 'exit', 'q']:
            print("🙏 Thank you for practicing Ubuntu - sharing and community!")
            print("🌟 May your images bring joy and connection!")
            break
        
        if not url:
            print("📝 Please enter a valid URL")
            continue
        
        # Basic URL validation
        if not (url.startswith('http://') or url.startswith('https://')):
            print("🔗 Please include http:// or https:// in your URL")
            continue
        
        print("")  # Space for cleaner output
        success = fetch_image(url, directory)
        
        if success:
            print("🎉 Ready for the next community connection!")
        else:
            print("💪 No worries - Ubuntu teaches us resilience. Let's try another!")

if __name__ == "__main__":
    main()
