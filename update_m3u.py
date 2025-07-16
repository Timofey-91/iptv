import requests

# Словарь каналов: "Название канала в m3u" -> rutube video_id
channels = {
    "Кино и жизнь": "09e51eefa939595a4ac67182c6fb3e4e",
    "Среда": "5fa486bf465c8735fff9f41b372610cc",
    "Киножелезо": "4965b7b928c4a143d708ab424be01d37"
}

headers = {
    "User-Agent": "Mozilla/5.0"
}

# Чтение файла
with open("iptv.m3u8", "r", encoding="utf-8") as f:
    lines = f.readlines()

output = []
i = 0
while i < len(lines):
    line = lines[i]

    if line.startswith("#EXTINF:"):
        output.append(line)
        channel_name = line.strip().split(",", 1)[1]

        if channel_name in channels:
            video_id = channels[channel_name]
            try:
                r = requests.get(f"https://rutube.ru/api/play/options/{video_id}/", headers=headers)
                stream_url = r.json()["live_streams"]["hls"][0]["url"]
                output.append(stream_url + "\n")
                print(f"✅ Обновлён поток для: {channel_name}")
                i += 2  # Пропустить старую ссылку
                continue
            except Exception as e:
                print(f"❌ Ошибка для {channel_name}: {e}")

    output.append(line)
    i += 1

# Сохранение обновлённого файла
with open("iptv.m3u8", "w", encoding="utf-8") as f:
    f.writelines(output)
