"""
Setup Environment for Underwater Trash Detection
Verifies GPU, CUDA, and installs dependencies
"""

import subprocess
import sys
from pathlib import Path

def run_command(cmd):
    """Run command and return output"""
    try:
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
        return result.returncode == 0, result.stdout + result.stderr
    except Exception as e:
        return False, str(e)

def check_gpu():
    """Check if NVIDIA GPU is available"""
    print("\n" + "=" * 60)
    print("GPU CHECK")
    print("=" * 60)
    
    success, output = run_command("nvidia-smi")
    if success:
        print("✓ NVIDIA GPU detected")
        print(output[:500])  # Show first 500 chars
        return True
    else:
        print("✗ NVIDIA GPU not detected or drivers not installed")
        print("Please install NVIDIA drivers for RTX 4050")
        return False

def check_cuda():
    """Check CUDA availability in Python"""
    print("\n" + "=" * 60)
    print("CUDA CHECK")
    print("=" * 60)
    
    try:
        import torch
        if torch.cuda.is_available():
            print(f"✓ CUDA available: {torch.cuda.get_device_name(0)}")
            print(f"✓ CUDA version: {torch.version.cuda}")
            print(f"✓ PyTorch version: {torch.__version__}")
            print(f"✓ Number of GPUs: {torch.cuda.device_count()}")
            return True
        else:
            print("✗ CUDA not available in PyTorch")
            print("Please install PyTorch with CUDA support:")
            print("pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118")
            return False
    except ImportError:
        print("✗ PyTorch not installed")
        return False

def install_dependencies():
    """Install required packages"""
    print("\n" + "=" * 60)
    print("INSTALLING DEPENDENCIES")
    print("=" * 60)
    
    requirements_file = Path(__file__).parent.parent / 'requirements.txt'
    
    if not requirements_file.exists():
        print(f"✗ requirements.txt not found at {requirements_file}")
        return False
    
    print("Installing PyTorch with CUDA support...")
    cmd = "pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118"
    success, output = run_command(cmd)
    
    if not success:
        print("✗ Failed to install PyTorch")
        return False
    
    print("\nInstalling other dependencies...")
    cmd = f"pip install -r {requirements_file}"
    success, output = run_command(cmd)
    
    if success:
        print("✓ All dependencies installed successfully")
        return True
    else:
        print("✗ Failed to install some dependencies")
        print(output)
        return False

def main():
    print("=" * 60)
    print("UNDERWATER TRASH DETECTION - ENVIRONMENT SETUP")
    print("=" * 60)
    
    # Check GPU
    gpu_ok = check_gpu()
    
    # Install dependencies
    print("\nDo you want to install/update dependencies? (y/n): ", end="")
    response = input()
    
    if response.lower() == 'y':
        deps_ok = install_dependencies()
    else:
        deps_ok = True
    
    # Check CUDA after installation
    cuda_ok = check_cuda()
    
    # Summary
    print("\n" + "=" * 60)
    print("SETUP SUMMARY")
    print("=" * 60)
    print(f"GPU Detection: {'✓' if gpu_ok else '✗'}")
    print(f"CUDA Support: {'✓' if cuda_ok else '✗'}")
    print(f"Dependencies: {'✓' if deps_ok else '✗'}")
    
    if gpu_ok and cuda_ok:
        print("\n✓ Environment ready for training!")
        print("\nNext steps:")
        print("1. Download dataset: python scripts/download_dataset.py")
        print("2. Extract dataset: python scripts/extract_dataset.py")
        print("3. Prepare data: python scripts/prepare_data.py")
        print("4. Train model: python scripts/train.py")
    else:
        print("\n✗ Environment setup incomplete. Please fix the issues above.")

if __name__ == "__main__":
    main()
