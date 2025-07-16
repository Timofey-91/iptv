import requests
import re

# Каналы, которые нужно обновлять (название в EXTINF -> video_id на Rutube)
channels_to_update = {
    "Кино и жизнь": "09e51eefa939595a4ac67182c6fb3e4e",
    "Киножелезо": "4965b7b928c4a143d708ab424be01d37",
    "Среда": "5fa486bf465c8735fff9f41b372610cc"
}

headers = {
    "User-Agent": "Mozilla/5.0"
}

# Читаем текущий плейлист
with open("iptv.m3u8", "r", encoding="utf-8") as f:
    content = f.read()

# Обрабатываем каждый канал
for name, video_id in channels_to_update.items():
    try:
        url = f"https://rutube.ru/api/play/options/{video_id}/"
        response = requests.get(url, headers=headers)
        data = response.json()
        stream_url = data["live_streams"]["hls"][0]["url"]

        # Заменяем старую ссылку на новую в плейлисте по названию
        pattern = rf"(#EXTGRP,{name}\n)(https?://[^\n]+)"
        replacement = rf"\1{stream_url}"
        new_content = re.sub(pattern, replacement, content)

        content = new_content  # обновляем базовое содержимое

        print(f"✅ Обновлено: {name}")
    except Exception as e:
        print(f"❌ Не удалось обновить {name}: {e}")

# Сохраняем файл
with open("iptv.m3u8", "w", encoding="utf-8") as f:
    f.write(content)
