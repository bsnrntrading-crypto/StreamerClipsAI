
from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI(title="StreamerClipsAI")


@app.get("/", response_class=HTMLResponse)
async def home():
    return """
    <html>
    <head>
        <title>StreamerClips AI</title>
        <meta name="viewport" content="width=device-width, initial-scale=1">
    </head>
    <body style="background:#111;color:white;text-align:center;
                 font-family:Arial;padding:30px;">
        <h1>StreamerClips AI</h1>
        <h3>Streamer YouTube Shorts Bot</h3>
        <p>Status: Online</p>
        <p>Automatic clipping system is being built.</p>
        <p>Copyright-safe content workflow</p>
    </body>
    </html>
    """


@app.get("/status")
async def status():
    return {
        "bot": "StreamerClipsAI",
        "status": "Online",
        "version": "1.0"
    }

import os
import subprocess

CLIP_FOLDER = "clips"
os.makedirs(CLIP_FOLDER, exist_ok=True)


@app.get("/clip")
async def create_clip():
    video_url = os.getenv("VIDEO_URL")

    if not video_url:
        return {
            "status": "error",
            "message": "Add VIDEO_URL in Render Environment"
        }

    try:
        subprocess.run([
            "yt-dlp",
            "-f", "best[height<=720]",
            "--download-sections", "*00:01:00-00:01:40",
            "--force-keyframes-at-cuts",
            "-o", "clips/source.%(ext)s",
            video_url
        ], check=True)

        return {
            "status": "success",
            "message": "40-second clip created",
            "folder": CLIP_FOLDER
        }

    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }
