# Quick Start Guide - After Installing Python 3.12

## 🚀 Fast Track Setup (Recommended)

Once you've installed Python 3.12, run this **ONE COMMAND**:

```bash
py -3.12 scripts/setup_python312.py
```

This will automatically:
- ✅ Install PyTorch with CUDA support
- ✅ Install all dependencies
- ✅ Verify GPU is working
- ✅ Prepare everything for training

## 📋 Step-by-Step Instructions

### 1. Download and Install Python 3.12

**Download here:** https://www.python.org/ftp/python/3.12.7/python-3.12.7-amd64.exe

- ✅ Check "Add Python 3.12 to PATH" during installation
- Complete the installation

### 2. Run Automated Setup

Open PowerShell in the project folder and run:

```bash
cd C:\Users\PAVAN HAMBAR\OneDrive\Desktop\majortrash
py -3.12 scripts/setup_python312.py
```

### 3. Start Training

```bash
py -3.12 scripts/train.py
```

Training will take **2-4 hours** on your RTX 4050.

### 4. Start Backend API

After training completes:

```bash
py -3.12 backend/app.py
```

## 🎯 What's Already Done

✅ Dataset downloaded (527 MB, 7,212 images)
✅ Dataset extracted and prepared
✅ Data converted to YOLO format
✅ Training scripts ready
✅ Backend API ready
✅ Impact factor system ready

## ⚙️ Alternative: Using Virtual Environment

If you prefer to use a virtual environment:

```bash
# Create venv with Python 3.12
py -3.12 -m venv venv312

# Activate it
.\venv312\Scripts\Activate.ps1

# Run setup
python scripts/setup_python312.py

# Train model
python scripts/train.py

# Run backend
python backend/app.py
```

## 🔧 Troubleshooting

**If you get "py: command not found":**
- Use `python3.12` instead of `py -3.12`
- Or use full path: `C:\Python312\python.exe`

**If CUDA is not detected:**
- Make sure NVIDIA drivers are up to date
- Check that your RTX 4050 is recognized: `nvidia-smi`
- Try reinstalling PyTorch with CUDA

## 📞 Need Help?

If you encounter any issues, let me know and I'll help troubleshoot!

---

**Full documentation:** See `PYTHON_312_SETUP.md` for detailed instructions
