"""The packaged Beta reads its bundled station data; launcher settings and private files win."""

import json
import sqlite3
from pathlib import Path

from frequenzradio import bundle
from frequenzradio.bundle import apply_bundled_defaults, beta_data_dir, ensure_review_history, prefer_private

DATA = beta_data_dir()

def test_bundled_files_are_present_and_match_the_manifest():
    import hashlib

    lines = (DATA / "MANIFEST.sha256").read_text(encoding="utf-8").splitlines()
    names = set()
    for line in lines:
        digest, name = line.split(None, 1)
        names.add(name)
        assert hashlib.sha256((DATA / name).read_bytes()).hexdigest() == digest, name
    assert names == {"verified.json", "checked-tier.sqlite", "reviews.sqlite", "audit-status.json", "review-history.sqlite"}

def test_bundled_sqlite_files_open_read_only_without_wal():
    for name in ("checked-tier.sqlite", "reviews.sqlite", "review-history.sqlite"):
        head = (DATA / name).read_bytes()[:20]
        assert head[18:20] == b"\x01\x01", f"{name} must use a rollback journal"
    tier = sqlite3.connect((DATA / "checked-tier.sqlite").as_uri() + "?mode=ro", uri=True)
    assert tier.execute("select value from meta where key='tier'").fetchone()[0] == "checked"
    assert tier.execute("select count(*) from stations").fetchone()[0] == 4933
    reviews = sqlite3.connect((DATA / "reviews.sqlite").as_uri() + "?mode=ro", uri=True)
    assert {r[0] for r in reviews.execute("select name from sqlite_master where type='table'")} == {"meta", "decision"}

def test_defaults_point_at_the_bundled_data_and_a_user_cache(tmp_path, monkeypatch):
    monkeypatch.setenv("XDG_DATA_HOME", str(tmp_path))
    env = {}
    assert apply_bundled_defaults(env) is True
    assert Path(env["FREQUENZ_LOCAL_DIRECTORY"]) == DATA / "verified.json"
    assert Path(env["FREQUENZ_CHECKED"]) == DATA / "checked-tier.sqlite"
    assert Path(env["FREQUENZ_CATALOG"]) == tmp_path / "frequenz-beta" / "local-station-index.sqlite"
    assert json.loads((DATA / "verified.json").read_text(encoding="utf-8"))["stations"]

def test_a_launcher_directory_wins_over_the_bundled_data():
    env = {"FREQUENZ_LOCAL_DIRECTORY": "/elsewhere/verified.json", "FREQUENZ_CHECKED": "/elsewhere/tier.sqlite"}
    assert apply_bundled_defaults(env) is False
    assert env == {"FREQUENZ_LOCAL_DIRECTORY": "/elsewhere/verified.json", "FREQUENZ_CHECKED": "/elsewhere/tier.sqlite"}

def test_private_workstation_files_win_over_bundled_copies(tmp_path):
    private = tmp_path / "status.json"
    assert prefer_private(private, "audit-status.json") == DATA / "audit-status.json"
    private.write_text("{}", encoding="utf-8")
    assert prefer_private(private, "audit-status.json") == private

def test_bundled_audit_status_matches_the_screen_pin():
    from frequenzradio.experimental import screen

    status = json.loads((DATA / "audit-status.json").read_text(encoding="utf-8"))
    assert status["pin"] == screen.PIN
    assert sum(1 for v in status["rows"].values() if v == "pass") > 0

def test_bundled_review_layer_loads(monkeypatch):
    from frequenzradio import discovery

    reviews = discovery.load_reviews(DATA / "reviews.sqlite")
    assert len(reviews) > 0

def test_review_history_is_seeded_once_and_never_overwritten(tmp_path):
    path = tmp_path / "state" / "frequenz-catalog" / "experimental-review" / "reports.sqlite"
    assert ensure_review_history(path) == path
    db = sqlite3.connect(path)
    assert db.execute("select count(*), sum(hidden), sum(note != '') from reports").fetchone() == (18, 18, 0)
    kept = db.execute("select count(*) from impressions where disposition='kept'").fetchone()[0]
    assert kept > 0
    db.execute("insert into impressions values ('exp-tester', 'skipped')")
    db.commit()
    db.close()
    ensure_review_history(path)  # a second start keeps the tester's own marks
    db = sqlite3.connect(path)
    assert db.execute("select disposition from impressions where station='exp-tester'").fetchone() == ("skipped",)
    assert db.execute("select count(*) from impressions").fetchone()[0] == kept + 5
    db.close()


def test_review_history_without_a_seed_starts_empty(tmp_path, monkeypatch):
    monkeypatch.setattr(bundle, "bundled", lambda name: None)
    path = tmp_path / "reports.sqlite"
    bundle.ensure_review_history(path)
    db = sqlite3.connect(path)
    assert db.execute("select count(*) from reports").fetchone() == (0,)
    assert db.execute("select count(*) from impressions").fetchone() == (0,)
    db.close()
