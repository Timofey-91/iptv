import requests
import sys

# 🔧 Вставь свой Rutube VIDEO_ID
VIDEO_ID = "3b7d1499da9396462bfd17282d758d30"

API_URL = f"https://rutube.ru/api/play/options/{VIDEO_ID}/"

try:
    response = requests.get(API_URL)
    data = response.json()
except Exception as e:
    print("❌ Ошибка при получении ответа от Rutube API:")
    print(e)
    sys.exit(1)

# 🔍 Проверим, есть ли нужные поля
if "video_balancer" not in data:
    print("❌ Ключ 'video_balancer' не найден в ответе API.")
    print("➡️ Полный ответ:")
    print(data)
    sys.exit(1)

if "m3u8" not in data["video_balancer"]:
    print("❌ Ключ 'm3u8' не найден в 'video_balancer'.")
    print("➡️ Полный ответ:")
    print(data)
    sys.exit(1)

# ✅ Если всё в порядке — получаем ссылку
m3u8_url = data["video_balancer"]["m3u8"]

# 📝 Создаём m3u файл
m3u_content = f"""#EXTM3U
#EXTINF:-1,Rutube Live
{m3u8_url}
"""

with open("rutube.m3u", "w", encoding="utf-8") as f:
    f.write(m3u_content)

print("✅ Файл rutube.m3u успешно создан")
