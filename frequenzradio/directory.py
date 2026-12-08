"""Load the hand-reviewed Frequenz station directory without any network requests."""

from __future__ import annotations

import hashlib
import json
import re
import sqlite3
from collections import Counter
from contextlib import closing, contextmanager
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import urlsplit

from .catalog import Catalog
from .paths import asset, catalog_path, data_dir
from .text import clean_text

MAX_SNAPSHOT_BYTES = 2_000_000
DIRECTORY_DIGEST = "frequenz_directory_sha256"
ID = re.compile(r"[a-z0-9][a-z0-9-]{0,79}")


@dataclass(frozen=True)
class Publisher:
    name: str
    evidence_url: str
    hosts: frozenset[str]
    redirect_host: str | None = None
    release_hold: str | None = None


# Candidate input is data, never authority to approve a new publisher or host.
PUBLISHERS = {
    "sveriges-radio": Publisher(
        "Sveriges Radio",
        "https://om.sverigesradio.se/lankar-till-ljudstrommar-for-alla-kanaler",
        frozenset({"live1.sr.se"}), r"edge[0-9]+\.sr\.se",
    ),
    "kexp": Publisher(
        "KEXP", "https://www.kexp.org/streaming-urls/", frozenset({"kexp.streamguys1.com"}),
    ),
    "radio-swiss-jazz": Publisher(
        "Radio Swiss Jazz", "https://www.radioswissjazz.ch/en/reception/internet",
        frozenset({"stream.srg-ssr.ch"}), r"livestreaming-node-[0-9]+\.srg-ssr\.ch",
    ),
    "radio-swiss-classic": Publisher(
        "Radio Swiss Classic", "https://www.radioswissclassic.ch/en/reception/internet",
        frozenset({"stream.srg-ssr.ch"}), r"livestreaming-node-[0-9]+\.srg-ssr\.ch",
    ),
    "radio-swiss-pop": Publisher(
        "Radio Swiss Pop", "https://www.radioswisspop.ch/en/reception/internet",
        frozenset({"stream.srg-ssr.ch"}), r"livestreaming-node-[0-9]+\.srg-ssr\.ch",
    ),
    "bbc": Publisher(
        "BBC", "https://www.bbc.co.uk/usingthebbc/terms/",
        frozenset({"as-hls-ww-live.akamaized.net"}),
    ),
    "iheart": Publisher(
        "iHeartRadio", "https://www.iheart.com/terms/",
        frozenset({"stream.revma.ihrhls.com"}), r"cloud\.revma\.ihrhls\.com",
    ),
}


@dataclass(frozen=True)
class Location:
    id: str
    city: str
    country: str
    country_code: str
    lng: float
    lat: float


@dataclass(frozen=True)
class DirectoryStation:
    id: str
    name: str
    location: str
    publisher: str
    stream_url: str
    codec: str


@dataclass(frozen=True)
class Snapshot:
    locations: dict[str, Location]
    stations: dict[str, DirectoryStation]
    digest: str


def approved_stream(url: str, hosts: frozenset[str]) -> str:
    """Accept only exact, reviewed HTTPS hosts and public, token-free stream links."""
    if not isinstance(url, str) or not url or len(url) > 1024:
        raise ValueError("stream URL must be a non-empty string")
    if any(ord(c) < 33 or ord(c) > 126 or c in "\\?#" for c in url):
        raise ValueError("stream URL must not contain whitespace, escapes, query or fragment")
    parsed = urlsplit(url)
    if (parsed.scheme != "https" or parsed.netloc not in hosts
            or not parsed.path.startswith("/") or parsed.path == "/"):
        raise ValueError("stream URL must use an approved HTTPS host and a stream path")
    return url


def _object(pairs: list[tuple]) -> dict:
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise ValueError(f"duplicate JSON key {key!r}")
        obj[key] = value
    return obj


def _keys(row: object, required: set[str], context: str) -> dict:
    if not isinstance(row, dict) or row.keys() != required:
        raise ValueError(f"{context}: expected fields {', '.join(sorted(required))}")
    return row


def _id(value: object, context: str) -> str:
    if not isinstance(value, str) or ID.fullmatch(value) is None:
        raise ValueError(f"{context}: invalid ID")
    return value


def _label(value: object, context: str) -> str:
    if not isinstance(value, str) or not 1 <= len(value) <= 120 or clean_text(value) != value:
        raise ValueError(f"{context}: invalid label")
    return value


def _coordinate(value: object, limit: float, context: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not -limit <= value <= limit:
        raise ValueError(f"{context}: invalid coordinate")
    return float(value)


def load_snapshot(path: Path) -> Snapshot:
    with path.open("rb") as file:
        content = file.read(MAX_SNAPSHOT_BYTES + 1)
    if len(content) > MAX_SNAPSHOT_BYTES:
        raise ValueError("station directory exceeds size limit")
    root = _keys(json.loads(content, object_pairs_hook=_object),
                 {"schema", "locations", "stations"}, "directory")
    if type(root["schema"]) is not int or root["schema"] != 1:
        raise ValueError("unsupported station directory schema")
    if not isinstance(root["locations"], list) or not isinstance(root["stations"], list):
        raise ValueError("locations and stations must be lists")
    locations = {}
    for item in root["locations"]:
        row = _keys(item, {"id", "city", "country", "country_code", "lng", "lat"}, "location")
        key = _id(row["id"], "location")
        code = row["country_code"]
        if not isinstance(code, str) or not re.fullmatch(r"[A-Z]{2}", code):
            raise ValueError(f"{key}: invalid country code")
        if key in locations:
            raise ValueError(f"duplicate location ID: {key}")
        locations[key] = Location(key, _label(row["city"], key), _label(row["country"], key), code,
                                  _coordinate(row["lng"], 180, key), _coordinate(row["lat"], 90, key))
    stations = {}
    urls = set()
    for item in root["stations"]:
        row = _keys(item, {"id", "name", "location", "publisher", "stream_url", "codec"}, "station")
        key = _id(row["id"], "station")
        place = _id(row["location"], key)
        publisher = _id(row["publisher"], key)
        if place not in locations or publisher not in PUBLISHERS:
            raise ValueError(f"{key}: unknown location or unreviewed publisher")
        if row["codec"] not in ("mp3", "aac", "hls"):
            raise ValueError(f"{key}: unsupported codec")
        url = approved_stream(row["stream_url"], PUBLISHERS[publisher].hosts)
        if key in stations or url in urls:
            raise ValueError(f"{key}: duplicate station ID or stream URL")
        stations[key] = DirectoryStation(key, _label(row["name"], key), place, publisher, url, row["codec"])
        urls.add(url)
    if not stations:
        raise ValueError("station directory must not be empty")
    return Snapshot(locations, stations, hashlib.sha256(content).hexdigest())


def bundled_snapshot() -> Snapshot:
    snapshot = load_snapshot(asset("stations.json"))
    for station in snapshot.stations.values():
        source = PUBLISHERS[station.publisher]
        if source.release_hold:
            raise ValueError(f"{source.name} cannot be bundled: {source.release_hold}")
    return snapshot


def install_snapshot(catalog: Catalog, snapshot: Snapshot) -> None:
    """Replace only derived directory rows, preserving favorites/history by stable ID."""
    db = catalog.db
    with db:
        db.execute("BEGIN IMMEDIATE")
        previous = catalog.get_meta(DIRECTORY_DIGEST)
        if previous == snapshot.digest:
            return
        if previous is None:
            stats = catalog.stats()
            if stats.places or stats.stations:
                raise ValueError("refusing to overwrite an existing legacy catalog; choose a fresh FREQUENZ_CATALOG")
        # Only an approved snapshot reaches this path, never a health-check report.
        db.execute("DELETE FROM stations")
        db.execute("DELETE FROM places")
        counts = Counter(s.location for s in snapshot.stations.values())
        db.executemany(
            "INSERT INTO places (id, title, country, lng, lat, size, channels_synced) VALUES (?, ?, ?, ?, ?, ?, 1)",
            ((p.id, p.city, p.country, p.lng, p.lat, counts[p.id]) for p in snapshot.locations.values()
             if counts[p.id]),
        )
        db.executemany(
            "INSERT INTO stations (id, slug, title, url, place_id, place_title, country, country_id, "
            "stream_host, secure) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, 1)",
            ((s.id, s.id, s.name, s.stream_url, p.id, p.city, p.country, p.country_code,
              urlsplit(s.stream_url).hostname) for s in snapshot.stations.values()
             for p in (snapshot.locations[s.location],)),
        )
        catalog.set_meta(DIRECTORY_DIGEST, snapshot.digest)


@contextmanager
def read_directory_cache(path: Path):
    """Check the marker without letting Catalog change an old database's schema or journaling."""
    with closing(sqlite3.connect(path.resolve().as_uri() + "?mode=ro", uri=True)) as db:
        has_meta = db.execute("SELECT 1 FROM sqlite_schema WHERE type='table' AND name='meta'").fetchone()
        marker = (db.execute("SELECT value FROM meta WHERE key = ?", (DIRECTORY_DIGEST,)).fetchone()
                  if has_meta else None)
        if not marker:
            raise ValueError("not an independent directory; legacy catalog left untouched")
        yield db


def open_directory_catalog() -> Catalog:
    snapshot = bundled_snapshot()
    path = catalog_path()
    if path.resolve() == (data_dir() / "catalog.sqlite").resolve():
        raise ValueError("the legacy catalog.sqlite remains untouched; unset FREQUENZ_CATALOG")
    if path.exists() and path.stat().st_size:
        with read_directory_cache(path):
            pass
    catalog = Catalog(path)
    try:
        install_snapshot(catalog, snapshot)
    except BaseException:
        catalog.close()
        raise
    return catalog
