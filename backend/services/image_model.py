import asyncio
import cv2
import numpy as np

async def score_image(url: str) -> float:
    loop = asyncio.get_event_loop()
    return await loop.run_in_executor(None, _analyze, url)

def _analyze(path: str) -> float:
    try:
        img = cv2.imread(path)
        if img is None:
            return 0.5

        score = 1.0

        # Check 1: Noise level (deepfakes are often too smooth)
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        laplacian_var = cv2.Laplacian(gray, cv2.CV_64F).var()
        if laplacian_var < 100:
            score -= 0.25  # too smooth = suspicious
        elif laplacian_var > 1000:
            score -= 0.10  # over-sharpened = suspicious

        # Check 2: Color channel correlation (GAN images have unusual correlation)
        b, g, r = cv2.split(img.astype(np.float32))
        bg_corr = float(np.corrcoef(b.flatten(), g.flatten())[0,1])
        if bg_corr > 0.98:
            score -= 0.20  # unnaturally high channel correlation

        # Check 3: Edge consistency (deepfakes have inconsistent edges)
        edges = cv2.Canny(gray, 100, 200)
        edge_density = edges.sum() / (edges.shape[0] * edges.shape[1] * 255)
        if edge_density < 0.01:
            score -= 0.15
        elif edge_density > 0.30:
            score -= 0.10

        # Check 4: Histogram flatness (synthetic images have flatter histograms)
        hist = cv2.calcHist([gray], [0], None, [256], [0,256])
        hist_std = float(np.std(hist))
        if hist_std < 50:
            score -= 0.15

        return float(max(0.05, min(0.97, score)))

    except Exception:
        return 0.5
