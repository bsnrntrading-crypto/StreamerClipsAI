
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
