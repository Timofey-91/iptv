import requests

# Каналы, которые нужно обновить
channels = {
    "09e51eefa939595a4ac67182c6fb3e4e": "Кино и жизнь",
    "4965b7b928c4a143d708ab424be01d37": "Киножелезо",
    "5fa486bf465c8735fff9f41b372610cc": "Среда",
}

headers = {
    "User-Agent": "Mozilla/5.0"
}

output = ["#EXTM3U"]

for video_id, name in channels.items():
    url = f"https://rutube.ru/api/play/options/{video_id}/"
    try:
        response = requests.get(url, headers=headers, timeout=10)
        data = response.json()
        stream_url = data["live_streams"]["hls"][0]["url"]

        output.append(f'#EXTINF:-1,{name}')
        output.append(stream_url)
        print(f"✅ {name}: {stream_url}")
    except Exception as e:
        print(f"❌ {name} — ошибка: {e}")

# Сохраняем в iptv.m3u8
with open("iptv.m3u8", "w", encoding="utf-8") as f:
    f.write("\n".join(output))
