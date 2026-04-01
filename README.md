# VeriLens — Fake Content Detection Assistant

> **Design Lab Submission**
> **Name:** Sqn Ldr Arnab Sanyal
> **Roll No:** 25CS60D06
> **Subject:** Design Lab
> **Topic:** Topic 2 — Fake Content Detection Assistant

## Overview

**VeriLens** is an AI-powered fake content detection system that combines multiple model families to detect and analyze manipulated images and videos including deepfakes, synthetic media, and edited content.

It consists of:
- A **FastAPI backend** that runs multi-engine ensemble analysis
- A **Chrome Extension** for one-click inspection of any image/video on the web

## Problem Statement

With the rapid rise of deepfakes, AI-generated imagery, and synthetic media, it has become increasingly difficult to distinguish real from fake content. VeriLens addresses this by combining diverse AI detection signals into a single trust score with human-readable explanations.

## Detection Modules and Weights

| Module | Weight | Detects |
|---|---|---|
| Image Artifact Detector | 35% | GAN artifacts, diffusion traces, facial blending |
| Temporal Video Analyzer | 25% | Frame flicker, head-pose inconsistency |
| Audio Authenticity | 20% | Voice anomalies, unnatural prosody |
| Lip-Sync Checker | 10% | Phoneme-lip mismatch |
| Metadata Inspector | 10% | Missing EXIF, suspicious codec traces |

## Verdict Scale

| Trust Score | Verdict |
|---|---|
| > 0.70 | Likely Authentic |
| 0.40 - 0.70 | Possibly Edited |
| < 0.40 | High-Risk Synthetic |

## Setup

### Backend
```bash
cd backend
pip install -r requirements.txt
python -m uvicorn main:app --reload
```

### Chrome Extension
1. Open chrome://extensions
2. Enable Developer Mode
3. Click Load unpacked, select /extension folder
4. VeriLens icon appears in toolbar

## Tech Stack

| Layer | Technology |
|---|---|
| Backend | FastAPI, Python 3.13, Uvicorn |
| ML/CV | PyTorch, OpenCV, librosa |
| Extension | Chrome Manifest V3, Vanilla JS |
| API Docs | OpenAPI / Swagger UI |

*Submitted for Design Lab Hackathon — IIT | April 2026*
