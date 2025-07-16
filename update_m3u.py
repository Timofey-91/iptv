import requests

iptv_path = "iptv.m3u8"

# Названия каналов, которые нужно обновить (точно как в m3u)
channels = {
    "Кино и жизнь": "09e51eefa939595a4ac67182c6fb3e4e",
    "Киножелезо": "4965b7b928c4a143d708ab424be01d37",
    "Среда": "5fa486bf465c8735fff9f41b372610cc"
}

headers = {
    "User-Agent": "Mozilla/5.0"
}

with open(iptv_path, "r", encoding="utf-8") as f:
    lines = f.readlines()

new_lines = []
skip_next = False

i = 0
while i < len(lines):
    line = lines[i].strip()

    if skip_next:
        skip_next = False
        i += 1
        continue

    if line.startswith("#EXTINF:"):
        channel_name = line.split(",", 1)[-1].strip()

        # Получаем текущий URL (строка после EXTINF)
        if i + 1 < len(lines):
            url_line = lines[i + 1].strip()
        else:
            url_line = ""

        if channel_name in channels:
            video_id = channels[channel_name]
            try:
                api_url = f"https://rutube.ru/api/play/options/{video_id}/"
                response = requests.get(api_url, headers=headers)
                stream_url = response.json()["live_streams"]["hls"][0]["url"]

                new_lines.append(line + "\n")
                new_lines.append(stream_url + "\n")
                print(f"✅ Обновлено: {channel_name}")
            except Exception as e:
                new_lines.append(line + "\n")
                new_lines.append(url_line + "\n")
                print(f"❌ Ошибка для {channel_name}: {e}")
            skip_next = True  # пропускаем старую ссылку
        else:
            new_lines.append(line + "\n")
            new_lines.append(url_line + "\n")
            skip_next = True
    else:
        new_lines.append(line + "\n")

    i += 1

# Сохраняем файл
with open(iptv_path, "w", encoding="utf-8") as f:
    f.writelines(new_lines)
