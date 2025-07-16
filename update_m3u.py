import requests
import re

# Список видео ID и названий каналов (как в iptv.m3u8)
streams = {
    "09e51eefa939595a4ac67182c6fb3e4e": "Кино и жизнь",
    "4965b7b928c4a143d708ab424be01d37": "Киножелезо",
    "5fa486bf465c8735fff9f41b372610cc": "Среда"
}

headers = {
    "User-Agent": "Mozilla/5.0"
}

# Чтение iptv.m3u8
with open("iptv.m3u8", "r", encoding="utf-8") as f:
    content = f.read()

# Обновляем ссылки для каждого канала
for video_id, title in streams.items():
    try:
        url = f"https://rutube.ru/api/play/options/{video_id}/"
        response = requests.get(url, headers=headers)
        data = response.json()
        stream_url = data["live_streams"]["hls"][0]["url"]

        # Замена потока под соответствующим названием
        pattern = rf'(#EXTINF:[^\n]*{re.escape(title)}\n)(https?://[^\n]+)'
        content = re.sub(pattern, rf'\1{stream_url}', content)

        print(f"✅ Обновлён: {title}")
    except Exception as e:
        print(f"❌ Ошибка для {title}: {e}")

# Сохраняем обновлённый файл
with open("iptv.m3u8", "w", encoding="utf-8") as f:
    f.write(content)
