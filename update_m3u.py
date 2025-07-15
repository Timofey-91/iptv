import requests
import urllib.parse
import base64
import json
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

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

def setup_selenium():
    options = Options()
    options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    return webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )

def get_stream_url(video_id):
    # Метод 1: Через API
    try:
        api_url = f"https://rutube.ru/api/play/options/{video_id}/"
        response = requests.get(api_url, headers=headers, timeout=10)
        data = response.json()
        return data["live_streams"]["hls"][0]["url"]
    except:
        pass

    # Метод 2: Через Selenium
    try:
        driver = setup_selenium()
        driver.get(f"https://rutube.ru/play/embed/{video_id}")
        time.sleep(5)
        
        # Ищем JSON данные
        scripts = driver.find_elements("tag name", "script")
        for script in scripts:
            if 'm3u8' in script.get_attribute("innerHTML"):
                content = script.get_attribute("innerHTML")
                match = re.search(r'"m3u8"\s*:\s*"([^"]+)"', content)
                if match:
                    return match.group(1)
    except:
        pass
    finally:
        if 'driver' in locals():
            driver.quit()

    return None

def generate_proxy_url(original_url):
    encoded = base64.urlsafe_b64encode(original_url.encode()).decode()
    return f"https://iptv-proxy.fly.dev/stream/{encoded}"

for video_id, (title, filename) in streams.items():
    try:
        stream_url = get_stream_url(video_id)
        
        if not stream_url:
            print(f"❌ {title}: Не удалось получить ссылку")
            continue
            
        proxy_url = generate_proxy_url(stream_url)
        
        playlist = f"""#EXTM3U
#EXTINF:-1 tvg-id="{video_id}" tvg-name="{title}" group-title="Rutube",{title}
{proxy_url}
"""
        with open(filename, "w", encoding="utf-8") as f:
            f.write(playlist)
            
        print(f"✅ {title}: Успешно создан {filename}")
        
    except Exception as e:
        print(f"❌ Ошибка для {title}: {str(e)}")
