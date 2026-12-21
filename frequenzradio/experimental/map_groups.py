"""Private geographic overlay. Country anchors are not transmitter positions."""
from collections import defaultdict
from contextlib import closing
import json
from pathlib import Path
import sqlite3
from gi.repository import GLib
from ..bundle import ensure_review_history
from . import load_stations, screen
from .review_app import COUNTRIES


def history():
    return ensure_review_history(Path(GLib.get_user_state_dir()) / 'frequenz-catalog/experimental-review/reports.sqlite')


def revision():
    paths = (history(), Path(str(history()) + '-wal'), screen.PATH)
    def stamp(path):
        try:
            stat = path.stat()
            return stat.st_ino, stat.st_mtime_ns, stat.st_size
        except OSError:
            return None
    return tuple(map(stamp, paths))


def _get(row, key):
    try:
        return row[key]
    except (KeyError, IndexError):
        return None


def _place(key, city, region, country, lng, lat):
    named = city or region
    return dict(id=key, title=named or country, country=country if named else 'Country group',
                lng=lng, lat=lat, size=0, boost=not named)


def groups(tier_rows=()):
    anchors = json.loads(Path(__file__).with_name('anchors.json').read_bytes())
    with closing(sqlite3.connect(history().as_uri() + '?mode=ro', uri=True)) as db:
        db.execute('BEGIN')
        hidden = {sid for sid, in db.execute('SELECT station FROM reports WHERE hidden=1')}
        marks = dict(db.execute('SELECT station, disposition FROM impressions'))
    states = screen.results()
    # 0.5.1: the Checked tier holds the fresher, cleaned location of its stations (city area, region or country).
    tier = {row['id']: row for row in tier_rows}
    places, buckets = {}, defaultdict(list)
    for row in load_stations():
        sid, code = row['id'], row['country']
        if sid in hidden or marks.get(sid) == 'skipped':
            continue
        kept = marks.get(sid) == 'kept'
        if row.get('batch') == 'metadata-2485':
            if not screen.can_listen(row, states):
                continue
        elif not kept:
            continue
        country = COUNTRIES.get(code, code)
        placed = tier.get(sid)
        if placed is not None:
            key, city, lon, lat = placed['place_id'], placed['city'], placed['lng'], placed['lat']
            region = _get(placed, 'region') if key.startswith('beta:region:') else None
            approximate = bool(placed['approximate'])
        else:
            city_key = code + ':' + (row.get('city') or '')
            city = row['city'] if city_key in anchors['cities'] else None
            key = 'beta:' + (city_key if city else code)
            lon, lat = anchors['cities'][city_key] if city else anchors['countries'][code]
            if row.get('geo') and not city:
                m = row['geo']
                city = m['city']
                key = 'beta:geo:' + str(m['gid'])
                lon, lat = m['lng'], m['lat']
            region, approximate = None, bool(row.get('geo'))
        if key not in places:
            places[key] = _place(key, city, region, country, lon, lat)
        places[key]['size'] += 1
        buckets[key].append(dict(id=sid, title=row['name'], place_id=key,
                                 place_title=city or region, country=country,
                                 badge='OK' if kept else 'Audio passed', approximate=approximate))
    # Checked tier (schema 2): stations outside the pinned overlay get their own city-area, region or country marker.
    seen = {r['id'] for bucket in buckets.values() for r in bucket}
    for row in tier_rows:
        sid = row['id']
        if sid in seen or sid in hidden:
            continue
        key, city, country = row['place_id'], row['city'], row['country']
        region = _get(row, 'region') if key.startswith('beta:region:') else None
        if key not in places:
            places[key] = _place(key, city, region, country, row['lng'], row['lat'])
        places[key]['size'] += 1
        buckets[key].append(dict(id=sid, title=row['title'], place_id=key, place_title=city or region, country=country,
                                 badge='Checked', approximate=bool(row['approximate'])))
    for bucket in buckets.values():
        bucket.sort(key=lambda r: (r['title'].casefold(), r['id']))
    return list(places.values()), dict(buckets)

def combine(base, extra, buckets):
    # Share a dot with an existing city, but never mix the playback queues.
    result = [dict(p) for p in base]
    for native in result:
        if native['id'].startswith('country-'):
            native.update(title=native['country'], country='Country group', boost=True)
    for p in extra:
        native = next((v for v in result if not v['id'].startswith('beta:')
                       and v['country'] == p['country'] and v['title'].casefold() == p['title'].casefold()
                       and abs(v['lat'] - p['lat']) < .2 and abs(v['lng'] - p['lng']) < .25), None)
        if not native:
            result.append(p)
            continue
        native['size'] += p['size']
        group = buckets.pop(p['id'])
        for station in group:
            station['place_id'] = native['id']
        buckets.setdefault(native['id'], []).extend(group)
    return result