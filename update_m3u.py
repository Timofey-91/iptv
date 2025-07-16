import requests
import re

# Каналы, которые нужно обновить: название -> rutube video_id
channels_to_update = {
    "Кино и жизнь": "09e51eefa939595a4ac67182c6fb3e4e",
    "Среда": "5fa486bf465c8735fff9f41b372610cc",
}

headers = {
    "User-Agent": "Mozilla/5.0"
}

# Загружаем текущий плейлист
with open("iptv.m3u8", "r", encoding="utf-8") as f:
    lines = f.readlines()

updated_lines = []
i = 0

while i < len(lines):
    line = lines[i]

    if line.startswith("#EXTINF:-1,"):
        channel_name = line.strip().split(",", 1)[1]

        if channel_name in channels_to_update:
            video_id = channels_to_update[channel_name]
            url = f"https://rutube.ru/api/play/options/{video_id}/"

            try:
                resp = requests.get(url, headers=headers, timeout=10)
                stream_url = resp.json()["live_streams"]["hls"][0]["url"]
                print(f"✅ Обновлено: {channel_name} → {stream_url}")

                updated_lines.append(line)             # Оставляем строку EXTINF
                updated_lines.append(stream_url + "\n")  # Обновляем ссылку
                i += 2
                continue
            except Exception as e:
                print(f"❌ Ошибка для {channel_name}: {e}")

    updated_lines.append(line)
    i += 1

# Сохраняем файл
with open("iptv.m3u8", "w", encoding="utf-8") as f:
    f.writelines(updated_lines)
