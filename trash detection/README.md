# 🌊 Underwater Trash Detection System

An AI-powered system for detecting and classifying underwater trash with environmental impact assessment.

## 🎯 Features

- **Object Detection**: Detect various types of underwater trash using YOLOv8
- **Bounding Boxes**: Visual identification of trash items in images
- **Impact Assessment**: Environmental impact factor for each detected trash type
- **GPU Acceleration**: Optimized for NVIDIA RTX 4050 GPU training
- **Web Interface**: User-friendly upload and detection interface

## 📊 Dataset

**TrashCan 1.0** - Instance-Segmentation Labeled Dataset
- 7,212 underwater images
- Multiple trash categories
- Instance segmentation annotations
- Source: University of Minnesota

## 🚀 Quick Start

### 1. Environment Setup

```bash
# Install PyTorch with CUDA support (for RTX 4050)
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118

# Install other dependencies
pip install -r requirements.txt
```

### 2. Download Dataset

```bash
python scripts/download_dataset.py
```

### 3. Extract and Prepare Data

```bash
python scripts/extract_dataset.py
python scripts/prepare_data.py
```

### 4. Train Model

```bash
python scripts/train.py
```

### 5. Run Backend API

```bash
python backend/app.py
```

### 6. Access Web Interface

Open `frontend/index.html` in your browser

## 📁 Project Structure

```
majortrash/
├── dataset/           # TrashCan 1.0 dataset
├── models/            # Trained model weights
├── backend/           # Flask API
├── frontend/          # Web interface
├── scripts/           # Training and utility scripts
├── requirements.txt   # Python dependencies
└── README.md         # This file
```

## 🔧 GPU Requirements

- NVIDIA RTX 4050 or better
- CUDA 11.8+
- 6GB+ VRAM recommended

## 📝 License

Dataset: Free for academic/research use. See TrashCan 1.0 license.

## 🤝 Credits

Dataset: Hong, J., Fulton, M., & Sattar, J. (2020). TrashCan 1.0
