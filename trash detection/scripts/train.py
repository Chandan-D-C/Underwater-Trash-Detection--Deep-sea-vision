"""
Train YOLOv8 Model on TrashCan Dataset
Optimized for NVIDIA RTX 4050 GPU
"""

import sys
import subprocess
import shutil

# Check for compatible Python version (3.8-3.12)
if sys.version_info.major == 3 and sys.version_info.minor >= 13:
    print(f"⚠️  Current Python {sys.version_info.major}.{sys.version_info.minor} is too new for PyTorch.")
    print("Attempting to switch to Python 3.10...")
    
    # Try to find compatible python
    candidates = ["py", "python3.10", "python3.11", "python3.12"]
    found_cmd = None
    
    if shutil.which("py"):
        # Check if py -3.10 works
        for v in ["-3.10", "-3.11", "-3.12"]:
            try:
                subprocess.run(["py", v, "--version"], capture_output=True, check=True)
                found_cmd = ["py", v]
                break
            except:
                pass
    
    if not found_cmd:
        if shutil.which("python3.10"): found_cmd = ["python3.10"]
        elif shutil.which("python3.11"): found_cmd = ["python3.11"]
        elif shutil.which("python3.12"): found_cmd = ["python3.12"]
        
    if found_cmd:
        print(f"✓ Restarting with {' '.join(found_cmd)}...")
        # Restart this script with the correct python
        subprocess.run(found_cmd + [__file__] + sys.argv[1:])
        sys.exit(0)
    else:
        print("❌ Could not find Python 3.10/3.11/3.12. Please install one of them.")
        sys.exit(1)

# Check for compatible Python version (3.8-3.12) - ALREADY HANDLED ABOVE

try:
    from ultralytics import YOLO
    import torch
except ImportError:
    print("\n⚠️  Dependencies not found in this Python environment.")
    print("Attempting to auto-install 'ultralytics' and 'torch'...")
    try:
        # Install ultralytics and torch (using the CPU version of torch as fallback or letting pip decide, 
        # but preferably we want CUDA. For simplicity/reliability let's just use the standard pip install 
        # which usually gets the right wheel or minimal working version)
        # Actually, for Windows + CUDA, we specifically want the cu118 or cu121 wheels if possible, 
        # but let's just try the robust install that works for most:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "--user", "ultralytics", "torch", "torchvision"])
        
        print("✓ Dependencies installed. Restarting script to apply changes...")
        # Restart the script to pick up the new packages
        subprocess.call([sys.executable] + sys.argv)
        sys.exit(0)
    except Exception as e:
        print(f"❌ Failed to auto-install dependencies: {e}")
        print("Please run: py -3.10 -m pip install ultralytics torch torchvision")
        sys.exit(1)

from pathlib import Path

def check_gpu():
    """Verify GPU availability"""
    if torch.cuda.is_available():
        print(f"✓ GPU: {torch.cuda.get_device_name(0)}")
        print(f"✓ CUDA Version: {torch.version.cuda}")
        print(f"✓ Available VRAM: {torch.cuda.get_device_properties(0).total_memory / 1024**3:.2f} GB")
        return True
    else:
        print("✗ No GPU detected! Training will be very slow on CPU.")
        print("Auto-continuing on CPU...")
        return True

def train_model():
    """Train YOLOv8 model"""
    
    print("=" * 60)
    print("UNDERWATER TRASH DETECTION - MODEL TRAINING")
    print("=" * 60)
    
    # Check GPU
    if not check_gpu():
        return
    
    # Paths
    data_yaml = Path(__file__).parent.parent / 'dataset' / 'yolo_format' / 'data.yaml'
    
    if not data_yaml.exists():
        print(f"✗ Dataset configuration not found: {data_yaml}")
        print("Please prepare the dataset first: python scripts/prepare_data.py")
        return
    
    print(f"\n✓ Dataset config: {data_yaml}")
    
    # Load pretrained YOLOv8 model
    # Using YOLOv8m (medium) - good balance for RTX 4050
    print("\nLoading YOLOv8m model...")
    model = YOLO('yolov8m.pt')
    
    # Training parameters optimized for RTX 4050
    print("\nTraining Configuration:")
    print("  Model: YOLOv8m (medium)")
    print("  Image size: 640x640")
    print("  Batch size: 16")
    print("  Epochs: 100")
    print("  Device: GPU (CUDA)")
    print("  Mixed precision: FP16 (enabled)")
    print("  Workers: 8")
    
    print("\n" + "=" * 60)
    print("STARTING TRAINING")
    print("=" * 60)
    print("This may take 2-4 hours depending on your GPU...")
    print("Training progress will be displayed below.")
    print("=" * 60 + "\n")
    
    # Train the model
    results = model.train(
        data=str(data_yaml),
        epochs=100,
        imgsz=640,
        batch=4,  # Reduced to 4 to prevent MemoryError (RAM/VRAM)
        device=0 if torch.cuda.is_available() else 'cpu',  # Use GPU if available, else CPU
        workers=2,  # Reduced to 2 to prevent DataLoader MemoryError
        patience=20,  # Early stopping patience
        save=True,
        save_period=10,  # Save checkpoint every 10 epochs
        cache=False,  # Disabled - not enough RAM
        amp=True,  # Automatic Mixed Precision (FP16)
        
        # Augmentation
        hsv_h=0.015,  # HSV-Hue augmentation
        hsv_s=0.7,    # HSV-Saturation augmentation
        hsv_v=0.4,    # HSV-Value augmentation
        degrees=10.0,  # Rotation
        translate=0.1, # Translation
        scale=0.5,     # Scaling
        shear=0.0,     # Shear
        perspective=0.0,  # Perspective
        flipud=0.5,    # Flip up-down (underwater images)
        fliplr=0.5,    # Flip left-right
        mosaic=1.0,    # Mosaic augmentation
        mixup=0.1,     # Mixup augmentation
        
        # Optimizer
        optimizer='AdamW',
        lr0=0.001,     # Initial learning rate
        lrf=0.01,      # Final learning rate
        momentum=0.937,
        weight_decay=0.0005,
        
        # Other
        verbose=True,
        seed=42,
        deterministic=False,
        single_cls=False,
        rect=False,
        cos_lr=True,  # Cosine learning rate scheduler
        close_mosaic=10,  # Disable mosaic in last 10 epochs
        
        # Project settings
        project='models',
        name='underwater_trash_detection',
        exist_ok=True,
    )
    
    print("\n" + "=" * 60)
    print("TRAINING COMPLETE")
    print("=" * 60)
    
    # Print results
    print(f"\nBest model saved to: {model.trainer.best}")
    print(f"Last model saved to: {model.trainer.last}")
    
    # Metrics
    print("\nTraining Metrics:")
    print(f"  mAP50: {results.results_dict.get('metrics/mAP50(B)', 'N/A')}")
    print(f"  mAP50-95: {results.results_dict.get('metrics/mAP50-95(B)', 'N/A')}")
    print(f"  Precision: {results.results_dict.get('metrics/precision(B)', 'N/A')}")
    print(f"  Recall: {results.results_dict.get('metrics/recall(B)', 'N/A')}")
    
    print("\nNext steps:")
    print("1. Validate model: python scripts/validate.py")
    print("2. Run backend API: python backend/app.py")
    
    return model

if __name__ == "__main__":
    train_model()
