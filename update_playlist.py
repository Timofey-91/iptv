import subprocess

VIDEO_URL = "https://rutube.ru/live/video/3b7d1499da9396462bfd17282d758d30/"
M3U_FILE = "playlist.m3u"

def get_stream_url(video_url):
    cmd = ["yt-dlp", "-g", video_url]
    result = subprocess.run(cmd, stdout=subprocess.PIPE, text=True)
    return result.stdout.strip()

def update_m3u_file(stream_url):
    with open(M3U_FILE, "w", encoding="utf-8") as f:
        f.write("#EXTM3U\n")
        f.write("#EXTINF:-1 tvg-name=\"Кинолаффка\" group-title=\"Online\",Кинолаффка\n")
        f.write(f"{stream_url}\n")

if __name__ == "__main__":
    stream_link = get_stream_url(VIDEO_URL)
    if stream_link:
        update_m3u_file(stream_link)
        print("Файл playlist.m3u обновлён.")
    else:
        print("Ошибка: поток не найден.")
