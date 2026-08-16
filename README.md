# Signature Verification – Verifies Digital Signatures 🖋️⚡

[![Vercel Deployment](https://img.shields.io/badge/Vercel-Deployed-black?logo=vercel)](https://vercel.com)
[![Python Serverless](https://img.shields.io/badge/Python-3.9%20%7C%203.10%20%7C%203.11%20%7C%203.12%20%7C%203.13-blue?logo=python)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-emerald.svg)](LICENSE)

An AI-powered web application that classifies handwritten signatures as **Genuine** or **Forged** with real-time confidence scores and biometric morphology analytics.

Engineered specifically for **GitHub → Vercel Serverless Architecture**, enabling 1-click cloud deployment without requiring a manually maintained backend or persistent VPS server.

---

## 🌟 Key Features

- **Deep CNN Verification**: Custom 3-layer Convolutional Neural Network (Conv2D + MaxPool2D + Global Pooling + Dense) trained to recognize pen stroke fluidity, line continuity, tremor, and hesitation.
- **Serverless API Architecture**: Python `@vercel/python` backend running on `/api/predict` with sub-100ms response times.
- **Multi-Modal Signature Input**:
  - **Drag-and-Drop / File Upload**: Supports PNG, JPG, JPEG, and WEBP files.
  - **Interactive Signature Pad**: In-browser digital signing canvas with quadratic curve stroke smoothing, dynamic line widths, and undo/clear controls.
  - **1-Click Sample Gallery**: Pre-loaded Genuine and Forged presets for immediate testing.
- **Computer Vision Preprocessing Pipeline**:
  1. Grayscale Conversion
  2. Contrast Stretching & Background Inversion
  3. Noise Reduction (Gaussian Filter)
  4. Otsu Adaptive Binarization
  5. Bounding Box Cropping & Aspect-Preserved Centering
  6. $128 \times 128 \times 1$ Tensor Normalization
- **Biometric Intelligence Dashboard**:
  - Genuine (✅) / Forged (❌) verdict indicator
  - Animated dynamic confidence gauge
  - Stroke Fluidity, Aspect Ratio, and Active Ink Coverage metrics
  - Visual Step-by-Step CV Preprocessing Inspector
  - Downloadable Digital Verification Certificate

---

## 🏗️ System Architecture

```
User Browser (Desktop / Mobile)
       │
       ▼
Vercel CDN (index.html + CSS + JS)
       │
       ├─ (POST /api/predict) ──► Vercel Serverless Function (api/predict.py)
       │                                  │
       │                                  ▼
       │                          Image Preprocessing
       │                          (Grayscale, Otsu, 128x128)
       │                                  │
       │                                  ▼
       │                          CNN Inference Engine (api/cnn_engine.py)
       │                          (Loads: model/signature_cnn_weights.npz)
       │                                  │
       │                                  ▼
       │                          Genuine / Forged Classification
       │                          + Confidence Percentage
       │                                  │
       └◄────── (JSON Response) ──────────┘
```

---

## 📁 Project Structure

```
signature-verification/
├── api/
│   ├── cnn_engine.py       # Standalone CNN inference & CV preprocessing engine
│   ├── index.py            # Vercel serverless entrypoint routing helper
│   └── predict.py          # /api/predict serverless endpoint handler
├── dataset/                # Generated/loaded benchmark signature dataset
├── model/
│   └── signature_cnn_weights.npz # Pre-trained CNN weight tensors (< 200KB)
├── static/
│   ├── css/
│   │   └── style.css       # Dark glassmorphic responsive styles
│   ├── js/
│   │   └── script.js       # Client controller, signature pad & async API caller
│   └── samples/            # Benchmark sample images for 1-click frontend testing
│       ├── genuine_sample_1.png
│       ├── genuine_sample_2.png
│       ├── forged_sample_1.png
│       └── forged_sample_2.png
├── training/
│   ├── generate_dataset.py # Synthetic dataset generator with hesitation dynamics
│   ├── generate_samples.py # Preset sample generator for demo gallery
│   ├── train.py            # CNN training pipeline with Adam optimizer & augmentation
│   └── evaluate.py         # Evaluation script (Accuracy, Precision, Recall, F1, Confusion Matrix)
├── index.html              # Main responsive web application
├── requirements.txt        # Lightweight dependencies for Vercel (< 40MB footprint)
├── vercel.json             # Vercel routing, builds & CORS headers configuration
├── .gitignore              # Git ignore rules
└── README.md               # Documentation & Deployment Guide
```

---

## 🚀 Quick Start (Local Testing)

### 1. Clone or Open the Repository
```bash
git clone https://github.com/your-username/signature-verification.git
cd signature-verification
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the Local Development Server
```bash
python api/predict.py
```
Open your browser and navigate to `http://localhost:5000` or open `index.html` directly.

---

## 🧠 Model Training & Evaluation

The repository includes pre-trained weights in `model/signature_cnn_weights.npz`. If you wish to retrain or fine-tune the model:

### 1. Train the CNN Model
```bash
python training/train.py
```
This will:
- Generate a balanced dataset in `dataset/` (or load existing samples).
- Apply real-time data augmentations (rotation, scale, tremor noise).
- Train the convolutional layers using Adam optimization.
- Save the updated weights directly to `model/signature_cnn_weights.npz`.

### 2. Evaluate the Model
```bash
python training/evaluate.py
```
Outputs classification metrics including **Accuracy**, **Precision**, **Recall**, **F1-Score**, and a formatted **Confusion Matrix**.

---

## 🌐 Deploy to Vercel via GitHub (Live Link)

Follow these steps to deploy your live website without running any server manually:

### Step 1: Initialize Git and Commit
```bash
git init
git add .
git commit -m "Initial commit: Production Signature Verification Web App"
```

### Step 2: Push to GitHub
1. Go to [GitHub](https://github.com/new) and create a new repository (e.g. `signature-verification`).
2. Link your local project and push:
```bash
git remote add origin https://github.com/YOUR_USERNAME/signature-verification.git
git branch -M main
git push -u origin main
```

### Step 3: Import into Vercel
1. Go to [Vercel](https://vercel.com) and log in.
2. Click **"Add New..."** → **"Project"**.
3. Select your `signature-verification` repository from GitHub.
4. Keep the default settings (Framework Preset: **Other**).
5. Click **Deploy**.

### Step 4: Access and Share Your Live URL
- Vercel will automatically build the static frontend and deploy the Python serverless function `/api/predict`.
- Once deployment finishes (typically 30-45 seconds), Vercel will assign a production URL (e.g., `https://signature-verification.vercel.app`).
- **Share this URL with anyone!** The website, interactive pad, preset samples, and `/api/predict` serverless CNN inference will work automatically in the cloud with zero background servers running locally.

---

## 📡 API Reference

### `POST /api/predict`

Accepts an uploaded signature image via `multipart/form-data` or `application/json` (Base64).

#### Request (JSON)
```json
{
  "image": "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAA..."
}
```

#### Response (JSON)
```json
{
  "success": true,
  "prediction": "Genuine",
  "confidence": 96.42,
  "probabilities": {
    "genuine": 96.42,
    "forged": 3.58
  },
  "features_analyzed": {
    "stroke_smoothness": "High Fluidity",
    "aspect_ratio": 2.41,
    "stroke_density": 14.8,
    "ink_coverage_pixels": 2420
  },
  "visual_steps": {
    "grayscale": "data:image/png;base64,...",
    "thresholded": "data:image/png;base64,...",
    "processed_128": "data:image/png;base64,..."
  },
  "processing_time_ms": 38.2
}
```

---

## 🛡️ License

This project is licensed under the MIT License - feel free to use and customize for personal or commercial projects.
