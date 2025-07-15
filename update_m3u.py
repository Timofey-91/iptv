import requests

VIDEO_ID = "3b7d1499da9396462bfd17282d758d30"
API_URL = f"https://rutube.ru/api/play/options/{VIDEO_ID}/"

response = requests.get(API_URL)
data = response.json()

try:
    # Получаем прямую ссылку на m3u8 из livestream (не из video_balancer)
    stream_url = data["live_streams"]["m3u8"]
except KeyError:
    print("❌ Ключ ['live_streams']['m3u8'] не найден")
    print(data)
    exit(1)

# Записываем в .m3u файл
with open("rutube.m3u", "w", encoding="utf-8") as f:
    f.write(f"#EXTM3U\n#EXTINF:-1,Rutube Live\n{stream_url}\n")

print("✅ Файл rutube.m3u успешно создан.")
