
import os
import shutil
import random
import yaml
from pathlib import Path
from tqdm import tqdm

def get_image_label_pairs(src_dir):
    """Find valid image-label pairs in directory"""
    pairs = []
    src_path = Path(src_dir)
    
    # Supported image extensions
    img_exts = {'.jpg', '.jpeg', '.png'}
    
    for item in src_path.iterdir():
        if item.suffix.lower() in img_exts:
            # Check for corresponding text file with same base name
            txt_file = item.with_suffix('.txt')
            if txt_file.exists():
                pairs.append((item, txt_file))
    
    return pairs

def copy_pairs(pairs, dst_img_dir, dst_lbl_dir):
    """Copy image and label files to destination"""
    dst_img_dir.mkdir(parents=True, exist_ok=True)
    dst_lbl_dir.mkdir(parents=True, exist_ok=True)
    
    for img_path, txt_path in tqdm(pairs, desc=f"Copying to {dst_img_dir.name}"):
        shutil.copy2(img_path, dst_img_dir / img_path.name)
        shutil.copy2(txt_path, dst_lbl_dir / txt_path.name)

def main():
    base_dir = Path(__file__).parent.parent
    raw_dataset_dir = base_dir / 'dataset' / 'raw' / 'trash_ICRA19' / 'dataset'
    output_dir = base_dir / 'dataset' / 'yolo_format'
    
    if output_dir.exists():
        print(f"Removing existing output directory: {output_dir}")
        shutil.rmtree(output_dir)
    
    # Define splits
    # Original train + val -> New Train (80%) + Val (20%)
    # Original test -> Test
    
    train_src = raw_dataset_dir / 'train'
    val_src = raw_dataset_dir / 'val' # Start with this, will merge with train
    test_src = raw_dataset_dir / 'test'
    
    print("Scanning source directories...")
    train_pairs = get_image_label_pairs(train_src)
    val_pairs = get_image_label_pairs(val_src) # These are very few
    test_pairs = get_image_label_pairs(test_src)
    
    # Merge train and existing val for re-splitting
    all_train_val = train_pairs + val_pairs
    
    # Shuffle and split
    random.seed(42)
    random.shuffle(all_train_val)
    
    split_idx = int(len(all_train_val) * 0.8)
    new_train_pairs = all_train_val[:split_idx]
    new_val_pairs = all_train_val[split_idx:]
    
    print(f"Found {len(all_train_val)} training/validation pairs.")
    print(f"  - New Train: {len(new_train_pairs)}")
    print(f"  - New Val:   {len(new_val_pairs)}")
    print(f"Found {len(test_pairs)} test pairs.")
    
    # Copy files
    copy_pairs(new_train_pairs, output_dir / 'images' / 'train', output_dir / 'labels' / 'train')
    copy_pairs(new_val_pairs, output_dir / 'images' / 'val', output_dir / 'labels' / 'val')
    copy_pairs(test_pairs, output_dir / 'images' / 'test', output_dir / 'labels' / 'test')
    
    # Create data.yaml
    # Classes based on yolo.names: plastic, bio, rov
    data_yaml = {
        'path': str(output_dir.absolute()),
        'train': 'images/train',
        'val': 'images/val',
        'test': 'images/test',
        'nc': 3,
        'names': ['plastic', 'bio', 'rov']
    }
    
    with open(output_dir / 'data.yaml', 'w') as f:
        yaml.dump(data_yaml, f, sort_keys=False)
        
    print(f"\nCreated data.yaml at {output_dir / 'data.yaml'}")
    print("Done!")

if __name__ == "__main__":
    main()
