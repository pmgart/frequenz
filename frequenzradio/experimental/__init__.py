"""Private Beta only: experimental streams in separate review cohorts."""
from pathlib import Path
import hashlib
import sqlite3
from contextlib import closing
import json
from gi.repository import GLib
from ..bundle import ensure_review_history
from .review_app import ReviewWindow
from .review_store import AUDIO, Reports, endpoint

ROOT = Path(__file__).resolve().parent
BATCH_SHA256 = '4def12fdd301a1d43e54da5646ac5f021dd688d7d80ae2e6b7a579b7ae3e27f7'



CITY_PIN = 'ce88ec6850f2586034a6b03b779a9abb02f6939a482ece29ed3d97796899494d'

def enrich(rows, raw):
    import math
    from .screen import PIN
    if hashlib.sha256(raw).hexdigest() != CITY_PIN:
        return
    data = json.loads(raw)
    if data['batch'] != BATCH_SHA256 or data['pin'] != PIN:
        return
    for row in rows:
        m = data['rows'].get(row['id'])
        if m is None or row.get('city'):
            continue
        if (row['country'] == m['country'] and row['refs'][0][1] == m['source']
                and hashlib.sha256(row['url'].encode()).hexdigest() == m['url_hash']
                and isinstance(m['gid'], int) and 0 < len(m['city']) < 90 and m['city'].isprintable()
                and math.isfinite(m['lng']) and -180 <= m['lng'] <= 180
                and math.isfinite(m['lat']) and -90 <= m['lat'] <= 90):
            row.update(city=m['city'], geo=m)


PROMOTED = {'exp-1412': 'https://libretime.domusradio.com/icecast/main', 'exp-1447': 'https://listen.ebiblefellowship.org/mp3', 'exp-1685': 'https://lyd.radiosunnmore.no/sunnmore_hq', 'exp-2377': 'https://radio.edmateo.site/live', 'exp-3215': 'https://stream.clubfm.de/clubfm.mp3', 'exp-3223': 'https://stream.deep1.ru/deep1mp3', 'exp-3271': 'https://stream.frequencehit.com/frequencehit.mp3', 'exp-3288': 'https://stream.jetliferadio.com/stream', 'exp-3303': 'https://stream.latinastereo.com/proxy/latina/stream', 'exp-4286': 'https://stream1.inthemixradio.de/stream/inthemixradio/stream'}
DETAILS = {'exp-1412': {'language_display': 'Serbian', 'codec': 'mp3', 'listed_bitrate': 256, 'source_name': 'Domus Radio'}, 'exp-1447': {'language_display': 'English', 'codec': 'mp3', 'listed_bitrate': 128, 'source_name': 'eBible Fellowship'}, 'exp-1685': {'language_display': 'Norwegian', 'codec': 'mp3', 'listed_bitrate': 192, 'source_name': 'Radio Sunnmøre'}, 'exp-2377': {'language_display': 'English, Spanish', 'codec': 'mp3', 'listed_bitrate': 128, 'source_name': "EdMateo's Radio"}, 'exp-3215': {'language_display': 'German', 'codec': 'mp3', 'listed_bitrate': 192, 'source_name': 'Club FM Bamberg'}, 'exp-3223': {'language_display': 'Russian', 'codec': 'mp3', 'listed_bitrate': 128, 'source_name': 'Deep One'}, 'exp-3271': {'language_display': 'English, French', 'codec': 'mp3', 'listed_bitrate': 192, 'source_name': 'Fréquence Hit'}, 'exp-3288': {'language_display': 'English', 'codec': 'mp3', 'listed_bitrate': 128, 'source_name': 'Jet Life Radio'}, 'exp-3303': {'language_display': 'Spanish', 'codec': 'mp3', 'listed_bitrate': 128, 'source_name': 'Latina Stereo'}, 'exp-4286': {'language_display': 'English, German', 'codec': 'mp3', 'listed_bitrate': 192, 'source_name': 'InTheMixRadio'}}

PROMOTED['exp-2331'] = 'https://radio.bordeauxmediafm.com/stream/bordeauxmediafm'
DETAILS['exp-2331'] = {'language_display': 'French', 'codec': 'aac', 'listed_bitrate': 256, 'source_name': 'BordeauxMediaFM'}
PROMOTED['exp-2430'] = 'https://radio.mellowbangla.com/stream'
DETAILS['exp-2430'] = {'language_display': 'Bengali, English, Hindi', 'codec': 'mp3', 'listed_bitrate': 192, 'source_name': 'Mellow Bangla'}
PROMOTED['exp-2509'] = 'https://radio.queer.uno/main.mp3'
DETAILS['exp-2509'] = {'language_display': 'Spanish', 'codec': 'mp3', 'listed_bitrate': 256, 'source_name': 'Queer Uno'}
PROMOTED['exp-3437'] = 'https://stream.radio-odenwald.de/radio.mp3'
DETAILS['exp-3437'] = {'language_display': 'German', 'codec': 'mp3', 'listed_bitrate': 192, 'source_name': 'Radio Odenwald'}
PROMOTED['exp-3557'] = 'https://stream.radiotedu.com/cazz'
DETAILS['exp-3557'] = {'language_display': 'Turkish', 'codec': 'aac', 'listed_bitrate': 320, 'source_name': 'RadioTEDU Jazz'}
PROMOTED['exp-4502'] = 'https://streaming.lahmacun.hu/radio/8000/radio.mp3'
DETAILS['exp-4502'] = {'language_display': 'English, Hungarian', 'codec': 'mp3', 'listed_bitrate': 128, 'source_name': 'Lahmacun Radio'}
PROMOTED['exp-5068'] = 'https://www.prun.net/stream/'
DETAILS['exp-5068'] = {'language_display': 'French', 'codec': 'mp3', 'listed_bitrate': 320, 'source_name': "Prun'"}
PROMOTED['exp-6094'] = 'https://escucha.calima.fm/stream'
DETAILS['exp-6094'] = {'language_display': 'Italian', 'codec': 'mp3', 'listed_bitrate': 192, 'source_name': 'Radio Calima'}
PROMOTED['exp-8808'] = 'https://stream.libertefm.fr/libertefm.192.mp3'
DETAILS['exp-8808'] = {'language_display': 'French', 'codec': 'mp3', 'listed_bitrate': 192, 'source_name': 'Liberté FM'}
PROMOTED['exp-9229'] = 'https://stream.slagr-radio.cz/mp3'
DETAILS['exp-9229'] = {'language_display': 'Czech, Slovak', 'codec': 'mp3', 'listed_bitrate': 128, 'source_name': 'Šlágr Rádio'}
PROMOTED['exp-3284'] = 'https://stream.jamradio.uk/live'
DETAILS['exp-3284'] = {'language_display': 'English', 'codec': 'mp3', 'listed_bitrate': 128, 'source_name': 'JAM Radio UK'}
PROMOTED['exp-1684'] = 'https://lyd.radiodsf.no/dsf_hq'
DETAILS['exp-1684'] = {'language_display': 'Norwegian', 'codec': 'mp3', 'listed_bitrate': 192, 'source_name': 'Radio DSF - Finnmark'}
PROMOTED['exp-1875'] = 'https://onair.cfcr.ca/hifi.mp3'
DETAILS['exp-1875'] = {'language_display': 'English', 'codec': 'mp3', 'listed_bitrate': 320, 'source_name': 'CFCR Saskatoon Community Radio'}
PROMOTED['exp-4758'] = 'https://streaming.wrek.org/main/320kb.mp3'
DETAILS['exp-4758'] = {'language_display': 'English', 'codec': 'mp3', 'listed_bitrate': 320, 'source_name': 'WREK Atlanta 91.1'}
PROMOTED['exp-7749'] = 'https://radio.elfarodecarilo.com/stream'
DETAILS['exp-7749'] = {'language_display': 'Spanish', 'codec': 'mp3', 'listed_bitrate': 128, 'source_name': 'El Faro de Cariló Radio'}
PROMOTED['exp-2425'] = 'https://radio.mcson.org/stream'
DETAILS['exp-2425'] = {'language_display': 'German', 'codec': 'mp3', 'listed_bitrate': 96, 'source_name': 'CHPD 105.9 "De Brigj Radio" Aylmer, ON'}
PROMOTED['exp-2908'] = 'https://s2.metaradio.ru/mradio.aacp'
DETAILS['exp-2908'] = {'language_display': 'Russian', 'codec': 'aac', 'listed_bitrate': 96, 'source_name': 'Metaradio'}

PROMOTED['exp-834'] = 'https://eco.onestreaming.com/proxy/samothraki/stream'
DETAILS['exp-834'] = {'language_display': 'Greek, Modern (1453-)', 'codec': 'mp3', 'listed_bitrate': 128, 'source_name': 'Samothraki Web Radio'}

PROMOTED['exp-7250'] = 'https://nova.dzradio.nl/nova'
DETAILS['exp-7250'] = {'language_display': 'Dutch', 'codec': 'mp3', 'listed_bitrate': 192, 'source_name': 'Radio Nova'}

PROMOTED['exp-4312'] = 'https://stream12.hosterion.pl/stream/odzew'
DETAILS['exp-4312'] = {'language_display': 'Polish', 'codec': 'mp3', 'listed_bitrate': 320, 'source_name': 'Radio Odzew'}

PROMOTED['exp-4922'] = 'https://us2.maindigitalstream.com/ssl/KVTO'
DETAILS['exp-4922'] = {'language_display': 'Chinese', 'codec': 'mp3', 'listed_bitrate': 64, 'source_name': 'KVTO AM1400 FM93.7 旧金山湾区中文电台'}

PROMOTED['exp-519'] = 'https://broadcast.shoutcheap.com/proxy/wgvd/stream'
DETAILS['exp-519'] = {'language_display': 'English', 'codec': 'mp3', 'listed_bitrate': 96, 'source_name': 'WGVD 97.3 Dwight, Illinois'}

def load_stations():
    raw = (ROOT / 'stations.json').read_bytes()
    if hashlib.sha256(raw).hexdigest() != BATCH_SHA256:
        raise ValueError('This Experimental batch differs from the installed private batch.')
    batch = json.loads(raw)
    rows = batch['stations']
    if (batch['scope'] != 'private-experimental' or len(rows) != batch['count']
            or any(len({s[k] for s in rows}) != len(rows) for k in ('id', 'url'))):
        raise ValueError('This Experimental batch has mismatched station data.')
    for row in rows:
        endpoint(row['url'])
        if row['codec'] not in AUDIO.values():
            raise ValueError('Unsupported Experimental audio format.')
    try:
        enrich(rows, (ROOT / 'locations.json').read_bytes())
    except (OSError, ValueError, KeyError, TypeError, IndexError):
        pass
    if not PROMOTED.items() <= {r['id']:r['url'] for r in rows}.items():
        raise ValueError('Overlay migration mismatch')
    return [r for r in rows if r['id'] not in PROMOTED]


def visible_count():
    path = ensure_review_history(Path(GLib.get_user_state_dir()) / 'frequenz-catalog/experimental-review/reports.sqlite')
    try:
        with closing(sqlite3.connect(path.as_uri() + '?mode=ro', uri=True)) as db:
            hidden = {sid for (sid,) in db.execute('SELECT station FROM reports WHERE hidden=1')}
    except sqlite3.Error as exc:
        raise OSError('Review history unavailable') from exc
    return sum(row['id'] not in hidden for row in load_stations())


def show(parent):
    experimental = load_stations()
    verified = [
        dict(id=row[0], name=row[1], url=row[2], country=row[3] or '',
             site=row[4] or '', verified=True, **DETAILS.get(row[0], {'codec':''}))
        for row in parent.catalog.db.execute(
            'SELECT id, title, url, country, place_title FROM stations')
    ]
    if not PROMOTED.items() <= {r['id']:r['url'] for r in verified}.items():
        raise ValueError('Missing promoted station in verified database')
    rows = sorted(verified + experimental, key=lambda row: (row['name'].casefold(), row['id']))
    if len({r['id'] for r in rows}) != len(rows):
        raise ValueError('The verified and experimental catalogs overlap.')
    path = ensure_review_history(Path(GLib.get_user_state_dir()) / 'frequenz-catalog/experimental-review/reports.sqlite')
    if not path.is_file():
        raise FileNotFoundError('The local review history could not be found.')
    db = Reports(path)
    try:
        view = ReviewWindow(parent.get_application(), rows, db, parent)
        view.add_css_class("fq-dark" if parent.theme == "dark" else "fq-light")
        if parent.theme == "glass":
            view.add_css_class("fq-glass")
        view.set_transient_for(parent)
        view.set_destroy_with_parent(True)
        view.set_modal(True)
        view.present()
    except Exception:
        db.db.close()
        raise
    return view