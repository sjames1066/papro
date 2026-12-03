"""A photo of the destination city for the IFE arrival screen: the lead picture of the city's Wikipedia page (free-licensed
images on Wikimedia), fetched once and kept on disk."""
from __future__ import annotations

import hashlib
import logging
import math
import re
import time
from pathlib import Path
from urllib.parse import quote

import requests

log = logging.getLogger("papro")
HEADERS = {"User-Agent": "PAPro/1.1 (https://github.com/sjames1066/papro; flight simulator cabin announcements)"}
MAX_BYTES = 8_000_000
NO_PHOTO_RETRY_S = 12 * 3600


def _km(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    p = math.pi / 180
    a = math.sin((lat2 - lat1) * p / 2) ** 2 + math.cos(lat1 * p) * math.cos(lat2 * p) * math.sin((lon2 - lon1) * p / 2) ** 2
    return 12742 * math.asin(math.sqrt(a))


def _photo_url(title: str, lat: float, lon: float) -> str | None:
    """The page's picture if the page is about a place near (lat, lon)."""
    r = requests.get("https://en.wikipedia.org/api/rest_v1/page/summary/" + quote(title.replace(" ", "_"), safe=""),
                     headers=HEADERS, params={"redirect": "true"}, timeout=10)
    if r.status_code != 200:
        return None
    j = r.json()
    coords, thumb, orig = j.get("coordinates"), j.get("thumbnail"), j.get("originalimage")
    if j.get("type") == "disambiguation" or not coords or not (thumb or orig):
        return None
    if _km(lat, lon, float(coords["lat"]), float(coords["lon"])) > 90:
        return None
    src = (orig or thumb)["source"]
    if (orig and int(orig.get("width", 0)) > 1920 and thumb) and re.search(r"/\d+px-", thumb["source"]):
        src = re.sub(r"/\d+px-", "/1920px-", thumb["source"], count=1)   # a screen-sized copy, not the multi-megabyte original
    return None if src.lower().split("?")[0].endswith(".svg") else src


def find_photo_url(name: str, lat: float, lon: float) -> str | None:
    tried: set[str] = set()
    for title in (name, f"{name} (city)"):
        tried.add(title)
        try:
            url = _photo_url(title, lat, lon)
        except (requests.RequestException, ValueError, KeyError):
            continue
        if url:
            return url
    try:
        r = requests.get("https://en.wikipedia.org/w/api.php", headers=HEADERS, timeout=10,
                         params={"action": "query", "list": "search", "srsearch": name, "srlimit": 4, "format": "json"})
        for hit in r.json().get("query", {}).get("search", []):
            if hit["title"] in tried:
                continue
            try:
                url = _photo_url(hit["title"], lat, lon)
            except (requests.RequestException, ValueError, KeyError):
                continue
            if url:
                return url
    except (requests.RequestException, ValueError, KeyError):
        pass
    return None


def sniff(data: bytes) -> str:
    if data[:3] == b"\xff\xd8\xff":
        return "image/jpeg"
    if data[:8] == b"\x89PNG\r\n\x1a\n":
        return "image/png"
    if data[:4] == b"RIFF" and data[8:12] == b"WEBP":
        return "image/webp"
    return ""


def city_image(cache_dir: Path, name: str, lat: float, lon: float) -> tuple[bytes, str] | None:
    """(bytes, mime) of the city's photo, or None when there is none (or no internet)."""
    name = name.strip()
    if not name or not math.isfinite(lat) or not math.isfinite(lon):
        return None
    key = hashlib.md5(f"{name.lower()}|{round(lat, 1)}|{round(lon, 1)}".encode()).hexdigest()[:16]
    photo, none = cache_dir / f"{key}.img", cache_dir / f"{key}.none"
    if photo.is_file():
        data = photo.read_bytes()
        return (data, sniff(data)) if sniff(data) else None
    if none.is_file() and time.time() - none.stat().st_mtime < NO_PHOTO_RETRY_S:
        return None
    try:
        url = find_photo_url(name, lat, lon)
        if url:
            r = requests.get(url, headers=HEADERS, timeout=25, stream=True)
            data = b""
            for chunk in r.iter_content(65536):
                data += chunk
                if len(data) > MAX_BYTES:
                    data = b""
                    break
            if r.status_code == 200 and sniff(data):
                cache_dir.mkdir(parents=True, exist_ok=True)
                photo.write_bytes(data)
                return data, sniff(data)
    except (requests.RequestException, OSError):
        log.info("No city photo for %s", name)
        return None   # no internet: try again next time
    try:
        cache_dir.mkdir(parents=True, exist_ok=True)
        none.write_bytes(b"")
    except OSError:
        pass
    return None
