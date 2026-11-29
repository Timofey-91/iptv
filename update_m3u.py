import requests
import re

# Каналы, которые нужно обновлять (название в EXTINF -> video_id на Rutube)
channels_to_update = {
    "Epic Media Love": "21f3993ed8291b70208aa06c982c731f",
    "Epic Media Plus": "0ed0696149c131d3a7349372d730d4e6",
    "Apple TV+Action Time": "74bb437ef478a52f42198c50d4241dc7",
    "Твой кинотеатр": "e08e513c4e33f52fce3a975b5cb6932c",
    "Nickelodeon": "e902c1a059034a1537430b2aa5aedece",
    "FOX": "bcf8e82a331067e567f765d65ed52b21",
    "Fox Life": "f27b804a6f805cb66ff83d4930bd17ff",
    "Фантастические фильмы": "54de765aeea96a73d23a24b4e2cab07d",
    "Discovery Channel": "6422d62f7e1f87bc3aec45b462cd89ea"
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
