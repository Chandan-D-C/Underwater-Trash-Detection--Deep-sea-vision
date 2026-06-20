"""
Train YOLOv8 Model on TrashCan Dataset
STORAGE OPTIMIZED VERSION - Minimal disk usage
Optimized for NVIDIA RTX 4050 GPU with limited storage
"""

from ultralytics import YOLO
from pathlib import Path
import torch
import shutil

def check_storage():
    """Check available storage space"""
    import shutil
    total, used, free = shutil.disk_usage("C:\\")
    free_gb = free / (1024**3)
    print(f"✓ Free storage: {free_gb:.2f} GB")
    
    if free_gb < 10:
        print("⚠️  WARNING: Less than 10 GB free space!")
        print("Training may fail if disk fills up.")
        response = input("Continue anyway? (y/n): ")
        return response.lower() == 'y'
    return True

def check_gpu():
    """Verify GPU availability"""
    if torch.cuda.is_available():
        print(f"✓ GPU: {torch.cuda.get_device_name(0)}")
        print(f"✓ CUDA Version: {torch.version.cuda}")
        print(f"✓ Available VRAM: {torch.cuda.get_device_properties(0).total_memory / 1024**3:.2f} GB")
        return True
    else:
        print("✗ No GPU detected! Training will be very slow on CPU.")
        response = input("Continue anyway? (y/n): ")
        return response.lower() == 'y'

def cleanup_old_runs():
    """Clean up old training runs to save space"""
    models_dir = Path(__file__).parent.parent / 'models' / 'underwater_trash_detection'
    
    if models_dir.exists():
        print(f"\n⚠️  Found existing training runs in: {models_dir}")
        response = input("Delete old runs to save space? (y/n): ")
        if response.lower() == 'y':
            shutil.rmtree(models_dir)
            print("✓ Old runs deleted")

def train_model():
    """Train YOLOv8 model with storage optimizations"""
    
    print("=" * 60)
    print("UNDERWATER TRASH DETECTION - STORAGE OPTIMIZED TRAINING")
    print("=" * 60)
    
    # Check storage
    if not check_storage():
        return
    
    # Check GPU
    if not check_gpu():
        return
    
    # Cleanup old runs
    cleanup_old_runs()
    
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
    
    # Training parameters optimized for RTX 4050 + STORAGE CONSTRAINTS
    print("\n" + "=" * 60)
    print("STORAGE OPTIMIZATION SETTINGS:")
    print("=" * 60)
    print("  ✓ Cache: DISABLED (saves RAM & disk)")
    print("  ✓ Checkpoints: Only best & last (not every 10 epochs)")
    print("  ✓ Plots: Minimal (saves disk space)")
    print("  ✓ Save period: -1 (no intermediate saves)")
    print("=" * 60)
    
    print("\nTraining Configuration:")
    print("  Model: YOLOv8m (medium)")
    print("  Image size: 640x640")
    print("  Batch size: 8")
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
    
    # Train the model with STORAGE OPTIMIZATIONS
    results = model.train(
        data=str(data_yaml),
        epochs=100,
        imgsz=640,
        batch=8,  # Reduced for RTX 4050 Laptop GPU
        device=0,  # Use first GPU
        workers=8,
        patience=20,  # Early stopping patience
        
        # STORAGE OPTIMIZATIONS
        save=True,
        save_period=-1,  # Don't save intermediate checkpoints (saves ~5-10 GB)
        cache=False,  # Don't cache images (saves RAM & disk)
        plots=False,  # Disable plots to save disk space
        
        # Performance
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
    
    # Check final storage
    total, used, free = shutil.disk_usage("C:\\")
    free_gb = free / (1024**3)
    print(f"\n✓ Remaining free storage: {free_gb:.2f} GB")
    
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
