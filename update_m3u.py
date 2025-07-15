import requests
import urllib.parse
import base64

# Словарь каналов
streams = {
    "09e51eefa939595a4ac67182c6fb3e4e": ("Кино и жизнь", "kanal1.m3u"),
    "23c568b69e0eada33560850484223739": ("Kanal 2", "kanal2.m3u"),
    "4965b7b928c4a143d708ab424be01d37": ("Киножелезо", "kanal3.m3u"),
    "5fa486bf465c8735fff9f41b372610cc": ("Среда", "kanal4.m3u"),
}

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
    "Referer": "https://rutube.ru"
}

def get_proxied_stream(video_id):
    """Получаем проксированную ссылку через несколько методов"""
    try:
        # Метод 1: Через API (как в вашем коде)
        api_url = f"https://rutube.ru/api/play/options/{video_id}/"
        response = requests.get(api_url, headers=headers, timeout=10)
        data = response.json()
        stream_url = data["live_streams"]["hls"][0]["url"]
        return f"https://iptv-proxy.fly.dev/stream/{urllib.parse.quote_plus(stream_url)}"
    
    except Exception as e:
        print(f"API метод не сработал: {e}")
        # Метод 2: Через embed-страницу
        try:
            embed_url = f"https://rutube.ru/play/embed/{video_id}"
            encoded_url = base64.urlsafe_b64encode(embed_url.encode()).decode()
            return f"https://iptv-proxy.fly.dev/stream/{encoded_url}"
        except Exception as e:
            print(f"Embed метод не сработал: {e}")
            return None

for video_id, (title, filename) in streams.items():
    try:
        stream_url = get_proxied_stream(video_id)
        
        if stream_url:
            # Формируем полноценный M3U-плейлист
            playlist = f"""#EXTM3U
#EXTINF:-1 tvg-id="{video_id}" tvg-name="{title}" group-title="Rutube",{title}
{stream_url}
"""
            with open(filename, "w", encoding="utf-8") as f:
                f.write(playlist)
            print(f"✅ {title}: Файл {filename} создан")
        else:
            print(f"❌ {title}: Не удалось получить ссылку")
            
    except Exception as e:
        print(f"❌ Критическая ошибка для {title}: {e}")
