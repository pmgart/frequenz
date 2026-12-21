from datetime import date

import pytest

from frequenzradio.discovery import (
    Discovery,
    ancestors,
    binding,
    resolve,
    validate_triage,
)


def station(key, genres, country="US", **kw):
    return dict(
        id=key,
        genres=genres,
        country=country,
        country_id=country,
        tier="checked",
        url="https://invalid.example/" + key,
        language="English, Spanish",
        place_id=key,
        region=None,
        city="Port",
        **kw,
    )


def sample():
    return [
        station("a", "Classic-Rock, 80s"),
        station("b", "Pop Rock, Rock"),
        station("c", "Smooth Jazz", "CA"),
        station("d", "Soul, Funk & Blues"),
        station("e", "News & Talk, Oldies"),
        station("f", None),
    ]


def test_union_intersection_counts_and_partial():
    x = Discovery(sample())
    assert x.match({"genre": ["Rock", "Jazz"], "country": ["US"]}) == {"a", "b"}
    assert x.match({"genre": ["Pop", "Rock"]}) == {"a", "b"}
    assert x.match({"genre": "Classic Rock", "era": "1980s"}) == {"a"}
    assert x.match({"genre": "Classic-Rock"}) == {"a"}
    assert x.match({"language": "Spanish", "genre": "Jazz"}) == {"c"}
    assert x.counts("genre", {"genre": "Jazz", "country": "US"})["Rock"] == 2
    assert x.counts("genre", {"country": "US"})["Jazz"] == 0
    assert x.match({"genre": "Rock"}, {"b", "c"}) == {"b"}
    assert x.match({}, set()) == set()
    assert x.match({"city": ("Port", "CA")}) == {"c"}
    assert x.related("Rock", "Classic Rock") and not x.related("Jazz", "Rock")
    assert x.search("classic-rock") == x.search("Classic Rock") == {"a"}


def test_no_invented_claims():
    x = Discovery(sample())
    assert x.match({"collection": "Soul, Funk & Blues"}) == {"d"}
    assert not x.match({"genre": "Soul"}) and not x.match({"genre": "Funk & Blues"})
    assert x.match({"collection": "News & Talk"}) == {"e"}
    assert not x.match({"topic": "News"}) and not x.match({"programming": "Talk"})
    assert x.match({"format": "unknown"}) == set("abcdef")
    assert x.match({"programming": "Oldies"}) == {"e"}
    assert x.match({"genre": "Rock"}, reviewed=True) == set()
    with pytest.raises(ValueError):
        ancestors("x", {"x": {"y"}, "y": {"x"}})


def test_expiry_binding_rejection_and_triage():
    r = sample()[0]
    key = binding(r)
    assert key != binding(dict(r, url=r["url"] + "2"))
    assert key != binding(dict(r, id="sister"))
    assert key == binding(dict(r, tier="verified"))
    event = {"concept": "family.rock", "state": "accepted", "until": "2027-01-03"}
    assert resolve([event], date(2027, 1, 1)) == {"family.rock": "accepted"}
    assert resolve([event], date(2027, 1, 3)) == {"family.rock": "expired"}
    assert resolve([event, dict(event, state="rejected")], date(2027, 1, 1)) == {
        "family.rock": "rejected"
    }
    assert validate_triage("abstain", [], {"a"}) is None
    assert validate_triage("family.rock", ["a"], {"a"}) == "family.rock"
    for tag, refs in [("bogus", ["a"]), ("family.rock", ["z"]), ("family.rock", [])]:
        with pytest.raises(ValueError):
            validate_triage(tag, refs, {"a"})


def test_drilldown_unknown_collision_and_conflict():
    rows = sample()
    r = rows[0]
    decisions = {
        binding(r): {
            "family.rock": "rejected",
            "format.music": "accepted",
            "format.speech": "accepted",
        }
    }
    x = Discovery(rows, decisions=decisions)
    assert x.match({"genre": "Rock"}) == {"b"}
    assert x.match({"format": "unknown"}) == set("abcdef")
    assert x.match({"genre": "Classic Rock"}) == {"a"}
    assert x.match({"city": ("Port", "US", "", "a")}) == {"a"}
    assert x.match({"city": ("Port", "US", "", "stale")}) == set()
    assert x.match({"city": ("Port", "US")}) == set("abdef")
    assert x.match({"genre": "Classic Rock"}, reviewed=True) == set()
    x = Discovery(
        rows,
        decisions={
            binding(r): {"style.classic-rock": "accepted", "format.mixed": "accepted"}
        },
    )
    assert x.match({"genre": "Rock", "format": "mixed"}, reviewed=True) == {"a"}
    assert x.match({"genre": "Rock", "format": "music"}, reviewed=True) == set()


def test_reject_duplicate_station_and_invalid_filters():
    with pytest.raises(ValueError):
        Discovery(sample() + sample())
    with pytest.raises(ValueError):
        Discovery(sample()).match({"unexpected": "Jazz"})
