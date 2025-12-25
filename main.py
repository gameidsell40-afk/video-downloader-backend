from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
import yt_dlp

app = FastAPI()

# Allow frontend access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"status": "ok", "message": "Video Downloader API is running"}

@app.get("/analyze")
def analyze(url: str = Query(...)):
    ydl_opts = {
        "quiet": True,
        "skip_download": True,
        "noplaylist": True,
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=False)

    formats = []
    for f in info.get("formats", []):
        if f.get("url") and f.get("ext") in ["mp4", "m4a"]:
            formats.append({
                "quality": f.get("format_note") or f.get("resolution") or "unknown",
                "format": f.get("ext"),
                "url": f.get("url"),
                "filesize": f.get("filesize") or 0
            })

    return {
        "title": info.get("title"),
        "platform": info.get("extractor_key"),
        "formats": formats[:12]
  }
