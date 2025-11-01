from google_images_download import google_images_download

def download_images():
    response = google_images_download.googleimagesdownload()
    
    arguments = {
        "keywords": "sunset, mountains",
        "limit": 20,
        "print_urls": True,
        "format": "jpg",
        "output_directory": "downloads"
    }
    
    try:
        paths = response.download(arguments)
        print(paths)
    except Exception as e:
        print(f"Error: {e}")

download_images()