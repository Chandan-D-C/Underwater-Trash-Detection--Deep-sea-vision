
import os
import requests
from pathlib import Path
from tqdm import tqdm

def download_file(url, filename):
    """Download file with progress bar"""
    response = requests.get(url, stream=True)
    total_size = int(response.headers.get('content-length', 0))
    block_size = 1024 # 1 Kibibyte
    
    print(f"Downloading {filename}...")
    print(f"Size: {total_size / (1024*1024):.2f} MB")
    
    t = tqdm(total=total_size, unit='iB', unit_scale=True)
    with open(filename, 'wb') as file:
        for data in response.iter_content(block_size):
            t.update(len(data))
            file.write(data)
    t.close()
    
    if total_size != 0 and t.n != total_size:
        print("ERROR, something went wrong")
    else:
        print(f"\nDownload complete: {filename}")

def main():
    # Setup paths
    base_dir = Path(__file__).parent.parent
    dataset_dir = base_dir / 'dataset'
    dataset_dir.mkdir(exist_ok=True)
    
    zip_path = dataset_dir / 'trash_icra19.zip'
    
    # URL for Trash-ICRA19 dataset
    url = "https://conservancy.umn.edu/bitstreams/0239b06a-512e-49c3-80aa-ba33371e11de/download"
    
    if zip_path.exists():
        print(f"File already exists: {zip_path}")
        # Optional: Check size or verify? For now assume if it's there it's good or let user delete
        return
        
    try:
        download_file(url, zip_path)
    except Exception as e:
        print(f"Error downloading: {e}")

if __name__ == "__main__":
    main()
