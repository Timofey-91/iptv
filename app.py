from flask import Flask, redirect
import subprocess
import os

app = Flask(__name__)

@app.route("/")
def redirect_to_stream():
    video_url = "https://rutube.ru/live/video/3b7d1499da9396462bfd17282d758d30/"
    try:
        result = subprocess.run(["yt-dlp", "-g", video_url], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True, timeout=15)
        stream_url = result.stdout.strip()
        if stream_url.startswith("http"):
            return redirect(stream_url, code=302)
        else:
            return "Ошибка: поток не найден", 500
    except Exception as e:
        return f"Ошибка при извлечении потока: {str(e)}", 500

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
