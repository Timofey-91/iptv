import json
import os
import time
import requests

CONFIG_FILE = "config.json"

# Название канала -> video_id на Rutube для /api/play/options/{video_id}/
channels_to_update = {
    "Epic Media Love": "21f3993ed8291b70208aa06c982c731f",
    "Epic Media Plus": "0ed0696149c131d3a7349372d730d4e6",
    "Apple TV+Action Time": "74bb437ef478a52f42198c50d4241dc7",
    "Твой кинотеатр": "e08e513c4e33f52fce3a975b5cb6932c",
    "Nickelodeon": "e902c1a059034a1537430b2aa5aedece",
    "FOX": "bcf8e82a331067e567f765d65ed52b21",
    "Fox Life": "f27b804a6f805cb66ff83d4930bd17ff",
    "Фантастические фильмы": "54de765aeea96a73d23a24b4e2cab07d",
    "Discovery Channel": "6422d62f7e1f87bc3aec45b462cd89ea",
}


def build_headers(video_id):
    return {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/120.0.0.0 Safari/537.36"
        ),
        "Accept": "application/json, text/plain, */*",
        "Referer": f"https://rutube.ru/video/{video_id}/",
        "Origin": "https://rutube.ru",
    }


def load_existing_config(path):
    if not os.path.exists(path):
        return {}
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
            return data if isinstance(data, dict) else {}
    except Exception as e:
        print(f"[WARNING] Не удалось прочитать {path}: {e}")
        return {}


def fetch_rutube_hls(video_id, timeout=15, retries=4):
    url = f"https://rutube.ru/api/play/options/{video_id}/"
    headers = build_headers(video_id)
    last_error = None

    for attempt in range(retries):
        try:
            response = requests.get(url, headers=headers, timeout=timeout)

            if response.status_code == 404 and attempt < retries - 1:
                time.sleep(2.0 * (attempt + 1))
                last_error = requests.HTTPError(
                    f"404 Client Error: Not Found for url: {url}",
                    response=response,
                )
                continue

            response.raise_for_status()
            data = response.json()

            hls_list = (
                data.get("live_streams", {}).get("hls")
                if isinstance(data, dict)
                else None
            )
            if not hls_list or not isinstance(hls_list, list):
                raise ValueError("Поле live_streams.hls пустое или отсутствует")

            stream_url = hls_list[0].get("url")
            if not stream_url:
                raise ValueError("В live_streams.hls[0] отсутствует url")

            return stream_url
        except Exception as e:
            last_error = e
            if attempt < retries - 1:
                time.sleep(1.5)

    raise RuntimeError(f"Ошибка после {retries} попыток: {last_error}")


def main():
    config = load_existing_config(CONFIG_FILE)
    updated_count = 0

    for name, video_id in channels_to_update.items():
        try:
            stream_url = fetch_rutube_hls(video_id)
            config[name] = stream_url
            updated_count += 1
            print(f"✅ Обновлено: {name}")
        except Exception as e:
            print(f"❌ Не удалось обновить {name}: {e}")

        time.sleep(1.0)

    if config:
        with open(CONFIG_FILE, "w", encoding="utf-8") as f:
            json.dump(config, f, ensure_ascii=False, indent=4)
        print(f"[OK] Сохранён {CONFIG_FILE} ({len(config)} каналов)")
    else:
        print(f"[WARNING] {CONFIG_FILE} не сохранён — нет ни одного потока")

    print(f"[FINISH] Успешно получено потоков: {updated_count} / {len(channels_to_update)}")


if __name__ == "__main__":
    main()
