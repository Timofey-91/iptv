import requests
import base64
import os

CHANNELS = {
    "09e51eefa939595a4ac67182c6fb3e4e": "Kino_i_zhizn.m3u8",
    "23c568b69e0eada33560850484223739": "Kanal2.m3u8",
    "4965b7b928c4a143d708ab424be01d37": "Kinozhelezo.m3u8",
    "5fa486bf465c8735fff9f41b372610cc": "Sreda.m3u8"
}

def get_stream_url(video_id):
    try:
        # Try direct API first
        api_url = f"https://rutube.ru/api/play/options/{video_id}/"
        response = requests.get(api_url, timeout=10)
        data = response.json()
        return data["live_streams"]["hls"][0]["url"]
    except:
        # Fallback to embed page
        embed_url = f"https://rutube.ru/play/embed/{video_id}"
        return embed_url

def create_playlist(video_id, filename):
    stream_url = get_stream_url(video_id)
    
    # Create basic M3U8 playlist
    with open(filename, 'w') as f:
        f.write("#EXTM3U\n")
        f.write("#EXTINF:-1," + filename.replace(".m3u8", "") + "\n")
        f.write(stream_url + "\n")
    
    print(f"Created {filename}")

if __name__ == "__main__":
    # Clean old files
    for f in os.listdir():
        if f.endswith(".m3u8"):
            os.remove(f)
    
    # Generate new playlists
    for video_id, filename in CHANNELS.items():
        try:
            create_playlist(video_id, filename)
        except Exception as e:
            print(f"Error generating {filename}: {str(e)}")
