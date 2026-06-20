
import zipfile
from pathlib import Path
from tqdm import tqdm

def extract_zip(zip_path, extract_to):
    """Extract zip file with progress bar"""
    with zipfile.ZipFile(zip_path, 'r') as zip_ref:
        members = zip_ref.namelist()
        for member in tqdm(members, desc="Extracting"):
            zip_ref.extract(member, extract_to)

def main():
    dataset_dir = Path(__file__).parent.parent / 'dataset'
    dataset_zip = dataset_dir / 'trash_icra19.zip'
    raw_dir = dataset_dir / 'raw'
    raw_dir.mkdir(exist_ok=True)
    
    print("=" * 60)
    print("Trash-ICRA19 Dataset Extraction")
    print("=" * 60)
    
    if not dataset_zip.exists():
        print(f"✗ Dataset not found at {dataset_zip}")
        print("Please run: python scripts/download_new_dataset.py")
        return
    
    print(f"Source: {dataset_zip}")
    print(f"Destination: {raw_dir}")
    print("=" * 60)
    
    print("\nExtracting dataset...")
    try:
        extract_zip(dataset_zip, raw_dir)
        print(f"\n✓ Extraction complete!")
        
        # List extracted contents
        print("\nExtracted structure:")
        for item in sorted(raw_dir.iterdir()):
             print(f"  - {item.name}")
        
    except Exception as e:
        print(f"\n✗ Extraction failed: {e}")

if __name__ == "__main__":
    main()

