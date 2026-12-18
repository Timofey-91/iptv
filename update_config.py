import json
import re
from datetime import datetime, timezone
from pathlib import Path
import urllib.request

CHANNEL_URL = "https://1.mediamaniya.site/tv/viju-tv1000-novella"
CHANNEL_KEY = "viju-tv1000-novella"
CONFIG_FILE = Path("config.json")

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/159.0.0.0 Safari/537.36"
    ),
    "Origin": "https://1.mediamaniya.site",
    "Referer": "https://1.mediamaniya.site/",
    "Accept": "*/*",
}


def fetch_text(url: str) -> str:
    req = urllib.request.Request(url, headers=HEADERS, method="GET")
    with urllib.request.urlopen(req, timeout=15) as resp:
        return resp.read().decode("utf-8", errors="replace")


def find_rogo_url(html: str) -> str | None:
    # 1. Прямая ссылка на rogoproxy.xyz с каналом 10114 (и любым хвостом/токеном)
    m = re.search(
        r"https?://rogoproxy\.xyz/s2\.00x00\.es/10114[^\s\"'<>\\]+",
        html,
    )
    if m:
        return m.group(0).replace("\\/", "/")

    # 2. Если на странице лежит сырая ссылка на s2.00x00.es/10114...
    m = re.search(
        r"https?://s2\.00x00\.es/10114[^\s\"'<>\\]+",
        html,
    )
    if m:
        raw = m.group(0).replace("\\/", "/")
        return "https://rogoproxy.xyz/" + re.sub(r"^https?://", "", raw)

    return None


def parse_redirect_header(value: str | None) -> str | None:
    if not value:
        return None
    m = re.search(r"https?://\S+", value.strip())
    return m.group(0) if m else None


def pick_redirect_url(headers) -> tuple[str | None, str | None]:
    r1 = parse_redirect_header(headers.get("x-cors-redirect-1"))
    r2 = parse_redirect_header(headers.get("x-cors-redirect-2"))

    # Берём x-cors-redirect-1, если он есть и не заглушка; иначе x-cors-redirect-2
    for source, candidate in (("x-cors-redirect-1", r1), ("x-cors-redirect-2", r2)):
        if candidate and "zaglushka" not in candidate.lower():
            return candidate, source

    return None, None


def load_config(path: Path) -> dict:
    if not path.exists():
        return {}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else {}
    except Exception:
        return {}


def main() -> None:
    html = fetch_text(CHANNEL_URL)
    rogo_url = find_rogo_url(html)
    if not rogo_url:
        raise RuntimeError("Не найдена ссылка rogoproxy.xyz/s2.00x00.es/10114... на странице канала")

    req = urllib.request.Request(rogo_url, headers=HEADERS, method="GET")
    with urllib.request.urlopen(req, timeout=15) as resp:
        stream_url, source_header = pick_redirect_url(resp.headers)

    if not stream_url:
        print("Пропущено: в x-cors-redirect-1 / x-cors-redirect-2 нет рабочей ссылки (или заглушка).")
        return

    config = load_config(CONFIG_FILE)
    channels = config.setdefault("channels", {})
    channels[CHANNEL_KEY] = {
        "url": stream_url,
        "source_header": source_header,
        "rogo_url": rogo_url,
        "updated_at": datetime.now(timezone.utc).isoformat(),
    }

    CONFIG_FILE.write_text(
        json.dumps(config, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"Обновлён {CONFIG_FILE} [{source_header}]: {stream_url}")


if __name__ == "__main__":
    main()
