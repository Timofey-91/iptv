from flask import Flask, redirect
import subprocess
import os
import time

app = Flask(__name__)

CACHE_FILE = "cached_url.txt"
CACHE_TTL_SECONDS = 691200  # 24 часа

VIDEO_URL = "https://rutube.ru/live/video/09e51eefa939595a4ac67182c6fb3e4e/"

def is_cache_valid():
    return os.path.exists(CACHE_FILE) and (time.time() - os.path.getmtime(CACHE_FILE)) < CACHE_TTL_SECONDS

def get_cached_url():
    with open(CACHE_FILE, "r") as f:
        return f.read().strip()

def update_cache():
    try:
        result = subprocess.run(
            ["python3", "-m", "yt_dlp", "-g", VIDEO_URL],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            timeout=50
        )
        if result.returncode == 0:
            stream_url = result.stdout.strip()
            if stream_url.startswith("http"):
                with open(CACHE_FILE, "w") as f:
                    f.write(stream_url)
                return stream_url
            else:
                raise Exception("Неверный формат ответа от yt-dlp")
        else:
            raise Exception(f"yt-dlp stderr: {result.stderr.strip()}")
    except Exception as e:
        return f"ERROR: {str(e)}"

@app.route("/")
def serve_stream():
    if is_cache_valid():
        url = get_cached_url()
        if url.startswith("http"):
            return redirect(url, code=302)
        else:
            return f"Ошибка чтения кэша: {url}", 500
    else:
        url = update_cache()
        if url.startswith("http"):
            return redirect(url, code=302)
        else:
            return f"Ошибка при получении новой ссылки: {url}", 500

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
