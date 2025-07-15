import requests
import json
import re

CHANNELS = {
    "09e51eefa939595a4ac67182c6fb3e4e": "Кино и жизнь",
    "23c568b69e0eada33560850484223739": "Kanal 2",
    "4965b7b928c4a143d708ab424be01d37": "Киножелезо",
    "5fa486bf465c8735fff9f41b372610cc": "Среда"
}

def extract_m3u8(video_id):
    # Метод 1: Через API Rutube
    try:
        api_url = f"https://rutube.ru/api/play/options/{video_id}/"
        response = requests.get(api_url, timeout=10)
        data = response.json()
        return data["video_balancer"]["m3u8"]  # Прямая ссылка на HLS
    except:
        pass

    # Метод 2: Через embed-страницу
    try:
        embed_url = f"https://rutube.ru/play/embed/{video_id}"
        response = requests.get(embed_url, timeout=10)
        match = re.search(r'"m3u8"\s*:\s*"([^"]+)"', response.text)
        if match:
            return match.group(1)
    except:
        pass

    return None

for video_id, title in CHANNELS.items():
    try:
        m3u8_url = extract_m3u8(video_id)
        if m3u8_url:
            with open(f"{title.replace(' ', '_')}.m3u8", "w") as f:
                f.write(f"""#EXTM3U
#EXTINF:-1 tvg-id="{video_id}",{title}
{m3u8_url}
""")
            print(f"✅ {title}: {m3u8_url}")
        else:
            print(f"❌ {title}: Не удалось получить ссылку")
    except Exception as e:
        print(f"⚠️ Ошибка для {title}: {str(e)}")
