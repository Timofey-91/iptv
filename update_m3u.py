import requests

# Список каналов: имя файла, название канала, и Rutube ID
channels = [
    {
        "filename": "kanal1.m3u",
        "title": "Канал 1",
        "id": "09e51eefa939595a4ac67182c6fb3e4e"
    },
    {
        "filename": "kanal2.m3u",
        "title": "Канал 2",
        "id": "23c568b69e0eada33560850484223739"
    },
    {
        "filename": "kanal4.m3u",
        "title": "Канал 4",
        "id": "5fa486bf465c8735fff9f41b372610cc"
    }
]

headers = {
    "User-Agent": "Mozilla/5.0"
}

for channel in channels:
    try:
        # Формируем API-ссылку
        api_url = f"https://rutube.ru/api/play/options/{channel['id']}/"
        response = requests.get(api_url, headers=headers)
        response.raise_for_status()
        data = response.json()

        # Извлекаем m3u8-ссылку из live_streams → hls
        stream_url = data["live_streams"]["hls"][0]["url"]

        # Сохраняем .m3u файл в формате, совместимом с Televizo
        with open(channel["filename"], "w", encoding="utf-8") as f:
            f.write("#EXTM3U\n")
            f.write(f'#EXTINF:-1 tvg-id="{channel["filename"].replace(".m3u", "")}" tvg-name="{channel["title"]}",{channel["title"]}\n')
            f.write(f"{stream_url}\n")

        print(f"✅ {channel['filename']} обновлён")

    except Exception as e:
        print(f"❌ Ошибка для {channel['title']}: {e}")
