"""
Complete Automation Script
Runs all setup steps automatically after dataset download
"""

import subprocess
import sys
from pathlib import Path
import time

def run_step(step_name, command, cwd=None):
    """Run a setup step"""
    print("\n" + "=" * 60)
    print(f"STEP: {step_name}")
    print("=" * 60)
    
    try:
        result = subprocess.run(
            command,
            shell=True,
            cwd=cwd,
            capture_output=False,
            text=True
        )
        
        if result.returncode == 0:
            print(f"✓ {step_name} completed successfully")
            return True
        else:
            print(f"✗ {step_name} failed with exit code {result.returncode}")
            return False
    except Exception as e:
        print(f"✗ {step_name} failed: {e}")
        return False

def main():
    base_dir = Path(__file__).parent.parent
    
    print("=" * 60)
    print("UNDERWATER TRASH DETECTION - AUTOMATED SETUP")
    print("=" * 60)
    print("\nThis script will:")
    print("1. Extract the dataset")
    print("2. Prepare data for YOLO training")
    print("3. Setup environment (install dependencies)")
    print("4. Train the model (2-4 hours)")
    print("5. Start the backend API")
    print("=" * 60)
    
    # Check if dataset is downloaded
    dataset_zip = base_dir / 'dataset' / 'dataset.zip'
    if not dataset_zip.exists():
        print("\n✗ Dataset not found!")
        print("Please wait for the download to complete first.")
        print("Current download command should be running in another terminal.")
        return
    
    print(f"\n✓ Dataset found: {dataset_zip}")
    print(f"  Size: {dataset_zip.stat().st_size / (1024*1024):.2f} MB")
    
    # Wait for user confirmation
    print("\nPress ENTER to start automated setup, or Ctrl+C to cancel...")
    input()
    
    # Step 1: Extract dataset
    if not run_step(
        "Extract Dataset",
        f"{sys.executable} scripts/extract_dataset.py",
        cwd=base_dir
    ):
        print("\n✗ Setup failed at extraction step")
        return
    
    # Step 2: Prepare data
    if not run_step(
        "Prepare Data for YOLO",
        f"{sys.executable} scripts/prepare_data.py",
        cwd=base_dir
    ):
        print("\n✗ Setup failed at data preparation step")
        return
    
    # Step 3: Setup environment
    print("\n" + "=" * 60)
    print("STEP: Setup Environment")
    print("=" * 60)
    print("Installing dependencies...")
    
    # Install PyTorch with CUDA
    if not run_step(
        "Install PyTorch with CUDA",
        "pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118",
        cwd=base_dir
    ):
        print("Warning: PyTorch installation had issues, but continuing...")
    
    # Install other requirements
    if not run_step(
        "Install Requirements",
        f"pip install -r requirements.txt",
        cwd=base_dir
    ):
        print("Warning: Some requirements installation had issues, but continuing...")
    
    # Step 4: Train model
    print("\n" + "=" * 60)
    print("STEP: Train Model")
    print("=" * 60)
    print("⚠️  This will take 2-4 hours on RTX 4050")
    print("The training will use your GPU and may make your system slower.")
    print("\nPress ENTER to start training, or Ctrl+C to skip...")
    input()
    
    if not run_step(
        "Train YOLOv8 Model",
        f"{sys.executable} scripts/train.py",
        cwd=base_dir
    ):
        print("\n✗ Training failed")
        return
    
    # Step 5: Start backend
    print("\n" + "=" * 60)
    print("SETUP COMPLETE!")
    print("=" * 60)
    print("\nTo start the backend API, run:")
    print(f"  {sys.executable} backend/app.py")
    print("\nOr press ENTER to start it now...")
    
    response = input()
    if response == "":
        run_step(
            "Start Backend API",
            f"{sys.executable} backend/app.py",
            cwd=base_dir
        )

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nSetup cancelled by user.")
        sys.exit(0)
