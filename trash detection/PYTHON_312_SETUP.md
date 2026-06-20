# Python 3.12 Installation Guide for GPU Training

## Why Python 3.12?

Your current Python 3.14.0 is too new for PyTorch with CUDA support. PyTorch currently supports Python 3.8-3.12.

## Installation Steps

### 1. Download Python 3.12

**Direct Download Link:**
https://www.python.org/ftp/python/3.12.7/python-3.12.7-amd64.exe

Or visit: https://www.python.org/downloads/release/python-3127/

### 2. Install Python 3.12

1. Run the downloaded installer
2. ✅ **IMPORTANT**: Check "Add Python 3.12 to PATH"
3. Click "Install Now" or "Customize installation"
4. If customizing:
   - ✅ Check "pip"
   - ✅ Check "Add Python to environment variables"
5. Complete the installation

### 3. Verify Installation

Open a **NEW** Command Prompt or PowerShell and run:

```bash
py -3.12 --version
```

You should see: `Python 3.12.7`

### 4. Create Virtual Environment (Recommended)

```bash
# Navigate to project directory
cd C:\Users\PAVAN HAMBAR\OneDrive\Desktop\majortrash

# Create virtual environment with Python 3.12
py -3.12 -m venv venv312

# Activate it
.\venv312\Scripts\Activate.ps1

# Verify Python version in venv
python --version
```

### 5. Install Dependencies with Python 3.12

```bash
# Make sure venv is activated (you should see (venv312) in prompt)

# Install PyTorch with CUDA 11.8
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118

# Install other requirements
pip install -r requirements.txt

# Verify CUDA is available
python -c "import torch; print(f'CUDA available: {torch.cuda.is_available()}')"
```

You should see: `CUDA available: True`

### 6. Start Training

```bash
# With venv activated
python scripts/train.py
```

## Alternative: Use Python 3.12 Directly (Without Virtual Environment)

If you prefer not to use a virtual environment:

```bash
# Use py launcher to run with Python 3.12
py -3.12 -m pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
py -3.12 -m pip install -r requirements.txt

# Run training with Python 3.12
py -3.12 scripts/train.py
```

## Troubleshooting

**If CUDA is still not available:**
1. Check NVIDIA drivers are up to date
2. Verify CUDA toolkit is installed
3. Try CUDA 12.1: `--index-url https://download.pytorch.org/whl/cu121`

**If you get permission errors:**
- Run PowerShell as Administrator
- Or use `--user` flag: `pip install --user <package>`

## Next Steps

Once Python 3.12 is installed and CUDA is working:
1. Training will take 2-4 hours on your RTX 4050
2. Model will be saved to `models/underwater_trash_detection/weights/best.pt`
3. Then run backend: `python backend/app.py`
4. Frontend will be ready to use!

---

**Need Help?**
If you encounter any issues during installation, let me know and I'll help troubleshoot!
