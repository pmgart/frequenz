"""The independent starter catalog must work offline on a fresh install."""

import hashlib
import json
import socket
import sqlite3
from contextlib import closing

import pytest

from frequenzradio.cli import main
from frequenzradio import directory


def test_catalog_export_can_be_verified_offline_without_touching_app_data(tmp_path, monkeypatch, capsys):
    snapshot = directory.asset("stations.json")
    provenance = tmp_path / "provenance.json"
    provenance.write_text(json.dumps({
        "schema": 1,
        "snapshot_sha256": hashlib.sha256(snapshot.read_bytes()).hexdigest(),
        "stations": [{"station_id": s.id, "publisher_evidence_url": directory.PUBLISHERS[s.publisher].evidence_url,
                      "scope": "Fixture: reviewed public playback reference"}
                     for s in directory.bundled_snapshot().stations.values()],
    }))
    app_data = tmp_path / "not-app-data"
    monkeypatch.setenv("XDG_DATA_HOME", str(app_data))
    blocked = tmp_path / "do-not-touch.sqlite"
    blocked.write_bytes(b"not part of this verification")
    monkeypatch.setenv("FREQUENZ_CATALOG", str(blocked))

    def no_network(*args, **kwargs):
        raise AssertionError("catalog export verification must be offline")

    monkeypatch.setattr(socket.socket, "connect", no_network)
    assert main(["catalog-verify-export", str(snapshot), str(provenance)]) == 0
    output = capsys.readouterr().out
    assert "4 stations, 3 places, 4 indexed stations" in output
    assert "matches the bundled snapshot" in output
    assert blocked.read_bytes() == b"not part of this verification"
    assert not app_data.exists()


def test_catalog_export_reports_an_extra_station_without_adding_it_to_beta(tmp_path, monkeypatch, capsys):
    bundled = directory.asset("stations.json")
    draft = json.loads(bundled.read_bytes())
    extra = {**draft["stations"][0], "id": "fixture-only", "name": "Fixture station"}
    extra["stream_url"] += "-fixture"
    draft["stations"].append(extra)
    snapshot = tmp_path / "stations.json"
    snapshot.write_text(json.dumps(draft))
    provenance = tmp_path / "provenance.json"
    records = [{"station_id": s["id"], "publisher_evidence_url": directory.PUBLISHERS[s["publisher"]].evidence_url,
                "scope": "Fixture: no external verification"} for s in draft["stations"]]
    provenance.write_text(json.dumps({"schema": 1, "snapshot_sha256": hashlib.sha256(snapshot.read_bytes()).hexdigest(),
                                      "stations": records}))
    monkeypatch.delenv("FREQUENZ_CATALOG", raising=False)
    monkeypatch.setenv("XDG_DATA_HOME", str(tmp_path / "app"))
    assert main(["catalog-verify-export", str(snapshot), str(provenance)]) == 0
    output = capsys.readouterr().out
    assert "5 stations, 3 places, 5 indexed stations" in output
    assert "1 added, 0 changed, 0 removed" in output
    assert main(["search", "Fixture station"]) == 0
    assert "no matches" in capsys.readouterr().out


@pytest.mark.parametrize("bad_export, expected_error", [
    ("digest", "does not match the snapshot SHA-256"),
    ("missing", "cover exactly the snapshot station IDs"),
    ("duplicate", "duplicate library provenance"),
    ("blank scope", "missing inclusion scope"),
    ("held publisher", "cannot be bundled"),
])
def test_catalog_export_rejects_untraceable_or_held_records(tmp_path, monkeypatch, capsys, bad_export, expected_error):
    from dataclasses import replace

    snapshot = directory.asset("stations.json")
    stations = directory.bundled_snapshot().stations.values()
    records = [{"station_id": s.id, "publisher_evidence_url": directory.PUBLISHERS[s.publisher].evidence_url,
                "scope": "Reviewed in fixture"} for s in stations]
    digest = hashlib.sha256(snapshot.read_bytes()).hexdigest()
    if bad_export == "digest":
        digest = "0" * 64
    elif bad_export == "missing":
        records.pop()
    elif bad_export == "duplicate":
        records.append(records[0])
    elif bad_export == "blank scope":
        records[0]["scope"] = "  "
    else:
        monkeypatch.setitem(directory.PUBLISHERS, "kexp", replace(directory.PUBLISHERS["kexp"], release_hold="test hold"))
    provenance = tmp_path / "provenance.json"
    provenance.write_text(json.dumps({"schema": 1, "snapshot_sha256": digest, "stations": records}))
    assert main(["catalog-verify-export", str(snapshot), str(provenance)]) == 1
    assert expected_error in capsys.readouterr().err


def test_fresh_install_finds_bundled_station_without_network(tmp_path, monkeypatch, capsys):
    monkeypatch.delenv("FREQUENZ_CATALOG", raising=False)
    monkeypatch.setenv("XDG_DATA_HOME", str(tmp_path))

    def no_network(*args, **kwargs):
        raise AssertionError("local search must not use the network")

    monkeypatch.setattr(socket.socket, "connect", no_network)
    assert main(["search", "zurich"]) == 0
    assert "Radio Swiss Pop" in capsys.readouterr().out


def test_fresh_install_leaves_legacy_catalog_untouched(tmp_path, monkeypatch, capsys):
    monkeypatch.delenv("FREQUENZ_CATALOG", raising=False)
    monkeypatch.setenv("XDG_DATA_HOME", str(tmp_path))
    stable = tmp_path / "frequenz"
    stable.mkdir()
    files = {"catalog.sqlite": b"old catalog", "station-directory.sqlite": b"stable stations",
             "state.json": b"stable settings"}
    for name, contents in files.items():
        (stable / name).write_bytes(contents)

    assert main(["search", "zurich"]) == 0
    assert "Radio Swiss Pop" in capsys.readouterr().out
    assert {path.name: path.read_bytes() for path in stable.iterdir()} == files
    assert (tmp_path / "frequenz-beta" / "station-directory.sqlite").is_file()


@pytest.mark.parametrize("command", ["stats", "doctor"])
def test_explicit_legacy_path_is_rejected_without_writing(tmp_path, monkeypatch, capsys, command):
    monkeypatch.setenv("XDG_DATA_HOME", str(tmp_path / "app-data"))
    legacy = tmp_path / "old-custom.sqlite"
    with closing(sqlite3.connect(legacy)) as conn, conn:
        conn.execute("CREATE TABLE favorites (station_id TEXT PRIMARY KEY, added_at TEXT NOT NULL)")
        conn.execute("INSERT INTO favorites VALUES (?, ?)", ("old-id", "2026-10-01"))
    before = legacy.read_bytes()
    monkeypatch.setenv("FREQUENZ_CATALOG", str(legacy))

    assert main([command]) == 1
    captured = capsys.readouterr()
    assert "legacy catalog" in captured.out + captured.err
    assert legacy.read_bytes() == before


def test_bundled_snapshot_rejects_a_publisher_on_permission_hold(tmp_path, monkeypatch):
    fixture = json.loads(directory.asset("stations.json").read_text())
    fixture["stations"] = [{"id": "sr-candidate", "name": "P4 Stockholm",
                            "location": fixture["locations"][0]["id"], "publisher": "sveriges-radio",
                            "stream_url": "https://live1.sr.se/p4sth-mp3-96", "codec": "mp3"}]
    path = tmp_path / "stations.json"
    path.write_text(json.dumps(fixture))
    monkeypatch.setattr(directory, "asset", lambda name: path)
    # Exercise the hold mechanism with an explicitly held publisher record,
    # independent of which production publishers are currently on hold.
    from dataclasses import replace
    held = dict(directory.PUBLISHERS)
    held["sveriges-radio"] = replace(held["sveriges-radio"],
                                     release_hold="written permission required before release")
    monkeypatch.setattr(directory, "PUBLISHERS", held)

    with pytest.raises(ValueError, match="Sveriges Radio.*permission"):
        directory.bundled_snapshot()
