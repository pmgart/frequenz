"""Load the hand-reviewed Frequenz station directory without any network requests."""

from __future__ import annotations

import hashlib
import json
import os
import re
import sqlite3
from collections import Counter
from contextlib import closing, contextmanager
from dataclasses import dataclass
from pathlib import Path
from tempfile import TemporaryDirectory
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
    "kracradio": Publisher(
        "KracRadio", "https://kracradio.com/en/channel/jazz",
        frozenset({"stream.kracradio.com"}), release_hold="local beta only",
    ),
    "local-sr": Publisher(
        "Sveriges Radio (local beta)",
        "https://om.sverigesradio.se/lankar-till-ljudstrommar-for-alla-kanaler",
        frozenset({"live1.sr.se"}), r"edge[0-9]+\.sr\.se", "local beta only",
    ),
    "local-laut": Publisher(
        "laut.fm (local beta)", "https://laut.fm/",
        frozenset({"stream.laut.fm"}), r"(?:[a-z0-9-]+\.stream|stream[0-9]+)\.laut\.fm",
        "local beta only",
    ),
    "local-fred": Publisher(
        "FRED Film Radio (local beta)", "https://www.fred.fm/",
        frozenset({"s10.webradio-hosting.com"}), release_hold="local beta only",
    ),
    "local-1aradio": Publisher(
        "1A Radio (local beta)", "https://www.1aradio.com/stationen.html",
        frozenset({
            "1a-2000er.radionetz.de",
            "1a-60er.radionetz.de",
            "1a-80er.radionetz.de",
            "1a-90er.radionetz.de",
            "1a-schlager.radionetz.de",
            "1a-volksmusik.radionetz.de",
        }), release_hold="local beta only",
    ),
    "local-onradio": Publisher(
        "0N Radio (local beta)", "https://www.0nradio.com/",
        frozenset({
            "0n-2000s.radionetz.de",
            "0n-2010s.radionetz.de",
            "0n-50s.radionetz.de",
            "0n-60s.radionetz.de",
            "0n-70s.radionetz.de",
            "0n-80s.radionetz.de",
            "0n-90s.radionetz.de",
            "0n-black.radionetz.de",
            "0n-blues.radionetz.de",
            "0n-charts.radionetz.de",
            "0n-chillout.radionetz.de",
            "0n-christmas.radionetz.de",
            "0n-classicrock.radionetz.de",
            "0n-country.radionetz.de",
            "0n-dance.radionetz.de",
            "0n-deutschpop.radionetz.de",
            "0n-deutschrap.radionetz.de",
            "0n-deutschrock.radionetz.de",
            "0n-disco.radionetz.de",
            "0n-electro.radionetz.de",
            "0n-evergreens.radionetz.de",
            "0n-gay.radionetz.de",
            "0n-gold.radionetz.de",
            "0n-gothic.radionetz.de",
            "0n-greatesthits.radionetz.de",
            "0n-heavymetal.radionetz.de",
            "0n-hits.radionetz.de",
            "0n-hot.radionetz.de",
            "0n-house.radionetz.de",
            "0n-indie.radionetz.de",
            "0n-jazz.radionetz.de",
            "0n-jukebox.radionetz.de",
            "0n-klassik.radionetz.de",
            "0n-kpop.radionetz.de",
            "0n-latin.radionetz.de",
            "0n-lounge.radionetz.de",
            "0n-love.radionetz.de",
            "0n-movies.radionetz.de",
            "0n-newwave.radionetz.de",
            "0n-oldies.radionetz.de",
            "0n-party.radionetz.de",
            "0n-pop.radionetz.de",
            "0n-radio.radionetz.de",
            "0n-reggae.radionetz.de",
            "0n-relax.radionetz.de",
            "0n-rock.radionetz.de",
            "0n-schlager.radionetz.de",
            "0n-schlagergold.radionetz.de",
            "0n-schlagerkult.radionetz.de",
            "0n-smoothjazz.radionetz.de",
            "0n-softpop.radionetz.de",
            "0n-softrock.radionetz.de",
            "0n-techno.radionetz.de",
            "0n-top40.radionetz.de",
            "0n-volksmusik.radionetz.de",
            "0n-weihnachten.radionetz.de",
        }), release_hold="local beta only",
    ),
    "local-intense": Publisher(
        "Intense Radio (local beta)", "https://www.intenseradio.net/streams.html",
        frozenset({"intenseradio.live-streams.nl"}), release_hold="local beta only",
    ),
    "local-omaneo": Publisher(
        "omaneo (local beta)", "https://radio.omaneo.de/",
        frozenset({"radio.omaneo.de"}), release_hold="local beta only",
    ),
}


# Private Beta data delta; additions are exact (publisher, ID, URL) triples.
PRIVATE_DELTA_ENDPOINTS = {'local-silent-1aradio': {'1a-70er': 'https://1a-70er.radionetz.de/1a-70er_web.mp3',
                          '1a-charts': 'https://1a-charts.radionetz.de/1a-charts_web.mp3',
                          '1a-chillout': 'https://1a-chillout.radionetz.de/1a-chillout_web.mp3',
                          '1a-christmas': 'https://1a-christmas.radionetz.de/1a-christmas_web.mp3',
                          '1a-classicrock': 'https://1a-classicrock.radionetz.de/1a-classicrock_web.mp3',
                          '1a-deutschpop': 'https://1a-deutschpop.radionetz.de/1a-deutschpop_web.mp3',
                          '1a-deutschrap': 'https://1a-deutschrap.radionetz.de/1a-deutschrap_web.mp3',
                          '1a-entspannt': 'https://1a-entspannt.radionetz.de/1a-entspannt.mp3',
                          '1a-hits': 'https://1a-hits.radionetz.de/1a-hits_web.mp3',
                          '1a-jazz': 'https://1a-jazz.radionetz.de/1a-jazz_web.mp3',
                          '1a-oldies': 'https://1a-oldies.radionetz.de/1a-oldies_web.mp3',
                          '1a-party': 'https://1a-party.radionetz.de/1a-party_web.mp3',
                          '1a-pop': 'https://1a-pop.radionetz.de/1a-pop_web.mp3',
                          '1a-relax': 'https://1a-relax.radionetz.de/1a-relax_web.mp3',
                          '1a-rock': 'https://1a-rock.radionetz.de/1a-rock_web.mp3',
                          '1a-schlagergold': 'https://1a-schlagergold.radionetz.de/1a-schlagergold_web.mp3',
                          '1a-schlagerkult': 'https://1a-schlagerkult.radionetz.de/1a-schlagerkult_web.mp3',
                          '1a-weihnachten': 'https://1a-weihnachten.radionetz.de/1a-weihnachten_web.mp3'},
 'local-vermont': {'vermont-classical': 'https://vprclassical.streamguys1.com/vprclassical128.mp3',
                   'vermont-public': 'https://vpr.streamguys1.com/vpr64.mp3'},
 'local-wrct': {'wrct': 'https://stream.wrct.org/wrct-hi.mp3'},
 'local-wxtj': {'wxtj': 'https://streams.wtju.net/wxtj-live.mp3'}}
PUBLISHERS['local-silent-1aradio'] = Publisher('1A Radio (local Beta)', 'https://www.1aradio.com/stationen.html', frozenset(('1a-70er.radionetz.de', '1a-charts.radionetz.de', '1a-chillout.radionetz.de', '1a-christmas.radionetz.de', '1a-classicrock.radionetz.de', '1a-deutschpop.radionetz.de', '1a-deutschrap.radionetz.de', '1a-entspannt.radionetz.de', '1a-hits.radionetz.de', '1a-jazz.radionetz.de', '1a-oldies.radionetz.de', '1a-party.radionetz.de', '1a-pop.radionetz.de', '1a-relax.radionetz.de', '1a-rock.radionetz.de', '1a-schlagergold.radionetz.de', '1a-schlagerkult.radionetz.de', '1a-weihnachten.radionetz.de')), release_hold="local beta only")
PUBLISHERS['local-vermont'] = Publisher('Vermont Public (local Beta)', 'https://www.vermontpublic.org/online-radio-streams', frozenset(('vpr.streamguys1.com', 'vprclassical.streamguys1.com')), release_hold="local beta only")
PUBLISHERS['local-wrct'] = Publisher('WRCT (local Beta)', 'https://wrct.org/', frozenset(('stream.wrct.org',)), release_hold="local beta only")
PUBLISHERS['local-wxtj'] = Publisher('WXTJ (local Beta)', 'https://www.wtju.net/stream-index/', frozenset(('streams.wtju.net',)), release_hold="local beta only")


# Only the exact US public-radio endpoints verified for this private Beta.
PRIVATE_DELTA_ENDPOINTS['local-kgnu'] = {'kgnu-community': 'https://kgnu.streamguys1.com/kgnu'}
PUBLISHERS['local-kgnu'] = Publisher('KGNU Community Radio', 'https://give.kgnu.org/ways-to-listen/', frozenset(('kgnu.streamguys1.com',)), release_hold="local beta only")
PRIVATE_DELTA_ENDPOINTS['local-wpr'] = {'wpr-news': 'https://wpr-ice.streamguys1.com/wpr-ideas-mp3-64', 'wpr-music': 'https://wpr-ice.streamguys1.com/wpr-music-mp3-96'}
PUBLISHERS['local-wpr'] = Publisher('Wisconsin Public Radio', 'https://www.wpr.org/ways-to-listen', frozenset(('wpr-ice.streamguys1.com',)), release_hold="local beta only")

PUBLISHERS['local-wrti'] = Publisher('WRTI', 'https://www.wrti.org/listen-on-web-streams', frozenset({'wrti-live.streamguys1.com'}), release_hold='local beta only')
PRIVATE_DELTA_ENDPOINTS['local-wrti'] = {'wrti-classical':'https://wrti-live.streamguys1.com/classical-mp3','wrti-jazz':'https://wrti-live.streamguys1.com/jazz-mp3'}

# Reviewed private pilot: exact station, publisher and endpoint only.
PUBLISHERS['local-exp-1412'] = Publisher('Domus Radio', 'https://domusradio.com/', frozenset({'libretime.domusradio.com'}), release_hold='local beta only')
PRIVATE_DELTA_ENDPOINTS['local-exp-1412'] = {'exp-1412': 'https://libretime.domusradio.com/icecast/main'}
PUBLISHERS['local-exp-1447'] = Publisher('eBible Fellowship', 'https://ebiblefellowship.org/', frozenset({'listen.ebiblefellowship.org'}), release_hold='local beta only')
PRIVATE_DELTA_ENDPOINTS['local-exp-1447'] = {'exp-1447': 'https://listen.ebiblefellowship.org/mp3'}
PUBLISHERS['local-exp-1685'] = Publisher('Radio Sunnmøre', 'https://radiosunnmore.no/', frozenset({'lyd.radiosunnmore.no'}), release_hold='local beta only')
PRIVATE_DELTA_ENDPOINTS['local-exp-1685'] = {'exp-1685': 'https://lyd.radiosunnmore.no/sunnmore_hq'}
PUBLISHERS['local-exp-2377'] = Publisher("EdMateo's Radio", 'https://edmateo.site/', frozenset({'radio.edmateo.site'}), release_hold='local beta only')
PRIVATE_DELTA_ENDPOINTS['local-exp-2377'] = {'exp-2377': 'https://radio.edmateo.site/live'}
PUBLISHERS['local-exp-3215'] = Publisher('Club FM Bamberg', 'https://clubfm.de/', frozenset({'stream.clubfm.de'}), release_hold='local beta only')
PRIVATE_DELTA_ENDPOINTS['local-exp-3215'] = {'exp-3215': 'https://stream.clubfm.de/clubfm.mp3'}
PUBLISHERS['local-exp-3223'] = Publisher('Deep One', 'https://deep1.ru/', frozenset({'stream.deep1.ru'}), release_hold='local beta only')
PRIVATE_DELTA_ENDPOINTS['local-exp-3223'] = {'exp-3223': 'https://stream.deep1.ru/deep1mp3'}
PUBLISHERS['local-exp-3271'] = Publisher('Fréquence Hit', 'https://frequencehit.com/', frozenset({'stream.frequencehit.com'}), release_hold='local beta only')
PRIVATE_DELTA_ENDPOINTS['local-exp-3271'] = {'exp-3271': 'https://stream.frequencehit.com/frequencehit.mp3'}
PUBLISHERS['local-exp-3288'] = Publisher('Jet Life Radio', 'https://jetliferadio.com/', frozenset({'stream.jetliferadio.com'}), release_hold='local beta only')
PRIVATE_DELTA_ENDPOINTS['local-exp-3288'] = {'exp-3288': 'https://stream.jetliferadio.com/stream'}
PUBLISHERS['local-exp-3303'] = Publisher('Latina Stereo', 'https://latinastereo.com/', frozenset({'stream.latinastereo.com'}), release_hold='local beta only')
PRIVATE_DELTA_ENDPOINTS['local-exp-3303'] = {'exp-3303': 'https://stream.latinastereo.com/proxy/latina/stream'}
PUBLISHERS['local-exp-4286'] = Publisher('InTheMixRadio', 'https://inthemixradio.de/', frozenset({'stream1.inthemixradio.de'}), release_hold='local beta only')
PRIVATE_DELTA_ENDPOINTS['local-exp-4286'] = {'exp-4286': 'https://stream1.inthemixradio.de/stream/inthemixradio/stream'}

# Reviewed private Beta, pinned pilot50.
PUBLISHERS['local-exp-2331'] = Publisher('BordeauxMediaFM', 'https://bordeauxmediafm.com/', frozenset({'radio.bordeauxmediafm.com'}), release_hold='local beta only')
PRIVATE_DELTA_ENDPOINTS['local-exp-2331'] = {'exp-2331': 'https://radio.bordeauxmediafm.com/stream/bordeauxmediafm'}
PUBLISHERS['local-exp-2430'] = Publisher('Mellow Bangla', 'https://mellowbangla.com/', frozenset({'radio.mellowbangla.com'}), release_hold='local beta only')
PRIVATE_DELTA_ENDPOINTS['local-exp-2430'] = {'exp-2430': 'https://radio.mellowbangla.com/stream'}
PUBLISHERS['local-exp-2509'] = Publisher('Queer Uno', 'https://queer.uno/', frozenset({'radio.queer.uno'}), release_hold='local beta only')
PRIVATE_DELTA_ENDPOINTS['local-exp-2509'] = {'exp-2509': 'https://radio.queer.uno/main.mp3'}
PUBLISHERS['local-exp-3437'] = Publisher('Radio Odenwald', 'https://radio-odenwald.de/', frozenset({'stream.radio-odenwald.de'}), release_hold='local beta only')
PRIVATE_DELTA_ENDPOINTS['local-exp-3437'] = {'exp-3437': 'https://stream.radio-odenwald.de/radio.mp3'}
PUBLISHERS['local-exp-3557'] = Publisher('RadioTEDU Jazz', 'https://radiotedu.com/', frozenset({'stream.radiotedu.com'}), release_hold='local beta only')
PRIVATE_DELTA_ENDPOINTS['local-exp-3557'] = {'exp-3557': 'https://stream.radiotedu.com/cazz'}
PUBLISHERS['local-exp-4502'] = Publisher('Lahmacun Radio', 'https://lahmacun.hu/', frozenset({'streaming.lahmacun.hu'}), release_hold='local beta only')
PRIVATE_DELTA_ENDPOINTS['local-exp-4502'] = {'exp-4502': 'https://streaming.lahmacun.hu/radio/8000/radio.mp3'}
PUBLISHERS['local-exp-5068'] = Publisher("Prun'", 'https://prun.net/', frozenset({'www.prun.net'}), release_hold='local beta only')
PRIVATE_DELTA_ENDPOINTS['local-exp-5068'] = {'exp-5068': 'https://www.prun.net/stream/'}
PUBLISHERS['local-exp-6094'] = Publisher('Radio Calima', 'https://calima.fm/', frozenset({'escucha.calima.fm'}), release_hold='local beta only')
PRIVATE_DELTA_ENDPOINTS['local-exp-6094'] = {'exp-6094': 'https://escucha.calima.fm/stream'}
PUBLISHERS['local-exp-8808'] = Publisher('Liberté FM', 'https://libertefm.fr/', frozenset({'stream.libertefm.fr'}), release_hold='local beta only')
PRIVATE_DELTA_ENDPOINTS['local-exp-8808'] = {'exp-8808': 'https://stream.libertefm.fr/libertefm.192.mp3'}
PUBLISHERS['local-exp-9229'] = Publisher('Šlágr Rádio', 'https://slagr-radio.cz/', frozenset({'stream.slagr-radio.cz'}), release_hold='local beta only')
PRIVATE_DELTA_ENDPOINTS['local-exp-9229'] = {'exp-9229': 'https://stream.slagr-radio.cz/mp3'}
PUBLISHERS['local-exp-3284'] = Publisher('JAM Radio UK', 'https://jamradio.uk/', frozenset({'stream.jamradio.uk'}), release_hold='local beta only')
PRIVATE_DELTA_ENDPOINTS['local-exp-3284'] = {'exp-3284': 'https://stream.jamradio.uk/live'}
PUBLISHERS['local-exp-1684'] = Publisher('Radio DSF - Finnmark', 'https://radiodsf.no/', frozenset({'lyd.radiodsf.no'}), release_hold='local beta only')
PRIVATE_DELTA_ENDPOINTS['local-exp-1684'] = {'exp-1684': 'https://lyd.radiodsf.no/dsf_hq'}
PUBLISHERS['local-exp-1875'] = Publisher('CFCR Saskatoon Community Radio', 'https://cfcr.ca/', frozenset({'onair.cfcr.ca'}), release_hold='local beta only')
PRIVATE_DELTA_ENDPOINTS['local-exp-1875'] = {'exp-1875': 'https://onair.cfcr.ca/hifi.mp3'}
PUBLISHERS['local-exp-4758'] = Publisher('WREK Atlanta 91.1', 'https://wrek.org/', frozenset({'streaming.wrek.org'}), release_hold='local beta only')
PRIVATE_DELTA_ENDPOINTS['local-exp-4758'] = {'exp-4758': 'https://streaming.wrek.org/main/320kb.mp3'}
PUBLISHERS['local-exp-7749'] = Publisher('El Faro de Cariló Radio', 'https://elfarodecarilo.com/', frozenset({'radio.elfarodecarilo.com'}), release_hold='local beta only')
PRIVATE_DELTA_ENDPOINTS['local-exp-7749'] = {'exp-7749': 'https://radio.elfarodecarilo.com/stream'}
PUBLISHERS['local-exp-2425'] = Publisher('CHPD 105.9 "De Brigj Radio" Aylmer, ON', 'https://mcson.org/', frozenset({'radio.mcson.org'}), release_hold='local beta only')
PRIVATE_DELTA_ENDPOINTS['local-exp-2425'] = {'exp-2425': 'https://radio.mcson.org/stream'}
PUBLISHERS['local-exp-2908'] = Publisher('Metaradio', 'https://metaradio.ru/', frozenset({'s2.metaradio.ru'}), release_hold='local beta only')
PRIVATE_DELTA_ENDPOINTS['local-exp-2908'] = {'exp-2908': 'https://s2.metaradio.ru/mradio.aacp'}



PUBLISHERS['local-exp-834'] = Publisher('Samothraki Web Radio', 'https://samothrakiradio.gr/', frozenset({ 'eco.onestreaming.com' }), release_hold='local beta only')
PRIVATE_DELTA_ENDPOINTS['local-exp-834'] = {'exp-834': 'https://eco.onestreaming.com/proxy/samothraki/stream'}

PUBLISHERS['local-exp-7250'] = Publisher('Radio Nova', 'https://radionova.be/', frozenset({ 'nova.dzradio.nl' }), release_hold='local beta only')
PRIVATE_DELTA_ENDPOINTS['local-exp-7250'] = {'exp-7250': 'https://nova.dzradio.nl/nova'}

PUBLISHERS['local-exp-4312'] = Publisher('Radio Odzew', 'https://odzew.fm/', frozenset({ 'stream12.hosterion.pl' }), release_hold='local beta only')
PRIVATE_DELTA_ENDPOINTS['local-exp-4312'] = {'exp-4312': 'https://stream12.hosterion.pl/stream/odzew'}

PUBLISHERS['local-exp-4922'] = Publisher('KVTO AM1400 FM93.7 旧金山湾区中文电台', 'https://kvto.net/', frozenset({ 'us2.maindigitalstream.com' }), release_hold='local beta only')
PRIVATE_DELTA_ENDPOINTS['local-exp-4922'] = {'exp-4922': 'https://us2.maindigitalstream.com/ssl/KVTO'}

PUBLISHERS['local-exp-519'] = Publisher('WGVD 97.3 Dwight, Illinois', 'https://wgvd.org/', frozenset({ 'broadcast.shoutcheap.com' }), release_hold='local beta only')
PRIVATE_DELTA_ENDPOINTS['local-exp-519'] = {'exp-519': 'https://broadcast.shoutcheap.com/proxy/wgvd/stream'}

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
        if publisher in PRIVATE_DELTA_ENDPOINTS and PRIVATE_DELTA_ENDPOINTS[publisher].get(key) != url:
            raise ValueError(f"{key}: not an exact private Beta endpoint")
        if key in stations or url in urls:
            raise ValueError(f"{key}: duplicate station ID or stream URL")
        stations[key] = DirectoryStation(key, _label(row["name"], key), place, publisher, url, row["codec"])
        urls.add(url)
    if not stations:
        raise ValueError("station directory must not be empty")
    return Snapshot(locations, stations, hashlib.sha256(content).hexdigest())


def load_release_snapshot(path: Path) -> Snapshot:
    snapshot = load_snapshot(path)
    for station in snapshot.stations.values():
        source = PUBLISHERS[station.publisher]
        if source.release_hold:
            raise ValueError(f"{source.name} cannot be bundled: {source.release_hold}")
    return snapshot


def bundled_snapshot() -> Snapshot:
    return load_release_snapshot(asset("stations.json"))


def verify_library_export(path: Path, provenance_path: Path) -> tuple[Snapshot, int]:
    """Verify the trusted library's export against a throwaway copy of the real index."""
    snapshot = load_release_snapshot(path)
    with provenance_path.open("rb") as file:
        content = file.read(MAX_SNAPSHOT_BYTES + 1)
    if len(content) > MAX_SNAPSHOT_BYTES:
        raise ValueError("library provenance exceeds size limit")
    evidence = json.loads(content, object_pairs_hook=_object)
    if not isinstance(evidence, dict) or type(evidence.get("schema")) is not int or evidence["schema"] != 1:
        raise ValueError("unsupported library provenance schema")
    if evidence.get("snapshot_sha256") != snapshot.digest:
        raise ValueError("library provenance does not match the snapshot SHA-256")
    records = evidence.get("stations")
    if not isinstance(records, list):
        raise ValueError("library provenance stations must be a list")
    station_ids = set()
    for record in records:
        row = _keys(record, {"station_id", "publisher_evidence_url", "scope"}, "library provenance station")
        key = _id(row["station_id"], "library provenance")
        if key in station_ids:
            raise ValueError(f"{key}: duplicate library provenance")
        station_ids.add(key)
        if not isinstance(row["scope"], str) or not row["scope"].strip():
            raise ValueError(f"{key}: missing inclusion scope")
        url = row["publisher_evidence_url"]
        parsed = urlsplit(url) if isinstance(url, str) else None
        if not parsed or parsed.scheme != "https" or not parsed.hostname or parsed.username is not None:
            raise ValueError(f"{key}: publisher evidence needs a public HTTPS reference")
    if station_ids != snapshot.stations.keys():
        raise ValueError("library provenance must cover exactly the snapshot station IDs")

    with TemporaryDirectory(prefix="frequenz-export-") as temp, closing(Catalog(Path(temp) / "preview.sqlite")) as catalog:
        install_snapshot(catalog, snapshot)
        db = catalog.db
        stats = catalog.stats()
        expected = set(snapshot.stations)
        locations = {s.location for s in snapshot.stations.values()}
        imported = {row[0] for row in db.execute("SELECT id FROM stations")}
        if imported != expected or stats.places != len(locations) or stats.search_rows != len(expected):
            raise ValueError("preview does not match the export's station, place and index counts")
        if db.execute("PRAGMA integrity_check").fetchone()[0] != "ok" or db.execute("PRAGMA foreign_key_check").fetchone():
            raise ValueError("preview SQLite integrity check failed")
        db.execute("INSERT INTO stations_fts(stations_fts) VALUES ('integrity-check')")
    return snapshot, stats.search_rows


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
    resolved = path.resolve()
    if resolved == (data_dir() / "catalog.sqlite").resolve():
        raise ValueError("the legacy catalog.sqlite remains untouched; unset FREQUENZ_CATALOG")
    if local_path := os.environ.get("FREQUENZ_LOCAL_DIRECTORY"):
        if not os.environ.get("FREQUENZ_CATALOG") or resolved.name in {"station-directory.sqlite", "catalog.sqlite"}:
            raise ValueError("a local directory requires a separate FREQUENZ_CATALOG cache")
        local = load_snapshot(Path(local_path).expanduser())
        if (any(local.stations.get(key) != row for key, row in snapshot.stations.items())
                or any(local.locations.get(key) != row for key, row in snapshot.locations.items())):
            raise ValueError("a local directory must preserve bundled records")
        snapshot = local
    if path.exists() and path.stat().st_size:
        with read_directory_cache(path):
            pass
    catalog = Catalog(path)
    try:
        install_snapshot(catalog, snapshot)
        # Private Beta: optional read-only Checked tier beside the verified index.
        catalog.attach_checked(os.environ.get("FREQUENZ_CHECKED"))
        from .station_metadata import STATION_METADATA

        # Metadata is derived independently of the snapshot digest. This also enriches
        # caches that already contain the current snapshot, without rewriting stations.
        reviewed = [(sid, *STATION_METADATA[sid]) for sid, station in snapshot.stations.items()
                    if sid in STATION_METADATA and station.publisher == sid]
        with catalog.db:
            catalog.db.execute("DELETE FROM tuner_descriptions")
            catalog.db.execute("DELETE FROM tuner_facets")
            catalog.db.executemany("INSERT INTO tuner_descriptions (station_id, description, evidence_url) VALUES (?, ?, ?)",
                                   ((sid, description, evidence) for sid, description, evidence, _ in reviewed))
            catalog.db.executemany("INSERT INTO tuner_facets (station_id, facet, label) VALUES (?, ?, ?)",
                                   ((sid, facet, label) for sid, _, _, facets in reviewed
                                    for facet, labels in facets.items() for label in labels))
    except BaseException:
        catalog.close()
        raise
    return catalog
