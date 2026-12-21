"""Maintain the directory without writing to it: discover links, decode, and propose."""

from __future__ import annotations

import html
import json
import os
import re
import shutil
import subprocess
import tempfile
import time
import urllib.error
import urllib.request
from collections.abc import Callable
from dataclasses import asdict
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import urljoin, urlsplit

from .directory import DirectoryStation, MAX_SNAPSHOT_BYTES, PUBLISHERS, Snapshot, approved_stream

SAMPLE_BYTES = 48_000
TIMEOUT = 7
MAX_PAGE_BYTES = 2_000_000
MIN_PCM_BYTES = 4_000  # 250 ms, mono signed 16-bit PCM at 8 kHz
AGENT = "Frequenz-Catalog-Check/0.1"
REPORT_FILENAME = re.compile(r"review-[0-9]{8}T[0-9]{12}Z\.json")


class _StreamRedirect(urllib.request.HTTPRedirectHandler):
    """Follow only a publisher's named HTTPS edge hosts and keep the stream path."""

    max_redirections = 3

    def __init__(self, path: str, hosts: frozenset[str], edge: str | None = None):
        self.path, self.hosts, self.edge = path, hosts, edge

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        target = urlsplit(newurl)
        host = target.netloc
        if (target.scheme != "https" or target.fragment
                or target.path != self.path
                or (host not in self.hosts and not (self.edge and re.fullmatch(self.edge, host)))):
            raise ValueError("redirect outside the approved publisher stream")
        # A publisher CDN may append a signed token query during the redirect; the original
        # URL was already validated as query-free by approved_stream(), so allow the query here.
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def _get(url: str, hosts: frozenset[str], *, edge: str | None = None, accept: str):
    approved_stream(url, hosts)
    handler = _StreamRedirect(urlsplit(url).path, hosts, edge)
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}), handler)
    req = urllib.request.Request(url, headers={"User-Agent": AGENT, "Accept": accept, "Icy-MetaData": "0"})
    return opener.open(req, timeout=TIMEOUT)


def _sample(response) -> bytes:
    data = bytearray()
    deadline = time.monotonic() + TIMEOUT
    while len(data) < SAMPLE_BYTES and time.monotonic() < deadline:
        piece = response.read1(min(SAMPLE_BYTES - len(data), 8192))
        if not piece:
            break
        data.extend(piece)
    return bytes(data)


def _get_hls_segment(url: str, hosts: frozenset[str], *, edge: str | None = None, accept: str):
    """Fetch one HLS segment. Segment URLs may carry a signed token query, so the strict
    approved_stream() query ban is relaxed here while host/path stay bounded to the publisher."""
    parsed = urlsplit(url)
    if (parsed.scheme != "https" or parsed.fragment or not parsed.path.startswith("/")
            or (parsed.netloc not in hosts and not (edge and re.fullmatch(edge, parsed.netloc)))):
        raise ValueError("HLS segment outside the approved publisher stream")
    handler = _StreamRedirect(parsed.path, hosts, edge)
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}), handler)
    req = urllib.request.Request(url, headers={"User-Agent": AGENT, "Accept": accept})
    return opener.open(req, timeout=TIMEOUT)


def _parse_hls_manifest(text: str, base_url: str) -> list[str]:
    """Return segment URIs from an HLS media playlist, resolved against the manifest URL."""
    segments = []
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        segments.append(urljoin(base_url, line))
    return segments


def _probe_hls(station: DirectoryStation) -> tuple[bool, str]:
    """Verify an HLS stream by fetching its manifest, then decoding the first segment's audio."""
    publisher = PUBLISHERS[station.publisher]
    try:
        with _get(station.stream_url, publisher.hosts, edge=publisher.redirect_host,
                  accept="application/vnd.apple.mpegurl") as response:
            if response.headers.get_content_maintype() not in ("application", "audio", "video"):
                return False, "response was not an HLS playlist"
            raw = response.read(MAX_PAGE_BYTES + 1)
        if len(raw) > MAX_PAGE_BYTES:
            return False, "HLS manifest exceeded size limit"
        text = raw.decode("utf-8", "replace")
        if "#EXTM3U" not in text:
            return False, "manifest is not an HLS playlist"
        segments = _parse_hls_manifest(text, station.stream_url)
        if not segments:
            return False, "HLS manifest contained no segments"
        with _get_hls_segment(segments[0], publisher.hosts, edge=publisher.redirect_host,
                              accept="*/*") as segment_response:
            sample = _sample(segment_response)
        # FFmpeg only receives bounded bytes on a pipe; it cannot follow URLs or open a playlist.
        result = subprocess.run(
            ["ffmpeg", "-nostdin", "-v", "error", "-protocol_whitelist", "pipe",
             "-i", "pipe:0", "-map", "0:a:0", "-t", "1",
             "-ar", "8000", "-ac", "1", "-f", "s16le", "pipe:1"],
            input=sample, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=TIMEOUT, check=False,
        )
        if result.returncode == 0 and len(result.stdout) >= MIN_PCM_BYTES:
            return True, f"decoded {len(result.stdout)} PCM bytes (hls)"
        return False, "no usable decoded audio"
    except urllib.error.HTTPError as exc:
        return False, f"HTTP {exc.code}"
    except (OSError, ValueError, subprocess.TimeoutExpired) as exc:
        return False, f"{type(exc).__name__}: {exc}".splitlines()[0][:180]


def probe_station(station: DirectoryStation) -> tuple[bool, str]:
    if station.codec == "hls":
        return _probe_hls(station)
    publisher = PUBLISHERS[station.publisher]
    try:
        with _get(station.stream_url, publisher.hosts, edge=publisher.redirect_host, accept="audio/*") as response:
            if response.headers.get_content_maintype() not in ("audio", "application"):
                return False, "response was not an audio stream"
            sample = _sample(response)
        # FFmpeg only receives bounded bytes on a pipe; it can't follow URLs or open a playlist.
        result = subprocess.run(
            ["ffmpeg", "-nostdin", "-v", "error", "-protocol_whitelist", "pipe",
             "-f", station.codec, "-i", "pipe:0", "-map", "0:a:0", "-t", "1",
             "-ar", "8000", "-ac", "1", "-f", "s16le", "pipe:1"],
            input=sample, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=TIMEOUT, check=False,
        )
        if result.returncode == 0 and len(result.stdout) >= MIN_PCM_BYTES:
            return True, f"decoded {len(result.stdout)} PCM bytes ({station.codec})"
        return False, "no usable decoded audio"
    except urllib.error.HTTPError as exc:
        return False, f"HTTP {exc.code}"
    except (OSError, ValueError, subprocess.TimeoutExpired) as exc:
        return False, f"{type(exc).__name__}: {exc}".splitlines()[0][:180]


def discover_sr_links(page: str, base: Snapshot) -> list[dict]:
    """Report new canonical MP3 URLs on SR's official external-listening page as leads."""
    expression = r"https://live1\.sr\.se/[a-z0-9]+-mp3-96(?![a-zA-Z0-9_/?#%&.=\-])"
    published = set(re.findall(expression, html.unescape(page)))
    known = {station.stream_url for station in base.stations.values()}
    publisher = PUBLISHERS["sveriges-radio"]
    return [{"publisher": "sveriges-radio", "stream_url": url, "evidence_url": publisher.evidence_url,
             "action": "hold-permission" if publisher.release_hold else "research",
             "reason": publisher.release_hold} for url in sorted(published - known)]


def research_sr(base: Snapshot) -> list[dict]:
    url = PUBLISHERS["sveriges-radio"].evidence_url
    with _get(url, frozenset({"om.sverigesradio.se"}), accept="text/html") as response:
        page = response.read(MAX_PAGE_BYTES + 1)
    if len(page) > MAX_PAGE_BYTES:
        raise ValueError("publisher page exceeded its size limit")
    # Detect a changed or empty source instead of claiming there are no new stations.
    text = page.decode("utf-8")
    if "https://live1.sr.se/p1-mp3-96" not in html.unescape(text):
        raise ValueError("expected broadcaster URL is absent; inspect source before using these results")
    return discover_sr_links(text, base)


def _as_time(value: str) -> datetime:
    dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if dt.utcoffset() != timedelta(0):
        raise ValueError("review timestamps must be UTC")
    return dt


def make_review(base: Snapshot, *, check: Callable[[DirectoryStation], tuple[bool, str]],
                now: str, previous: dict | None = None, candidates: Snapshot | None = None) -> dict:
    checked = _as_time(now)
    prior: dict = {}
    prior_time = None
    if previous is not None:
        if previous.get("schema") != 1 or not isinstance(previous.get("checked_at"), str):
            raise ValueError("invalid previous review")
        prior_time = _as_time(previous["checked_at"])
        if prior_time >= checked:
            raise ValueError("previous report must be older than this check")
        for group in ("health", "proposals"):
            rows = previous.get(group, [])
            if not isinstance(rows, list):
                raise ValueError("invalid previous review rows")
            for row in rows:
                if (not isinstance(row, dict) or not isinstance(row.get("id"), str)
                        or not isinstance(row.get("stream_url"), str)):
                    raise ValueError("invalid previous review station")
                prior[row["id"], row["stream_url"]] = row

    def label(s: DirectoryStation) -> dict:
        source = PUBLISHERS[s.publisher]
        return {"id": s.id, "name": s.name, "publisher": s.publisher,
                "evidence_url": source.evidence_url, "stream_url": s.stream_url, "codec": s.codec}

    cache: dict[tuple[str, str], tuple[bool, str]] = {}

    def verify(s: DirectoryStation) -> dict:
        key = s.stream_url, s.codec
        if key not in cache:
            cache[key] = check(s)
        ok, detail = cache[key]
        old = prior.get((s.id, s.stream_url), {})
        failures = old.get("failed_checks", 0)
        if type(failures) is not int or failures < 0:
            raise ValueError("invalid prior failed check count")
        if ok:
            failures = 0
        elif failures == 0 or prior_time is None or checked - prior_time >= timedelta(days=1):
            failures += 1
        return {**label(s), "checked_at": now, "decodes_audio": ok, "detail": detail,
                "last_good_at": now if ok else old.get("last_good_at"), "failed_checks": failures,
                "action": "keep" if ok else "review-unavailable" if failures >= 2 else "retry"}

    health = [verify(s) for s in base.stations.values()]
    proposals = []
    active_urls = {s.stream_url: s.id for s in base.stations.values()}
    if candidates is not None:
        for s in candidates.stations.values():
            published = base.stations.get(s.id)
            location = asdict(candidates.locations[s.location])
            source = PUBLISHERS[s.publisher]
            if s == published and candidates.locations[s.location] == base.locations[s.location]:
                continue
            if source.release_hold:
                proposals.append({**label(s), "location": location, "action": "hold-permission",
                                  "reason": source.release_hold})
            elif s.stream_url in active_urls and active_urls[s.stream_url] != s.id:
                proposals.append({**label(s), "action": "exclude-duplicate"})
            elif published is not None and published.publisher != s.publisher:
                proposals.append({**label(s), "action": "hold-id-conflict"})
            else:
                row = verify(s)
                if row["decodes_audio"]:
                    row["action"] = "review-fix" if published else "review-add"
                row["location"] = location
                if published:
                    before = {**asdict(published), "location": asdict(base.locations[published.location])}
                    after = {**asdict(s), "location": location}
                    row["changes"] = {key: {"before": value, "after": after[key]}
                                      for key, value in before.items() if value != after[key]}
                proposals.append(row)
    return {"schema": 1, "checked_at": now, "active_snapshot_sha256": base.digest,
            "health": health, "proposals": proposals, "research": []}


def load_previous(path: Path) -> dict:
    with path.open("rb") as handle:
        raw = handle.read(MAX_SNAPSHOT_BYTES + 1)
    if len(raw) > MAX_SNAPSHOT_BYTES:
        raise ValueError("previous review exceeds size limit")
    data = json.loads(raw)
    if not isinstance(data, dict):
        raise ValueError("invalid previous review")
    return data


def report_paths(directory: Path) -> tuple[Path, Path | None]:
    """Use a fresh UTC filename and carry forward only this command's last report."""
    if directory.exists() and not directory.is_dir():
        raise ValueError(f"review directory is not a directory: {directory}")
    reports = sorted(p for p in directory.glob("review-*.json") if REPORT_FILENAME.fullmatch(p.name))
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    return directory / f"review-{stamp}.json", reports[-1] if reports else None


def write_report(path: Path, report: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    # Commit a complete file exclusively. A typo cannot replace a snapshot or a prior review.
    tmp = None
    try:
        with tempfile.NamedTemporaryFile("w", encoding="utf-8", dir=path.parent, delete=False) as handle:
            tmp = Path(handle.name)
            json.dump(report, handle, ensure_ascii=False, indent=2)
            handle.write("\n")
        os.link(tmp, path)
    finally:
        if tmp is not None:
            tmp.unlink(missing_ok=True)


def run_review(base: Snapshot, output: Path, *, candidates: Snapshot | None = None,
               previous: dict | None = None, discover: bool = False) -> dict:
    if output.exists():
        raise FileExistsError(f"review output already exists: {output}")
    if shutil.which("ffmpeg") is None:
        raise ValueError("catalog-review needs ffmpeg on PATH to verify decoded audio")
    now = datetime.now(timezone.utc).isoformat(timespec="microseconds").replace("+00:00", "Z")
    report = make_review(base, check=probe_station, now=now, previous=previous, candidates=candidates)
    if discover:
        try:
            staged = {s.stream_url for s in candidates.stations.values()} if candidates else set()
            report["research"] = [row for row in research_sr(base) if row["stream_url"] not in staged]
        except (OSError, ValueError) as exc:
            report["research_warning"] = f"Sveriges Radio source could not be verified: {exc}"
    write_report(output, report)
    return report