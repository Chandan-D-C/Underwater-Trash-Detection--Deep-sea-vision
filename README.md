# 🌊 Underwater Trash Detection System

*AI-powered system for detecting and classifying underwater trash with environmental impact assessment.*

---

## 📌 Table of Contents

* [Overview](#overview)
* [Business Problem](#business-problem)
* [Dataset](#dataset)
* [Tools & Technologies](#tools--technologies)
* [Project Structure](#project-structure)
* [Data Cleaning & Preparation](#data-cleaning--preparation)
* [Object Detection & Analysis](#object-detection--analysis)
* [Research Questions & Key Findings](#research-questions--key-findings)
* [Dashboard](#dashboard)
* [How to Run This Project](#how-to-run-this-project)
* [Final Recommendations](#final-recommendations)
* [Author & Contact](#author--contact)

---

## Overview

DeepSea Vision is an advanced interactive platform designed to automatically detect and classify underwater trash from marine images. Through an AI-powered dashboard and YOLOv8 object detection framework, it provides powerful tools for underwater waste identification, environmental impact assessment, and marine pollution monitoring.

---

## Business Problem

Marine pollution has become one of the most critical environmental challenges worldwide. Monitoring underwater waste manually is expensive, time-consuming, and difficult to scale across large ocean regions.

This project aims to:

* Automate underwater trash detection using AI
* Reduce manual inspection efforts
* Identify pollution hotspots
* Support marine conservation initiatives
* Assess environmental risks associated with detected waste
* Enable data-driven ocean cleanup strategies

---

## Dataset

* **Dataset:** TrashCan 1.0 Instance Segmentation Dataset
* **Total Images:** 7,212 underwater images
* **Annotation Type:** Instance Segmentation Labels
* **Environment:** Real-world underwater marine scenes
* **Source:** University of Minnesota

### Categories Analyzed

* Plastic Bottle
* Plastic Bag
* Metal Can
* Paper Waste
* Fishing Debris
* Marine Litter

---

## Tools & Technologies

* **Frontend & UI:** Streamlit
* **Backend API:** Flask
* **Programming Language:** Python
* **Deep Learning:** YOLOv8 (Ultralytics), PyTorch
* **Computer Vision:** OpenCV, Pillow (PIL)
* **Data Processing:** Pandas, NumPy
* **Visualization:** Plotly, Matplotlib
* **Hardware Acceleration:** NVIDIA CUDA GPU Support

---

## Project Structure

```text
UnderwaterTrashDetection/
│
├── dataset/
├── models/
├── backend/
├── frontend/
├── scripts/
├── requirements.txt
└── README.md
```

---

## Data Cleaning & Preparation

* Downloaded and organized TrashCan 1.0 dataset
* Converted annotations into YOLO format
* Verified image-label consistency
* Applied augmentation techniques such as flipping, rotation, and scaling
* Prepared train, validation, and test datasets

---

## Object Detection & Analysis

### Object Detection

* Trained a custom YOLOv8 model on underwater trash images
* Generated bounding boxes and confidence scores
* Classified multiple marine debris categories

### Environmental Impact Assessment

* Toxicity Analysis
* Marine Life Risk Assessment
* Pollution Severity Estimation
* Environmental Impact Scoring

---

## Research Questions & Key Findings

### 1. How effectively can AI detect underwater trash?

YOLOv8 successfully identifies and classifies marine debris with high accuracy across varying underwater conditions.

### 2. What environmental insights can be derived?

The system highlights high-risk waste categories such as plastic bags and bottles that pose significant threats to marine ecosystems.

### 3. How does automation improve marine monitoring?

Automated detection significantly reduces manual inspection time while enabling scalable underwater pollution assessment.

---

## Dashboard

<img width="1912" height="906" alt="Screenshot 2026-06-20 210915" src="https://github.com/user-attachments/assets/7272cd4b-fb57-4a15-ac20-d09a8832d132" />

<img width="1861" height="906" alt="Screenshot 2026-06-20 211542" src="https://github.com/user-attachments/assets/f302096f-f7a7-4c9c-9fbf-bcf438b7494d" />
<img width="1892" height="888" alt="Screenshot 2026-06-20 211559" src="https://github.com/user-attachments/assets/ffefb670-a67b-44c5-9867-232f3f21d5ca" />


### Features

* Real-time underwater trash detection
* Bounding box visualization
* Confidence score display
* Environmental impact assessment
* Detection summary statistics
* Interactive image upload interface

---

## How to Run This Project

### 1. Clone the Repository

```bash
git clone https://github.com/Chandan-D-C/Deep-sea-vison-Underwater-trash-detection.git

cd Deep-sea-vison-Underwater-trash-detection
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Download Dataset

```bash
python scripts/download_dataset.py
```

### 4. Prepare Dataset

```bash
python scripts/prepare_data.py
```

### 5. Train Model

```bash
python scripts/train.py
```

### 6. Run Backend API

```bash
python backend/app.py
```

### 7. Open Frontend

Open:

```text
frontend/index.html
```

in your browser.

---

## Final Recommendations

* Extend the solution for underwater video analytics
* Integrate AUV/ROV live camera feeds
* Implement segmentation-based marine debris detection
* Develop geographic pollution heatmaps
* Deploy on cloud infrastructure for large-scale monitoring

---

## Author & Contact

* **Author:** Chandan D.C.
* **Email:** [chandan20041220@gmail.com](mailto:chandan20041220@gmail.com)
* **GitHub:** https://github.com/Chandan-D-C
