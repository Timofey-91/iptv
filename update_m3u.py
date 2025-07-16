import requests
import re

streams = {
    "09e51eefa939595a4ac67182c6fb3e4e": "Кино и жизнь",
    "4965b7b928c4a143d708ab424be01d37": "Киножелезо",
    "5fa486bf465c8735fff9f41b372610cc": "Среда"
}

headers = {
    "User-Agent": "Mozilla/5.0"
}

with open("iptv.m3u8", "r", encoding="utf-8") as f:
    content = f.read()

for video_id, title in streams.items():
    try:
        url = f"https://rutube.ru/api/play/options/{video_id}/"
        response = requests.get(url, headers=headers)
        data = response.json()
        stream_url = data["live_streams"]["hls"][0]["url"]

        # Заменить ссылку ПОД НАЗВАНИЕМ КАНАЛА
        pattern = rf'(#EXTINF:[^\n]+{re.escape(title)}\n)(https?://[^\n]+)'
        content = re.sub(pattern, rf'\1{stream_url}', content)

        print(f"✅ Обновлено: {title}")
    except Exception as e:
        print(f"❌ Не удалось обновить {title}: {e}")

with open("iptv.m3u8", "w", encoding="utf-8") as f:
    f.write(content)
