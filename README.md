# VeriLens — Fake Image & Video Detection Assistant

> **Design Lab Submission**
> **Name:** Sqn Ldr Arnab Sanyal
> **Roll No:** 25CS60D06
> **Subject:** Design Lab
> **Topic:** Topic 2 — Fake Image & Video Detection Assistant

## Overview

**VeriLens** is an AI-powered fake image and video detection system that combines multiple model families to detect deepfakes, GAN-generated images, diffusion model outputs, and edited footage.

It consists of:
- A **FastAPI backend** with multi-engine ensemble analysis
- A **Chrome Extension** for one-click inspection on any webpage
- **File upload support** — analyze images directly from your device

## Detection Modules & Weights

| Module | Weight | Detects |
|---|---|---|
| Image Artifact Detector | 35% | GAN artifacts, noise anomalies, blending boundaries |
| Temporal Video Analyzer | 25% | Frame flicker, head-pose inconsistency |
| Audio Authenticity Checker | 20% | Cloned voices, unnatural prosody |
| Lip-Sync Verifier | 10% | Phoneme-to-lip mismatch |
| Metadata/EXIF Inspector | 10% | Missing signatures, codec anomalies |

## Image Analysis Checks (OpenCV-based)

| Check | What it detects |
|---|---|
| Laplacian variance | Too-smooth or over-sharpened regions |
| Color channel correlation | Unnaturally high RGB correlation (GAN signature) |
| Edge density | Inconsistent or missing edge structure |
| Histogram flatness | Flat histograms typical of synthetic images |

## Verdict Scale

| Trust Score | Verdict |
|---|---|
| > 0.70 | Likely Authentic |
| 0.40 - 0.70 | Possibly Edited |
| < 0.40 | High-Risk Synthetic / Deepfake |

## API Endpoints

| Endpoint | Method | Description |
|---|---|---|
| `/health` | GET | Health check |
| `/analyze` | POST | Analyze by image/video URL |
| `/analyze-upload` | POST | Analyze by file upload |
| `/docs` | GET | Swagger UI |

## Setup

```bash
cd backend
pip install -r requirements.txt
python -m uvicorn main:app --reload
```

API: http://localhost:8000
Docs: http://localhost:8000/docs

## Chrome Extension

1. Open chrome://extensions
2. Enable Developer Mode
3. Click Load unpacked, select /extension folder
4. Click VeriLens icon on any webpage to analyze

## Tech Stack

| Layer | Technology |
|---|---|
| Backend | FastAPI, Python 3.13, Uvicorn |
| Computer Vision | OpenCV, NumPy |
| ML/DL | PyTorch, torchvision |
| Audio | librosa |
| Extension | Chrome Manifest V3, Vanilla JS |

*Submitted for Design Lab Hackathon — IIT | April 2026*
