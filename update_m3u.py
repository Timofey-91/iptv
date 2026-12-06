import json
import os
import urllib.error
import urllib.request

CONFIG_PATH = os.environ.get("CONFIG_PATH", "./config.json")
BEARER_TOKEN = os.environ.get("VIJU_BEARER_TOKEN", "").strip()
VISITOR_ID = os.environ.get("VIJU_VISITOR_ID", "c10afdc0-17f0-4b19-903f-2738709b0110")
FINGERPRINT = os.environ.get("VIJU_FINGERPRINT", "e00e876c29c2324891224f88fecb65a5")

CHANNELS = [
    {"key": "viju_tv1000_novella", "slug": "viju-tv1000-novella"},
]


def fetch_channel_stream(slug: str) -> str:
    url = f"https://api.viju.ru/api/v1/tv/channels/{slug}/playlist"
    headers = {
        "accept": "*/*",
        "accept-language": "ru-RU",
        "origin": "https://viju.ru",
        "referer": "https://viju.ru/",
        "user-agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/158.0.0.0 Safari/537.36"
        ),
        "visitorid": VISITOR_ID,
        "x-viju-fingerprint": FINGERPRINT,
    }

    if BEARER_TOKEN:
        headers["authorization"] = (
            BEARER_TOKEN if BEARER_TOKEN.startswith("Bearer ") else f"Bearer {BEARER_TOKEN}"
        )

    req = urllib.request.Request(url, headers=headers, method="GET")
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            payload = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")[:300]
        raise RuntimeError(f"{slug}: HTTP {exc.code} | {body}") from exc

    stream_url = payload.get("url")
    if not stream_url:
        raise RuntimeError(f"{slug}: поле url отсутствует в ответе")

    return stream_url


def main() -> None:
    print(f"CONFIG_PATH -> {os.path.abspath(CONFIG_PATH)}")
    try:
        with open(CONFIG_PATH, "r", encoding="utf-8") as f:
            config = json.load(f)
    except FileNotFoundError:
        config = {}

    for ch in CHANNELS:
        old_val = config.get(ch["key"])
        new_val = fetch_channel_stream(ch["slug"])
        config[ch["key"]] = new_val
        print(f"{ch['key']}: было={old_val} -> стало={new_val}")

    with open(CONFIG_PATH, "w", encoding="utf-8") as f:
        json.dump(config, f, ensure_ascii=False, indent=2)
        f.write("\n")


if __name__ == "__main__":
    main()
