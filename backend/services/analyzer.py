from .image_model import score_image
from .video_model import score_video
from .metadata_model import score_metadata

WEIGHTS = {"image": 0.35, "temporal": 0.25, "audio": 0.20, "sync": 0.10, "metadata": 0.10}

async def analyze_media(url: str, media_type: str) -> dict:
    image_score    = await score_image(url)
    temporal_score = await score_video(url) if media_type == "video" else 0.5
    audio_score    = 0.5   # Replace: Wav2Vec2 / RawNet2
    sync_score     = 0.5   # Replace: SyncNet
    meta_score     = await score_metadata(url)

    trust_score = (image_score*0.35 + temporal_score*0.25 +
                   audio_score*0.20 + sync_score*0.10 + meta_score*0.10)

    reasons = []
    if image_score < 0.45:    reasons.append("GAN/diffusion artifacts in facial regions")
    if temporal_score < 0.45: reasons.append("Frame-to-frame temporal inconsistency")
    if meta_score < 0.45:     reasons.append("Missing or suspicious EXIF metadata")
    if not reasons:           reasons.append("No strong manipulation signals detected")

    verdict = ("✅ Likely Authentic" if trust_score > 0.70
               else "⚠️ Possibly Edited" if trust_score > 0.40
               else "🚨 High-Risk Synthetic")

    return {"trust_score": round(trust_score, 3), "verdict": verdict, "reasons": reasons,
            "scores": {"image": image_score, "temporal": temporal_score,
                       "audio": audio_score, "sync": sync_score, "metadata": meta_score}}