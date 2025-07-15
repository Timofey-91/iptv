import requests

# ✅ Укажи нужные каналы: video_id → (Название, Имя файла)
streams = {
    "09e51eefa939595a4ac67182c6fb3e4e": ("Кино и жизнь", "kanal1.m3u"),
    "23c568b69e0eada33560850484223739": ("Kanal 2", "kanal2.m3u"),
    "4965b7b928c4a143d708ab424be01d37": ("Киножелезо", "kanal3.m3u"),
    "5fa486bf465c8735fff9f41b372610cc": ("Среда", "kanal4.m3u"),
}

for video_id, (title, filename) in streams.items():
    url = f"https://rutube.ru/api/play/options/{video_id}/"
    try:
        headers = {
            "User-Agent": "Mozilla/5.0"
        }
        response = requests.get(url, headers=headers)
        data = response.json()

        # Попытка извлечь прямую ссылку на HLS-поток
        stream_url = data["live_streams"]["hls"][0]["url"]

        # Сохраняем ссылку в отдельный .m3u файл
        with open(filename, "w", encoding="utf-8") as f:
            f.write(stream_url + "\n")

        print(f"✅ Успешно: {title} → {stream_url}")

    except Exception as e:
        print(f"❌ Ошибка для {title}: {e}")
