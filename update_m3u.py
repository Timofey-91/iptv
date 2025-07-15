import requests
import json

VIDEO_ID = "3b7d1499da9396462bfd17282d758d30"
API_URL = f"https://rutube.ru/api/play/options/{VIDEO_ID}/"

response = requests.get(API_URL)
data = response.json()

# Получаем .m3u8 ссылку
try:
    m3u8_url = data["video_balancer"]["m3u8"]
except KeyError:
    raise Exception("Не удалось получить ссылку m3u8. Проверь ID.")

# Генерация .m3u файла
m3u_text = f"""#EXTM3U
#EXTINF:-1,Rutube Live
{m3u8_url}
"""

# Сохраняем в файл
with open("rutube.m3u", "w", encoding="utf-8") as f:
    f.write(m3u_text)
