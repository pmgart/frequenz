import json
from contextlib import closing

import pytest

from frequenzradio.directory import bundled_snapshot, load_release_snapshot, open_directory_catalog
from frequenzradio.paths import asset


@pytest.fixture
def override(tmp_path, monkeypatch):
    monkeypatch.setenv('XDG_DATA_HOME', str(tmp_path / 'default-data'))
    monkeypatch.delenv('FREQUENZ_CATALOG', raising=False)
    payload = json.loads(asset('stations.json').read_text())
    payload['stations'].append(dict(id='krac-jazz', name='KracRadio Jazz', location='us-seattle',
                                    publisher='kracradio', codec='mp3',
                                    stream_url='https://stream.kracradio.com/listen/jazz/radio.mp3'))
    path = tmp_path / 'local.json'
    path.write_text(json.dumps(payload))
    monkeypatch.setenv('FREQUENZ_LOCAL_DIRECTORY', str(path))
    return path, payload


def test_local_directory_uses_separate_index_and_cannot_be_bundled(override, tmp_path, monkeypatch):
    path, _ = override
    cache = tmp_path / 'local.sqlite'
    monkeypatch.setenv('FREQUENZ_CATALOG', str(cache))
    with closing(open_directory_catalog()) as catalog:
        count, rows = catalog.filter_stations('KracRadio Jazz', {})
        assert count == 1
        assert rows[0]['url'] == 'https://stream.kracradio.com/listen/jazz/radio.mp3'
        assert catalog.stats().stations == len(bundled_snapshot().stations) + 1
    with pytest.raises(ValueError, match='cannot be bundled'):
        load_release_snapshot(path)
    monkeypatch.delenv('FREQUENZ_LOCAL_DIRECTORY')
    monkeypatch.delenv('FREQUENZ_CATALOG')
    with closing(open_directory_catalog()) as catalog:
        assert catalog.station('krac-jazz') is None


def test_local_directory_requires_an_explicit_separate_cache(override):
    with pytest.raises(ValueError, match='separate FREQUENZ_CATALOG'):
        open_directory_catalog()


def test_local_directory_cannot_change_bundled_station(override, tmp_path, monkeypatch):
    path, payload = override
    payload['stations'][0]['name'] = 'Changed KEXP'
    path.write_text(json.dumps(payload))
    monkeypatch.setenv('FREQUENZ_CATALOG', str(tmp_path / 'local.sqlite'))
    with pytest.raises(ValueError, match='preserve bundled records'):
        open_directory_catalog()


@pytest.mark.parametrize(('publisher', 'url'), [
    ('local-laut', 'https://stream.laut.fm/onedrop'),
    ('local-fred', 'https://s10.webradio-hosting.com/proxy/fredradioge/stream'),
    ('local-omaneo', 'https://radio.omaneo.de/listen/kaffeewissen/radio.mp3'),
])
def test_new_local_publishers_are_host_checked_and_rejected_for_release(
        override, tmp_path, monkeypatch, publisher, url):
    path, payload = override
    payload['stations'][-1].update(publisher=publisher, stream_url=url)
    path.write_text(json.dumps(payload))
    monkeypatch.setenv('FREQUENZ_CATALOG', str(tmp_path / 'local.sqlite'))
    with closing(open_directory_catalog()) as catalog:
        row = catalog.station('krac-jazz')
        assert row is not None and row['url'] == url
    with pytest.raises(ValueError, match='cannot be bundled'):
        load_release_snapshot(path)
    payload['stations'][-1]['stream_url'] = 'https://example.net/stream'
    path.write_text(json.dumps(payload))
    with pytest.raises(ValueError, match='approved HTTPS host'):
        open_directory_catalog()
