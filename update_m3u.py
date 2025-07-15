import requests

VIDEO_ID = "3b7d1499da9396462bfd17282d758d30"
API_URL = f"https://rutube.ru/api/play/options/{VIDEO_ID}/"

response = requests.get(API_URL)
data = response.json()

try:
    m3u8_url = data["video_balancer"]["m3u8"]
except KeyError:
    print("❌ Ошибка: не удалось найти ключ ['video_balancer']['m3u8']")
    print("➡️ Ответ от Rutube API:")
    print(data)
    exit(1)

m3u_content = f"""#EXTM3U
#EXTINF:-1,Rutube Stream
{m3u8_url}
"""

with open("rutube.m3u", "w", encoding="utf-8") as f:
    f.write(m3u_content)
