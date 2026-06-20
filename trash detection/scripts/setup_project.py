"""
Master Setup Script
Handles dataset download, extraction, and preparation.
STOPS before training.
Auto-switches to Python 3.10 if detected, to ensure compatibility.
"""

import sys
import subprocess
import shutil
from pathlib import Path

def get_python_command():
    """Get the best python command to use"""
    # Check current version
    major, minor = sys.version_info[:2]
    
    # If we are effectively on 3.14 (which is broken for ML), try to find 3.10 or 3.11 or 3.12
    if minor >= 13: # 3.13, 3.14, etc
        print(f"⚠️  Current Python version {major}.{minor} is experimental/beta and not supported for PyTorch.")
        
        # Try to find py launcher
        py_launcher = shutil.which("py")
        if py_launcher:
            # Check for 3.12, 3.11, 3.10 in order
            for v in ["3.12", "3.11", "3.10"]:
                try:
                    res = subprocess.run(["py", f"-{v}", "--version"], capture_output=True, text=True)
                    if res.returncode == 0:
                        print(f"✓ Found Python {v}, switching to it...")
                        return ["py", f"-{v}"]
                except:
                    pass
        
        # Fallback: check for 'python3.10' on path
        if shutil.which("python3.10"):
             return ["python3.10"]
             
        print("❌ Could not find compatible Python (3.10-3.12). Trying to proceed with current version (likely to fail)...")
    
    return [sys.executable]

def run_script(python_cmd, script_name, description):
    """Run a python script from the scripts directory"""
    print("\n" + "="*60)
    print(f"STEP: {description}")
    print("="*60)
    
    script_path = Path(__file__).parent / script_name
    if not script_path.exists():
        print(f"Error: Script not found: {script_path}")
        return False
        
    try:
        cmd = python_cmd + [str(script_path)]
        result = subprocess.run(cmd, check=True)
        print(f"✓ {description} completed successfully.")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ {description} failed (Exit code {e.returncode}).")
        return False
    except Exception as e:
        print(f"✗ {description} failed with error: {e}")
        return False

def install_requirements(python_cmd):
    """Install requirements"""
    print("\n" + "="*60)
    print("STEP: Installing Requirements")
    print("="*60)
    
    req_path = Path(__file__).parent.parent / 'requirements.txt'
    if not req_path.exists():
        print(f"Warning: requirements.txt not found at {req_path}")
        return True 
        
    try:
        # Upgrade pip
        print("Upgrading pip...")
        try:
             subprocess.run(python_cmd + ["-m", "pip", "install", "--user", "--upgrade", "pip", "setuptools", "wheel"], check=True)
        except:
             print("Warning: Failed to upgrade pip (might verify permissions), continuing...")

        print("Installing dependencies...")
        subprocess.run(python_cmd + ["-m", "pip", "install", "--user", "-r", str(req_path)], check=True)
        
        # Ensure ultralytics
        subprocess.run(python_cmd + ["-m", "pip", "install", "--user", "ultralytics"], check=True)
        
        print("✓ Requirements installed successfully.")
        return True
    except subprocess.CalledProcessError:
        print(f"✗ Failed to install requirements.")
        return False

def main():
    # Detect best python
    python_cmd = get_python_command()
    print(f"Using Python: {' '.join(python_cmd)}")
    
    print("Undersea Trash Detection - Project Setup")
    print("========================================")
    
    # 1. Download Dataset
    if not run_script(python_cmd, "download_new_dataset.py", "Download Dataset"):
        return

    # 2. Extract Dataset
    if not run_script(python_cmd, "extract_dataset.py", "Extract Dataset"):
        return

    # 3. Prepare Data
    if not run_script(python_cmd, "prepare_data.py", "Prepare Data for YOLO"):
        return

    # 4. Install Environment
    if not install_requirements(python_cmd):
        return

    print("\n" + "="*60)
    print("SETUP COMPLETE")
    print("="*60)
    
    # Construct the training command string
    train_cmd_str = ' '.join(python_cmd + ['scripts/train.py'])
    
    print("\nThe project is now ready for training.")
    print("\nTo start training, run this command in your terminal:")
    print(f"\n    {train_cmd_str}")
    print("\n" + "="*60)

if __name__ == "__main__":
    main()
