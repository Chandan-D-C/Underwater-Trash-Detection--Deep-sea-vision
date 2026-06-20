"""
Automated Setup Script for Python 3.12
Run this after installing Python 3.12 to set up everything automatically
"""

import subprocess
import sys
import os
from pathlib import Path

def run_command(cmd, description):
    """Run a command and report status"""
    print(f"\n{'='*60}")
    print(f"STEP: {description}")
    print(f"{'='*60}")
    print(f"Running: {cmd}")
    
    try:
        result = subprocess.run(cmd, shell=True, check=True, capture_output=False, text=True)
        print(f"✓ {description} completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ {description} failed")
        return False

def main():
    print("="*60)
    print("PYTHON 3.12 SETUP - AUTOMATED INSTALLATION")
    print("="*60)
    
    # Check Python version
    version = sys.version_info
    print(f"\nCurrent Python version: {version.major}.{version.minor}.{version.micro}")
    
    if version.major != 3 or version.minor != 12:
        print("\n⚠️  WARNING: This script should be run with Python 3.12")
        print(f"You are running Python {version.major}.{version.minor}")
        print("\nPlease run this script with Python 3.12:")
        print("  py -3.12 scripts/setup_python312.py")
        print("\nOr activate the Python 3.12 virtual environment first:")
        print("  .\\venv312\\Scripts\\Activate.ps1")
        return
    
    print("✓ Python 3.12 detected!")
    
    base_dir = Path(__file__).parent.parent
    os.chdir(base_dir)
    
    print(f"\nWorking directory: {base_dir}")
    print("\nThis script will:")
    print("1. Install PyTorch with CUDA 11.8 support")
    print("2. Install all other dependencies")
    print("3. Verify GPU/CUDA availability")
    print("4. Prepare for training")
    
    input("\nPress ENTER to continue...")
    
    # Step 1: Install PyTorch with CUDA
    if not run_command(
        "pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118",
        "Install PyTorch with CUDA 11.8"
    ):
        print("\n⚠️  PyTorch installation failed. Trying alternative...")
        run_command(
            "pip install torch torchvision torchaudio",
            "Install PyTorch (default version)"
        )
    
    # Step 2: Install other requirements
    run_command(
        "pip install ultralytics opencv-python Flask Flask-CORS albumentations pyyaml python-dotenv gpustat tqdm requests Pillow pandas scikit-learn matplotlib seaborn",
        "Install other dependencies"
    )
    
    # Step 3: Verify CUDA
    print("\n" + "="*60)
    print("VERIFYING CUDA AVAILABILITY")
    print("="*60)
    
    try:
        import torch
        cuda_available = torch.cuda.is_available()
        
        if cuda_available:
            print(f"✓ CUDA is available!")
            print(f"✓ Device: {torch.cuda.get_device_name(0)}")
            print(f"✓ CUDA Version: {torch.version.cuda}")
            print(f"✓ PyTorch Version: {torch.__version__}")
            print(f"✓ Number of GPUs: {torch.cuda.device_count()}")
        else:
            print("✗ CUDA is NOT available")
            print("⚠️  Training will run on CPU (very slow)")
            print("\nPossible issues:")
            print("- NVIDIA drivers not installed")
            print("- CUDA toolkit not installed")
            print("- PyTorch CPU version installed instead of CUDA version")
    except ImportError:
        print("✗ PyTorch not installed correctly")
        return
    
    # Summary
    print("\n" + "="*60)
    print("SETUP COMPLETE!")
    print("="*60)
    
    if cuda_available:
        print("\n✓ Everything is ready for GPU training!")
        print("\nNext steps:")
        print("1. Start training: python scripts/train.py")
        print("2. Training will take 2-4 hours on your RTX 4050")
        print("3. Model will be saved to models/underwater_trash_detection/weights/best.pt")
        print("4. Then run backend: python backend/app.py")
    else:
        print("\n⚠️  CUDA not available - please check GPU setup")
        print("You can still train on CPU, but it will be very slow")

if __name__ == "__main__":
    main()
