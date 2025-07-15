import requests
import sys
import json

VIDEO_ID = "09e51eefa939595a4ac67182c6fb3e4e"
API_URL = f"https://rutube.ru/api/play/options/{VIDEO_ID}/"

try:
    response = requests.get(API_URL)
    data = response.json()
except Exception as e:
    print("❌ Ошибка при запросе:", e)
    sys.exit(1)

# 🔍 Берём m3u8 из live_streams → hls → [0] → url
try:
    stream_url = data["live_streams"]["hls"][0]["url"]
except (KeyError, IndexError) as e:
    print("❌ Не удалось получить m3u8 ссылку:")
    print(json.dumps(data, indent=2, ensure_ascii=False))
    sys.exit(1)

# 📝 Создаём .m3u
with open("rutube.m3u", "w", encoding="utf-8") as f:
    f.write(f"#EXTM3U\n#EXTINF:-1,Rutube Live\n{stream_url}\n")

print("✅ Успешно создан rutube.m3u")
