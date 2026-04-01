from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from services.analyzer import analyze_media
import uvicorn

app = FastAPI(title="VeriLens API", version="1.0.0")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

class MediaRequest(BaseModel):
    url: str
    type: str

@app.get("/health")
def health(): return {"status": "ok"}

@app.post("/analyze")
async def analyze(req: MediaRequest):
    try: return await analyze_media(req.url, req.type)
    except Exception as e: raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)