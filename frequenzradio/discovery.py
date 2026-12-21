"""One station-identity index for the private tuner, map, counts and review tools."""

import hashlib
import json
import logging
import sqlite3
import unicodedata
from collections import defaultdict
from contextlib import closing
from datetime import date
from pathlib import Path

from .bundle import prefer_private
from .genres import GENRES
from .vocabulary import ALIASES, PARENTS, TERMS, VERSION

RULES = "1.0.0"
SIDECAR = prefer_private(
    Path.home() / ".local/state/frequenz-catalog/beta-500/classification/current.sqlite",
    "reviews.sqlite",
)
NAMES = {
    "genre": "Music",
    "format": "Listen to",
    "country": "Country",
    "region": "Region",
    "city": "City",
    "language": "Language",
    "topic": "Topic",
    "programming": "Programming",
    "era": "Era",
    "collection": "Collections",
    "tier": "Status",
    "legacy": "Other original labels",
}
FORMAT = {
    "music": "Music-led",
    "speech": "Speech-led",
    "mixed": "Mixed",
    "unknown": "Unknown",
}


def norm(value):
    return " ".join(unicodedata.normalize("NFKC", value).casefold().split())


def digest(value):
    return hashlib.sha256(
        json.dumps(value, sort_keys=True, ensure_ascii=False).encode()
    ).hexdigest()


def binding(row):
    return digest([row["id"], row["country_id"], row["url"]])


def ancestors(key, graph, seen=()):
    if key in seen:
        raise ValueError("Cycle at " + key)
    return {key}.union(
        *(ancestors(k, graph, seen + (key,)) for k in graph.get(key, ()))
    )


CLOSURE = {k: ancestors(k, PARENTS) for k in TERMS}
LOOKUP = {norm(label): k for k, (_, label) in TERMS.items()}
LOOKUP.update({norm(a): k for a, k in ALIASES.items()})
if any(
    TERMS[p][0] != "genre" or TERMS[k][0] != "genre"
    for k in PARENTS
    for p in PARENTS[k]
):
    raise ValueError("Only music can inherit")


def resolve(events, today):
    result = {}
    for event in events:
        key = event["concept"]
        if key not in TERMS or event["state"] not in (
            "accepted",
            "rejected",
            "conflict",
        ):
            raise ValueError("Invalid review")
        result[key] = (
            event["state"] if date.fromisoformat(event["until"]) > today else "expired"
        )
    return result


def validate_triage(concept, refs, allowed):
    if concept == "abstain" and not refs:
        return None
    if concept not in TERMS or not refs or not set(refs) <= set(allowed):
        raise ValueError("Ungrounded suggestion")
    return concept  # never a decision


def original(row):
    # Joined display data has one known comma-bearing label; preserve the atomic array too.
    raw = (row["genres"] or "").replace("Soul, Funk & Blues", "Soul-Funk-Blues")
    return set(GENRES.get(row["id"], ())) | {
        s.strip() for s in raw.split(",") if s.strip()
    }


def lexical(row):
    for text in sorted(original(row)):
        key = LOOKUP.get(norm(text))
        # Never route a stray format word in the genre column to listening balance.
        if key and TERMS[key][0] != "format":
            yield key


def load_reviews(path=SIDECAR):
    if not path.is_file():
        return {}
    try:
        with closing(
            sqlite3.connect(path.as_uri() + "?mode=ro&immutable=1", uri=True)
        ) as db:
            db.row_factory = sqlite3.Row
            if (
                dict(db.execute("select key,value from meta")).get("version")
                != VERSION + "/" + RULES
            ):
                raise ValueError("Sidecar version mismatch")
            events = defaultdict(list)
            for e in db.execute(
                "select binding,concept,state,until from decision order by seq"
            ):
                events[e["binding"]].append(e)
            return {k: resolve(v, date.today()) for k, v in events.items()}
    except (sqlite3.Error, ValueError, OSError, TypeError):
        logging.getLogger(__name__).exception(
            "Review layer unavailable; original discovery only"
        )
        return {}


class Discovery:
    def __init__(self, rows, facets=(), decisions=None):
        self.rows = {}
        for r in rows:
            if not r["id"] or r["id"] in self.rows:
                raise ValueError("Missing or duplicate service ID")
            self.rows[r["id"]] = r
        self.ids = set(self.rows)
        self.index = {False: defaultdict(dict), True: defaultdict(dict)}
        for idx in self.index.values():
            idx["format"] = {key: set() for key in FORMAT}
        self.words = {False: defaultdict(set), True: defaultdict(set)}
        extra = defaultdict(list)
        for sid, facet, label in facets:
            extra[sid].append((facet, label))
        decisions = decisions or {}

        def place_key(r):
            place = r["place_id"] or ""
            return place.replace("beta:geo:", "geo-", 1)

        places = defaultdict(lambda: defaultdict(set))
        for row in self.rows.values():
            if row["city"]:
                places[row["city"], row["country"]][place_key(row)].add(
                    row["region"] or ""
                )
        for sid, row in self.rows.items():
            review = decisions.get(binding(row), {})
            accepted = {k for k, v in review.items() if v == "accepted"}
            legacy = set(lexical(row)) - review.keys()
            fixed = [("country", row["country"]), ("tier", row["tier"].capitalize())]
            fixed.extend(
                ("language", v.strip()) for v in (row["language"] or "").split(",")
            )
            for f in ("region", "city"):
                if row[f]:
                    place = (row[f], row["country"])
                    if f == "city" and len(places[place]) > 1:
                        pid = place_key(row)
                        region = min(places[place][pid] - {""}, default="")
                        place += (region, pid)
                    fixed.append((f, place))
            for f, v in extra[sid]:
                if f == "language":
                    fixed.append((f, v))
                elif f in ("format", "topic"):
                    k = LOOKUP.get(norm(v))
                    if k and TERMS[k][0] == f and k not in review:
                        legacy.add(k)
            for strict in (False, True):
                keys = set(accepted) if strict else accepted | legacy
                if any(TERMS[k][0] == "format" for k in accepted):
                    keys = {k for k in keys if TERMS[k][0] != "format" or k in accepted}
                if sum(TERMS[k][0] == "format" for k in keys) != 1:
                    keys = {k for k in keys if TERMS[k][0] != "format"}
                    self.add(strict, "format", "unknown", sid)
                for key in keys:
                    for parent in CLOSURE[key]:
                        if parent not in review or parent in accepted:
                            self.add(strict, *TERMS[parent], sid)
                for f, v in fixed:
                    if v:
                        self.add(strict, f, v, sid)
                if not strict:
                    for term in original(row):
                        if norm(term) not in LOOKUP and norm(term) != "funk & blues":
                            self.add(False, "legacy", term, sid)
        for strict in (False, True):
            for alias, key in ALIASES.items():
                facet, label = TERMS[key]
                self.words[strict][norm(alias)].update(
                    self.index[strict][facet].get(label, ())
                )

    def add(self, strict, facet, label, sid):
        self.index[strict][facet].setdefault(label, set()).add(sid)
        if isinstance(label, str) and facet not in ("tier", "format"):
            self.words[strict][norm(label)].add(sid)

    def options(self, facet):
        return tuple(sorted(self.index[False][facet], key=lambda v: str(v).casefold()))

    def search(self, text, reviewed=False):
        return self.words[reviewed].get(norm(text), set())

    def related(self, parent, child):
        a, b = LOOKUP.get(norm(parent)), LOOKUP.get(norm(child))
        return a != b and a in CLOSURE.get(b, ())

    def match(self, filters, scope=None, reviewed=False):
        ids = self.ids.copy() if scope is None else self.ids & scope
        for f, values in filters.items():
            if f not in NAMES:
                raise ValueError("Unknown facet: " + f)
            if not values:
                continue
            options = self.index[reviewed][f]
            group = set()
            for value in (
                values if isinstance(values, (list, set, frozenset)) else [values]
            ):
                if f in ("city", "region") and value not in options:
                    for place, sids in options.items():
                        if value == place[:2] or value == place[0]:
                            group.update(sids)
                else:
                    if isinstance(value, str):
                        k = LOOKUP.get(norm(value))
                        if k and TERMS[k][0] == f:
                            value = TERMS[k][1]
                    group.update(options.get(value, ()))
            ids.intersection_update(group)
        return ids

    def counts(self, facet, filters, scope=None, reviewed=False):
        base = self.match(
            {f: v for f, v in filters.items() if f != facet}, scope, reviewed
        )
        options = self.index[reviewed][facet]
        return {
            key: len(base.intersection(options.get(key, ())))
            for key in self.index[False][facet]
        }
