"""Offline GTK regression tests for the beta; run under Xvfb on Linux."""

import os
import re
import wave

import pytest

gi = pytest.importorskip("gi")
gi.require_version("Gdk", "4.0")
gi.require_version("GdkPixbuf", "2.0")
gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")
from gi.repository import Adw, Gdk, GdkPixbuf, Gio, GLib, Gtk  # noqa: E402
from frequenzradio.app import FrequenzApp  # noqa: E402
from frequenzradio.paths import asset  # noqa: E402
from frequenzradio.preferences import open_preferences  # noqa: E402
from frequenzradio.state import AppState  # noqa: E402


@pytest.fixture
def window(tmp_path, monkeypatch, request):
    if Gdk.Display.get_default() is None:
        pytest.skip("needs a GTK display (use xvfb-run on Linux)")
    monkeypatch.setenv("XDG_DATA_HOME", str(tmp_path))
    monkeypatch.delenv("FREQUENZ_CATALOG", raising=False)
    app = FrequenzApp()
    app.set_flags(Gio.ApplicationFlags.NON_UNIQUE)
    test_id = re.sub(r"[^a-zA-Z0-9_]", "_", request.node.name)
    app.set_application_id(f"{app.get_application_id()}.Test.{test_id}")
    assert app.register(None)
    app.activate()
    assert app.window is not None, "Frequenz window failed to start"
    try:
        yield app.window
    finally:
        app.window.close()
        app.quit()


def wait_for(condition, timeout_ms=3000):
    """Drive the real GLib loop while waiting for the search-entry debounce."""
    loop = GLib.MainLoop()
    expired = False

    def poll():
        if condition():
            loop.quit()
        return GLib.SOURCE_CONTINUE

    def deadline():
        nonlocal expired
        expired = True
        loop.quit()
        return GLib.SOURCE_CONTINUE

    poll_id = GLib.timeout_add(15, poll)
    deadline_id = GLib.timeout_add(timeout_ms, deadline)
    try:
        loop.run()
    finally:
        GLib.source_remove(poll_id)
        GLib.source_remove(deadline_id)
    assert not expired, "timed out waiting for the GTK state transition"


def search(window, text="jazz"):
    window.search.set_text(text)
    wait_for(lambda: window.sidebar_mode == "search")
    assert len(window._sidebar_rows) == 1


def resize(window, width, height):
    window.set_default_size(width, height)
    content = window.get_content()
    try:
        # Client-side decoration insets vary; reject a layout still clamped to a larger size.
        wait_for(lambda: abs(content.get_width() - width) <= 24
                 and abs(content.get_height() - height) <= 24)
    except AssertionError as exc:
        raise AssertionError(f"Requested {width}×{height}, content is "
                             f"{content.get_width()}×{content.get_height()}") from exc


def test_fresh_window_lists_real_stations_before_any_selection(window):
    wait_for(window.get_mapped)
    assert window.side_stack.get_visible_child_name() == "list"
    assert window.side_title.get_first_child().get_label() == "START LISTENING"
    assert [row["id"] for row in window._sidebar_rows] == [
        "kexp", "radio-swiss-classic", "radio-swiss-jazz", "radio-swiss-pop",
    ]
    # Since the 0.3.0 install (2026-12-19) "Surprise me" shows only in the compact layout; R plays a random station.
    assert not window.surprise_button.get_visible()
    assert window.surprise_button.get_label() == "Surprise me"
    assert window.live_card.get_visible()  # the player card stays visible outside the compact layout
    assert not window.play_button.get_sensitive()
    window.toggle_play()
    assert window.player.state == "stopped" and window.current_row is None
    resize(window, 420, 500)
    wait_for(lambda: window.compact and window.surprise_button.get_mapped())
    assert window.station_list.get_mapped()


def test_surprise_button_follows_the_layout_without_a_list_refresh(window):
    # 0.5.3: _set_compact() re-evaluates "Surprise me". In 0.5.2 it stayed hidden after the window turned
    # compact until something refreshed the list.
    wait_for(window.get_mapped)
    assert window.sidebar_mode == "stations" and window._sidebar_rows and not window.compact
    assert not window.surprise_button.get_visible()
    resize(window, 420, 500)
    wait_for(lambda: window.compact)
    wait_for(window.surprise_button.get_mapped)
    # The list-refresh path still applies the same rule: other tabs hide it, Stations brings it back.
    window.tuner_tabs["favorites"].set_active(True)
    wait_for(lambda: window.sidebar_mode == "favorites")
    assert not window.surprise_button.get_visible()
    window.tuner_tabs["stations"].set_active(True)
    wait_for(lambda: window.sidebar_mode == "stations" and window.surprise_button.get_mapped())
    resize(window, 1280, 840)
    wait_for(lambda: not window.compact)
    assert not window.surprise_button.get_visible()


def test_small_window_shows_searchable_tuner_without_globe(window):
    resize(window, 480, 600)
    assert window.search.get_mapped()
    assert window.player_bar.get_mapped()
    assert not window.globe.get_mapped()
    assert window.station_list.get_mapped()
    assert [row["id"] for row in window._sidebar_rows] == [
        "kexp", "radio-swiss-classic", "radio-swiss-jazz", "radio-swiss-pop",
    ]
    search(window)
    resize(window, 1200, 800)
    try:
        wait_for(window.globe.get_mapped)
    except AssertionError as exc:
        raise AssertionError(f"compact={window.compact}, wide={window.wide_body.get_mapped()}, "
                             f"split={window.split.get_mapped()}, visible Globe={window.globe.get_visible()}") from exc
    assert window.search.get_text() == "jazz"
    assert window._sidebar_rows[0]["id"] == "radio-swiss-jazz"


def test_compact_navigation_can_browse_saved_and_recent_stations(window):
    resize(window, 480, 600)
    window.catalog.set_favorite("radio-swiss-jazz", True)
    window.catalog.record_play("kexp")
    search(window)
    for key, station in (("favorites", "radio-swiss-jazz"), ("recent", "kexp")):
        tab = window.tuner_tabs[key]
        assert tab.get_mapped()
        tab.set_active(True)
        assert window.sidebar_mode == key
        assert not window.search.get_text()
        assert [row["id"] for row in window._sidebar_rows] == [station]
    window.tuner_tabs["stations"].set_active(True)
    assert len(window._sidebar_rows) == 4
    search(window)
    window.search.set_text("")
    wait_for(lambda: window.sidebar_mode == "stations")
    assert len(window._sidebar_rows) == 4


def test_compact_search_stop_returns_to_station_list(window):
    resize(window, 480, 600)
    window.search.grab_focus()
    search(window)
    window.search.emit("stop-search")
    wait_for(lambda: window.sidebar_mode == "stations")
    assert not window.search.get_text()
    assert window.tuner_tabs["stations"].has_focus()


def test_compact_tuner_keeps_scrollbar_visible_when_stations_overflow(window):
    resize(window, 420, 500)
    scroller = window.station_list.get_ancestor(Gtk.ScrolledWindow)
    adjustment = scroller.get_vadjustment()
    wait_for(lambda: adjustment.get_upper() > adjustment.get_page_size() > 0)
    scrollbar = scroller.get_vscrollbar()
    assert scrollbar.get_mapped()
    assert not scroller.get_overlay_scrolling()


def test_compact_tuner_can_scroll_to_the_entire_last_station(window):
    resize(window, 420, 500)
    wait_for(window.station_list.get_mapped)
    scroller = window.station_list.get_ancestor(Gtk.ScrolledWindow)
    adjustment = scroller.get_vadjustment()
    assert adjustment.get_upper() > adjustment.get_page_size() > 0
    wait_for(lambda: window.station_list.get_last_child().get_height() > 0)
    adjustment.set_value(adjustment.get_upper() - adjustment.get_page_size())
    viewport = scroller.get_child()
    last_row = window.station_list.get_last_child()

    def last_row_is_visible():
        ok, bounds = last_row.compute_bounds(viewport)
        return ok and bounds.get_y() >= 0 and bounds.get_y() + bounds.get_height() <= viewport.get_height() + 1

    wait_for(last_row_is_visible)


def write_audio(path):
    with wave.open(str(path), "wb") as clip:
        clip.setparams((1, 2, 8000, 0, "NONE", "not compressed"))
        clip.writeframes(b"\0\0" * 8000 * 20)


@pytest.fixture
def clocked_audio(window, monkeypatch):
    """Use a real GStreamer pipeline without speaker output or end-of-file races."""
    monkeypatch.setattr(window.player, "_audio_sink_name", "fakesink")
    build = window.player._build_pipeline

    def clocked_test_pipeline():
        pipeline = build()
        pipeline.get_property("audio-sink").set_property("sync", True)
        return pipeline

    monkeypatch.setattr(window.player, "_build_pipeline", clocked_test_pipeline)


def test_surprise_me_plays_a_bundled_station(window, tmp_path, clocked_audio):
    audio = tmp_path / "surprise.wav"
    write_audio(audio)
    with window.catalog.db:
        window.catalog.db.execute("UPDATE stations SET url = ?", (audio.as_uri(),))
    # The button is hidden outside the compact layout (see above); its action is what this test covers.
    ids = {row["id"] for row in window._sidebar_rows}
    window.surprise_button.emit("clicked")
    wait_for(lambda: window.player.state == "playing")
    assert window.current_row["id"] in ids


def test_tuner_filters_description_and_playback(window, tmp_path, clocked_audio):
    audio = tmp_path / "filtered.wav"
    write_audio(audio)
    with window.catalog.db:
        window.catalog.db.execute("UPDATE stations SET url = ? WHERE id = 'radio-swiss-jazz'", (audio.as_uri(),))
    resize(window, 420, 500)
    wait_for(window.filter_button.get_mapped)
    window.filter_button.popup()
    wait_for(window.filter_controls["genre"].get_mapped)
    for field, value in (("format", "music"), ("genre", "Jazz")):
        window.filter_controls[field].set_selected(window.filter_options[field].index(value))
    assert [row["id"] for row in window._sidebar_rows] == ["radio-swiss-jazz"]
    row = window.station_list.get_first_child()
    assert "bebop" in row.get_tooltip_text().casefold()
    window.filter_button.popdown()
    row.get_child().get_first_child().get_first_child().emit("clicked")
    wait_for(lambda: window.player.state == "playing")
    assert window.current_row["id"] == "radio-swiss-jazz"
    assert window.queue == ["radio-swiss-jazz"]
    window.search.set_text("Classic")
    wait_for(lambda: window.side_stack.get_visible_child_name() == "empty")
    window.filter_button.popup()
    window.filter_clear.emit("clicked")
    assert [row["id"] for row in window._sidebar_rows] == ["radio-swiss-classic"]
    assert window.player.state == "playing"


def test_tuner_more_filters_compose_with_language(window):
    window.filter_button.popup()
    popover = window.filter_button.get_popover()
    popover.get_child().get_last_child().get_prev_sibling().set_expanded(True)
    wait_for(window.filter_controls["country"].get_mapped)
    wait_for(window.filter_controls["topic"].get_mapped)
    for field, value in (("country", "Switzerland"), ("language", "English")):
        window.filter_controls[field].set_selected(window.filter_options[field].index(value))
    assert window.side_stack.get_visible_child_name() == "empty"
    window.filter_controls["language"].set_selected(window.filter_options["language"].index("German"))
    assert [row["id"] for row in window._sidebar_rows] == ["radio-swiss-classic"]
    window.filter_clear.emit("clicked")
    assert window.sidebar_mode == "stations"
    assert len(window._sidebar_rows) == 4


def test_recent_and_resume_are_written_only_after_playback_starts(window, tmp_path, clocked_audio):
    audio = tmp_path / "listen.wav"
    write_audio(audio)
    with window.catalog.db:
        window.catalog.db.execute("UPDATE stations SET url = ? WHERE id = 'radio-swiss-jazz'", (audio.as_uri(),))
    search(window)
    window.station_list.emit("row-activated", window.station_list.get_first_child())
    assert window.player.state == "loading"
    assert not window.catalog.recent()
    assert window.state.last_station is None
    wait_for(lambda: window.player.state == "playing")
    assert [r["id"] for r in window.catalog.recent()] == ["radio-swiss-jazz"]
    assert AppState.load().last_station == "radio-swiss-jazz"


def test_failed_station_stays_selected_and_can_be_retried_in_compact_mode(window, tmp_path, clocked_audio):
    audio = tmp_path / "not-yet-available.wav"
    with window.catalog.db:
        window.catalog.db.execute("UPDATE stations SET url = ? WHERE id = 'kexp'", (audio.as_uri(),))
    resize(window, 420, 500)
    wait_for(window.station_list.get_mapped)
    window.station_list.emit("row-activated", window.station_list.get_first_child())
    assert window.player.state == "loading"
    assert window.play_status.get_label() == "Connecting"
    assert window.globe.playing is None
    wait_for(lambda: window.player.state == "reconnecting")
    assert window.play_status.get_label() == "Reconnecting"
    wait_for(lambda: window.player.state == "error", timeout_ms=7000)
    assert window.play_status.get_label() == "Unavailable"
    assert window.play_button.get_label() == "Retry" and window.play_button.get_mapped()
    elapsed = []
    GLib.timeout_add(850, lambda: elapsed.append(True) or GLib.SOURCE_REMOVE)
    wait_for(lambda: bool(elapsed))
    assert window.current_row["id"] == "kexp"  # never switch to the next station without a new action
    assert not window.catalog.recent()
    assert window.state.last_station is None
    write_audio(audio)
    window.play_button.emit("clicked")
    assert window.play_status.get_label() == "Connecting"
    wait_for(lambda: window.player.state == "playing")
    assert window.play_status.get_label() == "On air"
    assert window.globe.playing == window.playing_index is not None
    assert window.play_button.get_icon_name() == "fq-pause-symbolic"
    assert [r["id"] for r in window.catalog.recent()] == ["kexp"]


def test_compact_resize_keeps_the_same_audio_pipeline_and_station(window, tmp_path, clocked_audio):
    audio = tmp_path / "test-audio.wav"
    write_audio(audio)
    catalog = window.catalog
    with catalog.db:
        catalog.db.execute("UPDATE stations SET url = ? WHERE id = 'radio-swiss-jazz'", (audio.as_uri(),))
    search(window)
    window.station_list.emit("row-activated", window.station_list.get_first_child())
    wait_for(lambda: window.player.state == "playing" and (window.player.position_seconds() or 0) > 0)
    pipeline = window.player.pipeline
    for width, height, globe_visible in ((480, 600, False), (1200, 800, True)):
        resize(window, width, height)
        wait_for(lambda: window.globe.get_mapped() == globe_visible)
        assert window.player.pipeline is pipeline
        assert window.player.state == "playing"
        assert window.now_title.get_label() == "Radio Swiss Jazz"
        assert window.search.get_text() == "jazz"


def test_beta_uses_a_separate_application_id():
    assert FrequenzApp().get_application_id() == "se.laps.Frequenz.Beta"


def test_transport_search_and_volume_have_accessible_names(window):
    if os.environ.get("GTK_A11Y") == "none":
        pytest.skip("needs GTK's accessibility context; use GTK_A11Y=test under Xvfb")
    for control in (window.prev_button, window.play_button, window.next_button, window.volume, window.search):
        assert Gtk.test_accessible_has_property(control, Gtk.AccessibleProperty.LABEL), control


def test_gtk_renders_every_bundled_icon_at_toolbar_size(window):
    theme = Gtk.IconTheme.get_for_display(window.get_display())
    foreground = Gdk.RGBA()
    assert foreground.parse("#f5f5f5")
    missing = []
    for path in sorted(asset("icons/symbolic").glob("*.svg")):
        filename = path.name
        glyph = theme.lookup_icon(path.stem, [], 18, 1, Gtk.TextDirection.NONE,
                                  Gtk.IconLookupFlags.FORCE_SYMBOLIC)
        assert glyph.get_file().get_path() == str(path)
        snapshot = Gtk.Snapshot.new()
        glyph.snapshot_symbolic(snapshot, 18, 18, [foreground] * 4)
        node = snapshot.to_node()
        if node is None:
            missing.append(filename)
            continue
        png = window.get_renderer().render_texture(node, None).save_to_png_bytes()
        image = GdkPixbuf.Pixbuf.new_from_stream(Gio.MemoryInputStream.new_from_bytes(png), None)
        assert image.get_has_alpha()
        pixels = image.get_pixels()
        visible = sum(pixels[y * image.get_rowstride() + x * 4 + 3] >= 32
                      for y in range(image.get_height()) for x in range(image.get_width()))
        if visible < 6:
            missing.append(filename)
    assert not missing, f"blank or near-invisible toolbar icons: {missing}"


def descendants(widget):
    child = widget.get_first_child()
    while child:
        yield child
        yield from descendants(child)
        child = child.get_next_sibling()


def test_recent_rail_uses_a_history_glyph_without_changing_navigation(window):
    wait_for(window.recent_button.get_mapped)
    image = next(w for w in descendants(window.recent_button) if isinstance(w, Gtk.Image))
    assert image.get_icon_name() == "fq-history-symbolic"
    assert window.recent_button.get_tooltip_text() == "Recently played"
    window.recent_button.set_active(True)
    assert window.sidebar_mode == "recent"


@pytest.mark.parametrize("finish", ["flat", "studio"])
def test_light_search_and_filters_have_visible_edges_and_labels(window, finish):
    window.set_surface_style(finish)
    window.theme_light.set_active(True)
    resize(window, 500, 620)
    wait_for(window.filter_button.get_mapped)
    # Sample actual client-area pixels showing the widget and the surrounding surface.
    root = window.get_content()
    snapshot = Gtk.Snapshot.new()
    Gtk.WidgetPaintable.new(root).snapshot(snapshot, root.get_width(), root.get_height())
    png = window.get_renderer().render_texture(snapshot.to_node(), None).save_to_png_bytes()
    image = GdkPixbuf.Pixbuf.new_from_stream(Gio.MemoryInputStream.new_from_bytes(png), None)

    def lum(rgb):
        return sum(weight * (v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4)
                   for weight, v in zip((0.2126, 0.7152, 0.0722), rgb))

    def contrast(a, b):
        lo, hi = sorted((lum(a), lum(b)))
        return (hi + 0.05) / (lo + 0.05)

    def pixel_at(widget, dx, dy):
        ok, bounds = widget.compute_bounds(root)
        assert ok
        x, y = round(bounds.get_x() + dx), round(bounds.get_y() + dy)
        offset = y * image.get_rowstride() + x * image.get_n_channels()
        return [v / 255 for v in image.get_pixels()[offset:offset + 3]]

    def foreground(widget, bg):
        ink = widget.get_color()
        return [v * ink.alpha + b * (1 - ink.alpha) for v, b in zip((ink.red, ink.green, ink.blue), bg)]

    button_label = next(w for w in descendants(window.filter_button) if isinstance(w, Gtk.Label))
    filter_toggle = next(w for w in descendants(window.filter_button) if isinstance(w, Gtk.ToggleButton))
    for widget, label, name in ((window.search, window.search.get_delegate(), "Search"),
                                (filter_toggle, button_label, "Filters")):
        x = widget.get_width() // 2
        bg = pixel_at(widget, x, 5)
        assert contrast(foreground(label, bg), bg) >= 4.5, f"{finish} {name} text"
        panel = pixel_at(widget, x, -4)
        edge = max(contrast(pixel_at(widget, x, dy), panel) for dy in (0, 1, 2))
        assert edge >= 3, f"{finish} {name} edge is {edge:.2f}:1 against the panel"


def test_light_studio_tuner_has_readable_labels_and_icons(window):
    window.set_surface_style("studio")
    window.theme_light.set_active(True)
    resize(window, 500, 620)
    wait_for(window.tuner_nav.get_mapped)
    # Render the whole window: inactive tabs are a translucent tint over the window canvas, so a content-only
    # rendering has see-through pixels there (it measured dark-on-dark although the tabs read fine on screen).
    root = window
    snapshot = Gtk.Snapshot.new()
    Gtk.WidgetPaintable.new(root).snapshot(snapshot, root.get_width(), root.get_height())
    png = window.get_renderer().render_texture(snapshot.to_node(), None).save_to_png_bytes()
    image = GdkPixbuf.Pixbuf.new_from_stream(Gio.MemoryInputStream.new_from_bytes(png), None)

    def luminance(rgb):
        linear = [v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in rgb]
        return sum(v * weight for v, weight in zip(linear, (0.2126, 0.7152, 0.0722)))

    pixels = image.get_pixels()

    def contrast(widget, dx, dy):
        ok, bounds = widget.compute_bounds(root)
        assert ok
        x, y = round(bounds.get_x() + dx), round(bounds.get_y() + dy)
        offset = y * image.get_rowstride() + x * image.get_n_channels()
        assert image.get_n_channels() == 3 or pixels[offset + 3] == 255, "sampled a see-through pixel"
        background_rgb = [v / 255 for v in pixels[offset:offset + 3]]
        background = luminance(background_rgb)
        ink = widget.get_color()
        foreground = luminance([v * ink.alpha + b * (1 - ink.alpha)
                                for v, b in zip((ink.red, ink.green, ink.blue), background_rgb)])
        return (max(background, foreground) + 0.05) / (min(background, foreground) + 0.05)

    settings = window.tuner_nav.get_last_child().get_child()
    favorite = window.tuner_tabs["favorites"]
    title = next(w for w in descendants(window.station_list) if w.has_css_class("fq-row-title"))
    volume_icon = next(w for w in descendants(window.player_volume) if isinstance(w, Gtk.Image))
    assert contrast(favorite, 10, 10) >= 4.5, "inactive tab text"
    assert contrast(settings, -5, 0) >= 3, "settings gear"
    assert contrast(title, title.get_width() - 3, 5) >= 4.5, "station title against list surface"
    assert contrast(volume_icon, -4, 0) >= 3, "volume icon"
    window_icons = [w for w in descendants(root) if isinstance(w, Gtk.Image)
                    and (w.get_icon_name() or "").startswith("window-") and w.get_mapped()]
    assert window_icons
    assert all(contrast(w, 0, 0) >= 3 for w in window_icons), "client-side window controls"


def test_studio_finish_is_optional_persists_and_combines_with_light_or_dark(window):
    assert not window.has_css_class("fq-studio")
    dialog = open_preferences(window)
    try:
        studio_row = next((w for w in descendants(dialog) if isinstance(w, Adw.SwitchRow)
                           and w.get_title() == "Studio finish"), None)
        assert studio_row is not None, "Studio finish must be selectable from Appearance"
        assert not studio_row.get_active()
        studio_row.set_active(True)
        assert window.has_css_class("fq-studio")
        assert AppState.load().surface_style == "studio"
        window.theme_light.set_active(True)
        assert window.has_css_class("fq-studio") and window.has_css_class("fq-light")
        studio_row.set_active(False)
        assert not window.has_css_class("fq-studio") and window.has_css_class("fq-light")
        assert AppState.load().surface_style == "flat"
    finally:
        dialog.close()


def test_clearing_station_search_removes_stale_results(window):
    search(window)
    window.search.set_text("")
    wait_for(lambda: window.sidebar_mode == "stations")
    assert window.side_stack.get_visible_child_name() == "list"
    assert {row["id"] for row in window._sidebar_rows} == {
        "kexp", "radio-swiss-jazz", "radio-swiss-classic", "radio-swiss-pop",
    }


def test_empty_search_does_not_replace_an_explicit_favorites_view(window):
    search(window)
    window.favorites_button.set_active(True)
    assert window.sidebar_mode == "favorites"
    window.search.set_text("")
    # Let the delayed search finish via an idle observer started after the debounce.
    checked = []
    GLib.timeout_add(700, lambda: checked.append(True) or GLib.SOURCE_REMOVE)
    wait_for(lambda: bool(checked))
    assert window.sidebar_mode == "favorites"
