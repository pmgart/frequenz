"""Playback of a selected station must not consult a directory service."""

from types import SimpleNamespace

import pytest

from frequenzradio.directory import open_directory_catalog


def test_selecting_a_station_loads_the_broadcasters_uri(tmp_path, monkeypatch):
    pytest.importorskip("gi")
    from frequenzradio.window import MainWindow

    monkeypatch.delenv("FREQUENZ_CATALOG", raising=False)
    monkeypatch.setenv("XDG_DATA_HOME", str(tmp_path))
    catalog = open_directory_catalog()
    urls = []

    def no_resolver(*args):
        pytest.fail("station playback must not call a directory redirect resolver")

    window = SimpleNamespace(
        catalog=catalog, queue=[], player=SimpleNamespace(load=urls.append),
        _start_resolve=no_resolver, _show_now=lambda row: None, _sync_fav_button=lambda: None,
        _update_place_marker=lambda row: None, _highlight_playing_row=lambda: None,
    )
    try:
        MainWindow.play_station(window, "kexp")
    finally:
        catalog.close()
    assert urls == ["https://kexp.streamguys1.com/kexp64.aac"]
