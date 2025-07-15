import requests

streams = {
    "09e51eefa939595a4ac67182c6fb3e4e": ("Кино и жизнь", "kanal1.m3u"),
    "23c568b69e0eada33560850484223739": ("Kanal 2", "kanal2.m3u"),
    "4965b7b928c4a143d708ab424be01d37": ("Киножелезо", "kanal3.m3u"),
    "5fa486bf465c8735fff9f41b372610cc": ("Среда", "kanal4.m3u"),
}

headers = {
    "User-Agent": "Mozilla/5.0"
}

for video_id, (title, filename) in streams.items():
    url = f"https://rutube.ru/api/play/options/{video_id}/"
    try:
        response = requests.get(url, headers=headers, timeout=10)
        data = response.json()

        if "live_streams" not in data or "hls" not in data["live_streams"]:
            print(f"⚠️ Нет потока для {title}")
            continue

        stream_url = data["live_streams"]["hls"][0]["url"]

        with open(filename, "w", encoding="utf-8") as f:
            f.write("#EXTM3U\n")
            f.write("#EXT-X-VERSION:3\n")
            f.write("#EXT-X-STREAM-INF:RESOLUTION=1280x720,CODECS="avc1.64001f,mp4a.40.2",BANDWIDTH=4000000\n")
            f.write(f"{stream_url}\n")

        print(f"✅ {title}: {stream_url}")
    except Exception as e:
        print(f"❌ Ошибка для {title}: {e}")
