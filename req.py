import os
import requests
from urllib.parse import urlparse
import uuid

def fetch_image():
    # Prompt user for the image URL
    url = input("Enter the URL of the image: ").strip()

    # Directory for saving images
    save_dir = "Fetched_Images"
    os.makedirs(save_dir, exist_ok=True)

    try:
        # Try fetching the image
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Raise HTTPError for bad status codes

        # Extract filename from URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        # If no filename in URL, generate one
        if not filename:
            filename = f"image_{uuid.uuid4().hex}.jpg"

        # Full save path
        filepath = os.path.join(save_dir, filename)

        # Save image in binary mode
        with open(filepath, "wb") as f:
            f.write(response.content)

        print(f"✅ Image successfully downloaded and saved as: {filepath}")

    except requests.exceptions.MissingSchema:
        print("❌ Invalid URL. Please include http:// or https://")
    except requests.exceptions.ConnectionError:
        print("❌ Connection failed. Please check your internet or the URL.")
    except requests.exceptions.Timeout:
        print("❌ The request timed out. Try again later.")
    except requests.exceptions.HTTPError as e:
        print(f"❌ HTTP Error: {e}")
    except Exception as e:
        print(f"❌ An unexpected error occurred: {e}")

if __name__ == "__main__":
    fetch_image()
