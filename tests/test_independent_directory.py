"""The independent starter catalog must work offline on a fresh install."""

import json
import socket
import sqlite3
from contextlib import closing

import pytest

from frequenzradio.cli import main
from frequenzradio import directory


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
    old = tmp_path / "frequenz" / "catalog.sqlite"
    old.parent.mkdir()
    old.write_bytes(b"old catalog placeholder")

    assert main(["search", "zurich"]) == 0
    assert "Radio Swiss Pop" in capsys.readouterr().out
    assert old.read_bytes() == b"old catalog placeholder"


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
