import requests
import re

# Каналы и их video_id на Rutube
channels = {
    "Кино и жизнь": "09e51eefa939595a4ac67182c6fb3e4e",
    "Киножелезо": "4965b7b928c4a143d708ab424be01d37",
    "Среда": "5fa486bf465c8735fff9f41b372610cc"
}

headers = {
    "User-Agent": "Mozilla/5.0"
}

# Читаем исходный файл
with open("iptv.m3u8", "r", encoding="utf-8") as f:
    lines = f.readlines()

updated_lines = []
i = 0
while i < len(lines):
    line = lines[i].strip()
    if line.startswith("#EXTINF:0,"):
        channel_name = line.split(",", 1)[1]
        updated_lines.append(line)

        if channel_name in channels:
            video_id = channels[channel_name]
            try:
                url = f"https://rutube.ru/api/play/options/{video_id}/"
                r = requests.get(url, headers=headers)
                stream_url = r.json()["live_streams"]["hls"][0]["url"]
                updated_lines.append(stream_url)
                i += 2  # Пропустить старую ссылку
            except Exception as e:
                print(f"⚠️ Не удалось обновить {channel_name}: {e}")
                i += 1  # Оставить старую ссылку
        else:
            # Если не в списке — оставить как есть
            i += 1
            updated_lines.append(lines[i].strip())
    else:
        updated_lines.append(line)
        i += 1

# Сохраняем обновлённый файл
with open("iptv.m3u8", "w", encoding="utf-8") as f:
    f.write("\n".join(updated_lines) + "\n")
