import requests
import re

# IDшники каналов Rutube
stream_ids = {
    "Кино и жизнь": "09e51eefa939595a4ac67182c6fb3e4e",
    "Kanal 2": "23c568b69e0eada33560850484223739",
    "Киножелезо": "4965b7b928c4a143d708ab424be01d37",
    "Среда": "5fa486bf465c8735fff9f41b372610cc"
}

headers = {
    "User-Agent": "Mozilla/5.0"
}

def get_stream_url(video_id):
    try:
        url = f"https://rutube.ru/api/play/options/{video_id}/"
        response = requests.get(url, headers=headers)
        data = response.json()
        return data["live_streams"]["hls"][0]["url"]
    except Exception as e:
        print(f"Ошибка для {video_id}: {e}")
        return None

# Загружаем текущий плейлист
with open("iptv.m3u8", "r", encoding="utf-8") as f:
    content = f.read()

# Обновляем ссылки
for name, video_id in stream_ids.items():
    new_url = get_stream_url(video_id)
    if new_url:
        pattern = rf'(?#EXTINF:.*?,{re.escape(name)}\n)(http.*?\.m3u8)'
        content = re.sub(pattern, new_url, content)

# Сохраняем
with open("iptv.m3u8", "w", encoding="utf-8") as f:
    f.write(content)

print("✅ iptv.m3u8 обновлён")
