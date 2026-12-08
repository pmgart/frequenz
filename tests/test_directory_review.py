"""The maintainer reports changes; probe results alone never authorize a catalog edit."""

import json
from dataclasses import replace

from frequenzradio.directory import bundled_snapshot


def test_a_failed_recheck_remembers_last_good_result():
    from frequenzradio.directory_review import make_review

    base = bundled_snapshot()
    first = make_review(base, check=lambda s: (True, "decoded audio"), now="2026-10-01T10:00:00Z")
    second = make_review(base, previous=first, check=lambda s: (False, "timeout"),
                         now="2026-11-01T10:00:00Z")
    station = next(row for row in second["health"] if row["id"] == "kexp")
    assert station["action"] == "retry"
    assert station["last_good_at"] == "2026-10-01T10:00:00Z"
    assert station["failed_checks"] == 1
    third = make_review(base, previous=second, check=lambda s: (False, "timeout"),
                        now="2026-12-01T10:00:00Z")
    assert {row["action"] for row in third["health"]} == {"review-unavailable"}
    assert len(third["health"]) == len(base.stations)


def test_duplicate_candidate_url_is_not_probed_or_promoted():
    from frequenzradio.directory_review import make_review

    base = bundled_snapshot()
    original = base.stations["kexp"]
    duplicate = replace(original, id="copy-kexp")
    candidates = replace(base, stations={duplicate.id: duplicate})
    probes = []

    def check(station):
        probes.append(station.id)
        return True, "decoded audio"

    report = make_review(base, candidates=candidates, check=check, now="2026-12-01T10:00:00Z")
    assert len(report["proposals"]) == 1
    assert report["proposals"][0]["action"] == "exclude-duplicate"
    assert duplicate.id not in probes


def test_research_surfaces_unlisted_sr_urls_not_alternate_bitrates(monkeypatch):
    from frequenzradio import directory_review
    from frequenzradio.directory import DirectoryStation
    from frequenzradio.directory_review import discover_sr_links

    # Exercise the hold mechanism with an explicitly held publisher record,
    # independent of which production publishers are currently on hold.
    held = dict(directory_review.PUBLISHERS)
    held["sveriges-radio"] = replace(held["sveriges-radio"],
                                     release_hold="written permission required before release")
    monkeypatch.setattr(directory_review, "PUBLISHERS", held)

    base = bundled_snapshot()
    known = DirectoryStation("sr-known", "P4 Malmöhus", next(iter(base.locations)), "sveriges-radio",
                             "https://live1.sr.se/p4malm-mp3-96", "mp3")
    base = replace(base, stations={known.id: known})

    page = '''<a href="https://live1.sr.se/p4malm-mp3-96">existing</a>
        <p>https://live1.sr.se/p4blek-mp3-96 (97 kbps)</p>
        <a href="https://live1.sr.se/p4blek-mp3-96">duplicate</a>
        https://live1.sr.se/p4blek-aac-128 <a href="http://live1.sr.se/unsafe-mp3-96">unsafe</a>'''
    result = discover_sr_links(page, base)
    assert [row["stream_url"] for row in result] == ["https://live1.sr.se/p4blek-mp3-96"]
    assert result[0]["action"] == "hold-permission"


def test_catalog_review_cli_writes_report_only(tmp_path, monkeypatch):
    from frequenzradio.cli import main
    from frequenzradio import directory_review

    monkeypatch.setenv("XDG_DATA_HOME", str(tmp_path / "app-data"))
    monkeypatch.setattr(directory_review.shutil, "which", lambda name: "/fixture/ffmpeg")
    monkeypatch.setattr(directory_review, "probe_station", lambda s: (True, "decoded audio"))
    out = tmp_path / "review.json"
    assert main(["catalog-review", "--output", str(out)]) == 0
    report = json.loads(out.read_text())
    assert len(report["health"]) == len(bundled_snapshot().stations)
    assert not (tmp_path / "app-data").exists()


def test_candidate_on_permission_hold_is_reported_without_probing(monkeypatch):
    from frequenzradio import directory_review
    from frequenzradio.directory import DirectoryStation
    from frequenzradio.directory_review import make_review

    # Exercise the hold mechanism with an explicitly held publisher record,
    # independent of which production publishers are currently on hold.
    held = dict(directory_review.PUBLISHERS)
    held["sveriges-radio"] = replace(held["sveriges-radio"],
                                     release_hold="written permission required before release")
    monkeypatch.setattr(directory_review, "PUBLISHERS", held)

    base = bundled_snapshot()
    location = next(iter(base.locations))
    station = DirectoryStation("sr-candidate", "P4 Stockholm", location, "sveriges-radio",
                               "https://live1.sr.se/p4sth-mp3-96", "mp3")
    candidates = replace(base, stations={station.id: station})
    probes = []

    def check(s):
        probes.append(s.id)
        return True, "decoded audio"

    report = make_review(base, check=check, candidates=candidates, now="2026-12-01T10:00:00Z")
    proposal, = report["proposals"]
    assert proposal["action"] == "hold-permission"
    assert proposal["reason"]
    assert station.id not in probes


def test_review_reports_before_and_after_for_a_stream_update():
    from frequenzradio.directory_review import make_review

    base = bundled_snapshot()
    kexp = base.stations["kexp"]
    alternate = replace(kexp, stream_url="https://kexp.streamguys1.com/kexp160.aac")
    candidates = replace(base, stations={kexp.id: alternate})
    report = make_review(base, check=lambda s: (True, "decoded"), candidates=candidates,
                         now="2026-12-01T10:00:00Z")
    proposal, = report["proposals"]
    assert proposal["action"] == "review-fix"
    assert proposal["changes"]["stream_url"] == {"before": kexp.stream_url, "after": alternate.stream_url}


def test_catalog_review_directory_automatically_keeps_last_good_result(tmp_path, monkeypatch):
    from frequenzradio.cli import main
    from frequenzradio import directory_review

    monkeypatch.setenv("XDG_DATA_HOME", str(tmp_path / "app-data"))
    monkeypatch.setattr(directory_review.shutil, "which", lambda name: "/fixture/ffmpeg")
    monkeypatch.setattr(directory_review, "probe_station", lambda s: (True, "decoded audio"))
    report_dir = tmp_path / "reviews"
    args = ["catalog-review", "--report-dir", str(report_dir)]
    assert main(args) == 0
    first_path, = report_dir.glob("review-*.json")
    first = json.loads(first_path.read_text())

    monkeypatch.setattr(directory_review, "probe_station", lambda s: (False, "timeout"))
    assert main(args) == 0
    paths = sorted(report_dir.glob("review-*.json"))
    assert len(paths) == 2 and paths[0] == first_path
    second = json.loads(paths[1].read_text())
    assert {row["last_good_at"] for row in second["health"]} == {first["checked_at"]}
    assert {row["action"] for row in second["health"]} == {"retry"}
    assert not (tmp_path / "app-data").exists()