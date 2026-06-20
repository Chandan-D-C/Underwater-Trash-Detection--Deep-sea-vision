"""
Download TrashCan 1.0 Dataset
This script downloads the underwater trash detection dataset from University of Minnesota
"""

import requests
import os
from pathlib import Path
from tqdm import tqdm

def download_file(url, destination):
    """Download file with progress bar"""
    response = requests.get(url, stream=True)
    total_size = int(response.headers.get('content-length', 0))
    
    with open(destination, 'wb') as file, tqdm(
        desc=destination.name,
        total=total_size,
        unit='iB',
        unit_scale=True,
        unit_divisor=1024,
    ) as progress_bar:
        for data in response.iter_content(chunk_size=1024):
            size = file.write(data)
            progress_bar.update(size)

def main():
    # Create dataset directory
    dataset_dir = Path(__file__).parent.parent / 'dataset'
    dataset_dir.mkdir(exist_ok=True)
    
    # Dataset URL
    dataset_url = "https://conservancy.umn.edu/bitstreams/fffa78cc-3abf-42b9-b019-bc15a953a8e9/download"
    dataset_zip = dataset_dir / "dataset.zip"
    
    print("=" * 60)
    print("TrashCan 1.0 Dataset Download")
    print("=" * 60)
    print(f"Dataset size: 527.41 MB")
    print(f"Images: 7,212 underwater trash images with annotations")
    print(f"Destination: {dataset_zip}")
    print("=" * 60)
    
    if dataset_zip.exists():
        print(f"\n✓ Dataset already exists at {dataset_zip}")
        response = input("Do you want to re-download? (y/n): ")
        if response.lower() != 'y':
            print("Skipping download.")
            return
    
    print("\nDownloading dataset...")
    try:
        download_file(dataset_url, dataset_zip)
        print(f"\n✓ Download complete: {dataset_zip}")
        print(f"✓ File size: {dataset_zip.stat().st_size / (1024*1024):.2f} MB")
        print("\nNext steps:")
        print("1. Extract the dataset: python scripts/extract_dataset.py")
        print("2. Prepare training data: python scripts/prepare_data.py")
    except Exception as e:
        print(f"\n✗ Download failed: {e}")
        print("\nAlternative: Download manually from:")
        print(dataset_url)

if __name__ == "__main__":
    main()
