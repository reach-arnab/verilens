from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import shutil, os, uuid
from services.analyzer import analyze_media

app = FastAPI(title="VeriLens API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class MediaRequest(BaseModel):
    url: str
    type: str = "image"

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/analyze")
async def analyze(req: MediaRequest):
    return await analyze_media(req.url, req.type)

@app.post("/analyze-upload")
async def analyze_upload(file: UploadFile = File(...)):
    ext = file.filename.split(".")[-1]
    tmp_path = f"tmp_{uuid.uuid4().hex}.{ext}"
    with open(tmp_path, "wb") as f:
        shutil.copyfileobj(file.file, f)
    media_type = "video" if ext in ["mp4", "avi", "mov", "mkv"] else "image"
    result = await analyze_media(tmp_path, media_type)
    os.remove(tmp_path)
    result["filename"] = file.filename
    return result
