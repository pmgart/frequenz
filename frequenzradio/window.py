"""Main window: the globe, a station sidebar (place / search / favorites) and the player bar.

GTK, the local directory, and player commands run on the GLib main loop.
"""

from __future__ import annotations

import logging

import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")
from gi.repository import Adw, Gdk, Gio, GLib, GObject, Gtk, Pango  # noqa: E402

from . import __version__  # noqa: E402
from .directory import open_directory_catalog  # noqa: E402
from . import geo  # noqa: E402
from .globe import GlobeView, PlaceSet  # noqa: E402
from .paths import APP_ICON, APP_NAME, asset  # noqa: E402
from .osinfo import is_macos, primary_label  # noqa: E402
from .player import Player  # noqa: E402
from .state import AppState  # noqa: E402
from .discovery import FORMAT, NAMES as FACET_NAMES, LOOKUP, TERMS, norm  # noqa: E402
from .theme import apply_scheme, normalize, normalize_surface_style, other, window_class  # noqa: E402
from .preferences import open_preferences  # noqa: E402
from .text import monogram  # noqa: E402
from .widgets import (  # noqa: E402
    PLAYBACK_STATUS, SignalStrip, LiveCard, Rail, SectionHeading, icon, label_control, label_favorite,
)

log = logging.getLogger("frequenzradio.window")

# States in which the primary button shows pause: the stream runs or is starting.
PAUSE_STATES = frozenset({"playing", "buffering", "loading", "reconnecting"})
PLAYER_HEIGHT = 80
COMPACT_MAX_WIDTH = 1080
COMPACT_PLAYER_HEIGHT = 88


def _field(row, key, default=None):
    """Read an optional column from a sqlite Row or a dict."""
    try:
        value = row[key]
    except (IndexError, KeyError):
        return default
    return default if value is None else value


def _tier_counts_text(counts: dict) -> str:
    return f"{counts.get('verified', 0)} verified · {counts.get('checked', 0)} checked"


def _primary_mask() -> Gdk.ModifierType:
    """Modifier for the main shortcuts: Control everywhere, and Command as well on macOS."""
    mask = Gdk.ModifierType.CONTROL_MASK
    if is_macos():
        mask |= Gdk.ModifierType.META_MASK
    return mask


def option_label(key, value):
    if key == "format":
        return FORMAT.get(value, value)
    if isinstance(value, tuple):
        name, country, *rest = value
        region = " · ".join(filter(None, rest))
        return ", ".join(filter(None, (name, region, country)))
    return value


class FacetMenu(Gtk.MenuButton):
    """Populate only an opened picker. Never build thousands of city widgets on startup."""

    def __init__(self, owner, key):
        super().__init__(label=FACET_NAMES[key])
        self.key, self.owner, self.picks = key, owner, []
        self.pop = Gtk.Popover()
        self.set_popover(self.pop)
        column = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=5)
        self.pop.set_child(column)
        self.entry = Gtk.SearchEntry(
            placeholder_text="Find " + FACET_NAMES[key].lower() + "…"
        )
        column.append(self.entry)
        self.entry.connect("search-changed", lambda *_: self.populate())
        self.reset = Gtk.Button(label="Any · clear selection")
        self.reset.connect("clicked", lambda *_: self.set_selected(0))
        column.append(self.reset)
        self.listing = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=2)
        self.scroll = Gtk.ScrolledWindow(
            child=self.listing, min_content_width=280, min_content_height=220
        )
        self.scroll.set_policy(Gtk.PolicyType.NEVER, Gtk.PolicyType.AUTOMATIC)
        column.append(self.scroll)
        self.pop.connect("show", lambda *_: self.populate())

    def set_selected(self, number):
        self.picks = [self.owner.filter_options[self.key][number]] if number else []
        self.change()

    def get_selected(self):
        return (
            self.owner.filter_options[self.key].index(self.picks[0])
            if self.picks
            else 0
        )

    def change(self):
        self.set_label(FACET_NAMES[self.key] + (" •" if self.picks else ""))
        self.owner._on_filters_changed(self.key)
        if self.pop.get_visible():
            self.update_checks()

    def toggle(self, value):
        if value in self.picks:
            self.picks.remove(value)
        else:
            if self.key == "genre":
                related = self.owner.catalog.discovery.related
                self.picks = [
                    v
                    for v in self.picks
                    if not related(v, value) and not related(value, v)
                ]
            self.picks.append(value)
        self.change()

    def update_checks(self):
        rel = self.owner.catalog.discovery.related
        self.busy = True
        for v, b in self.checks.items():
            b.set_active(v in self.picks)
            b.set_inconsistent(
                self.key == "genre" and any(rel(v, p) for p in self.picks)
            )
        self.busy = False

    def populate(self, limit=50):
        index = self.owner.catalog.discovery
        strict = self.owner.strict.get_active()
        scope = self.owner.catalog.discovery_scope(self.owner.search.get_text(), strict)
        counts = index.counts(self.key, self.owner._active_filters(), scope, strict)
        query = norm(self.entry.get_text())
        alias = TERMS.get(LOOKUP.get(query), (None, None))[1]
        while self.listing.get_first_child():
            self.listing.remove(self.listing.get_first_child())
        self.checks = {}
        values = self.owner.filter_options[self.key][1:]
        if self.key == "genre":
            values = sorted(
                values, key=lambda v: not LOOKUP.get(norm(v), "").startswith("family.")
            )
        values = sorted(values, key=lambda v: v not in self.picks)
        for v in values:
            name = option_label(self.key, v)
            if query not in norm(name) and v != alias and v not in self.picks:
                continue
            if len(self.checks) >= limit:
                more = Gtk.Button(label="Show more")
                more.connect("clicked", lambda *_: self.populate(limit + 100))
                self.listing.append(more)
                break
            if self.key == "genre":
                parents = sorted(p for p in values if index.related(p, v))
                if parents:
                    name += "  ·  " + " / ".join(parents)
            b = Gtk.CheckButton(label=f"{name}  ({counts.get(v, 0)})")
            b.set_tooltip_text(name)
            label = b.get_last_child()
            if isinstance(label, Gtk.Label):
                label.set_max_width_chars(36)
                label.set_wrap(True)
            b.connect("toggled", lambda _, v=v: None if self.busy else self.toggle(v))
            self.checks[v] = b
            self.listing.append(b)
        self.update_checks()


class MainWindow(Adw.ApplicationWindow):
    __gtype_name__ = "RGMainWindow"

    def __init__(self, app: Adw.Application) -> None:
        super().__init__(application=app, title=APP_NAME)
        self.set_default_size(1280, 840)
        self.set_size_request(420, 500)
        self.catalog = open_directory_catalog()
        self.station_descriptions = self.catalog.tuner_descriptions()
        self._resetting_filters = False
        self._beta_place: dict[str, str] = {}
        self.state = AppState.load()
        self.theme = normalize(self.state.theme)
        self.add_css_class(window_class(self.theme))
        if self.theme == "glass":
            self.add_css_class("fq-light")
        if self.state.surface_style == "studio":
            self.add_css_class("fq-studio")
        apply_scheme(self.theme)
        self.places: PlaceSet | None = None
        self.selected_index: int | None = None
        self.playing_index: int | None = None
        self.current_row = None  # sqlite row of the station being played
        self._pending_listen: str | None = None
        self.queue: list[str] = []
        self.queue_index: int | None = None
        self.sidebar_mode = "empty"
        self._sidebar_rows: list = []
        self._rendered = 0
        self._more_row = None
        self._closing = False
        self._search_timeout = 0
        self._suppress_volume = False
        self._zoom_guard = False
        self.compact = False

        self.player = Player()
        self.player.on_state = self._on_player_state
        self.player.on_title = self._on_player_title
        self.player.on_error = self._on_player_error
        self.player.set_volume(self.state.volume)

        self._build_ui()
        self._install_actions()
        self._install_keys()
        self.connect("close-request", self._on_close_request)
        GLib.timeout_add_seconds(10, self._persist_view)

        self._reload_places()
        self._map_timer = GLib.timeout_add_seconds(8, self._refresh_map)
        self._show_stations()
        self._restore_last_station()

    # -- layout ------------------------------------------------------------------
    def _build_ui(self) -> None:
        header = self._build_header()
        self.rail = self._build_rail()
        self.zoom_scale = self._build_zoom_scale()
        self.globe_note = Gtk.Label(css_classes=["fq-globe-note"], halign=Gtk.Align.CENTER,
                                    valign=Gtk.Align.CENTER, wrap=True, visible=False)
        self.globe_note.set_can_target(False)
        self.globe = GlobeView(
            asset("atlas"),
            on_select=self._on_globe_select,
            on_hover=self._on_globe_hover,
            on_focus=lambda index: None,
            on_zoom=self._on_zoom_changed,
        )
        self.globe.yaw, self.globe.pitch, self.globe.dist = (
            self.state.yaw, self.state.pitch, geo.clamp_distance(self.state.dist))
        self.globe.auto_rotate = self.state.auto_rotate
        self.globe.set_palette(self.state.globe_palette)
        self.globe.set_appearance(self.theme)
        overlay = Gtk.Overlay()
        self.globe.set_margin_top(50)
        self.globe.set_margin_bottom(50)
        overlay.set_child(self.globe)

        self.hover_label = Gtk.Label(css_classes=["rg-hover"], halign=Gtk.Align.START, valign=Gtk.Align.START)
        self.hover_label.set_visible(False)
        self.hover_label.set_can_target(False)
        overlay.add_overlay(self.hover_label)
        overlay.add_overlay(self.globe_note)
        overlay.add_overlay(self._build_zoom_controls())

        self.split = Adw.OverlaySplitView()
        self.split.set_content(overlay)
        self.panel = self._build_panel()
        self.header = header
        self.header.pack_end(self.search_row)
        self.split.set_sidebar(self.panel)
        self.split.set_sidebar_position(Gtk.PackType.END)
        self.split.set_min_sidebar_width(302)
        self.split.set_max_sidebar_width(410)
        self.split.set_sidebar_width_fraction(0.275)
        self.split.set_hexpand(True)
        self.sidebar_button.bind_property(
            "active", self.split, "show-sidebar",
            GObject.BindingFlags.SYNC_CREATE | GObject.BindingFlags.BIDIRECTIONAL,
        )

        self.wide_body = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL)
        self.rail.set_valign(Gtk.Align.CENTER)
        self.rail.set_margin_start(20)
        self.wide_body.append(self.rail)
        self.wide_body.append(self.split)
        self.compact_body = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, visible=False)
        body = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
        for layout in (self.wide_body, self.compact_body):
            layout.set_vexpand(True)
            body.append(layout)

        self.player_bar = self._build_player_bar()
        bottom = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
        bottom.add_css_class("fq-bottom")
        bottom.append(self.player_bar)

        self.toasts = Adw.ToastOverlay()
        self.toasts.set_child(body)
        toolbar = Adw.ToolbarView()
        toolbar.add_top_bar(header)
        toolbar.add_bottom_bar(bottom)
        toolbar.set_content(self.toasts)
        self.set_content(toolbar)

        breakpoint = Adw.Breakpoint.new(Adw.BreakpointCondition.parse(f"max-width: {COMPACT_MAX_WIDTH}px"))
        breakpoint.connect("apply", lambda *_: self._set_compact(True))
        breakpoint.connect("unapply", lambda *_: self._set_compact(False))
        self.add_breakpoint(breakpoint)

    def _set_compact(self, compact: bool) -> None:
        """Move the existing tuner, keeping the search widgets and player instance intact."""
        self.compact = compact
        focus = self.get_focus()
        restore_focus = focus is not None and focus.is_ancestor(self.panel)
        if compact:
            self.header.remove(self.search_row)
            self.panel.prepend(self.search_row)
            self.add_css_class("fq-compact")
            self.split.set_sidebar(None)
            self.wide_body.set_visible(False)
            self.compact_body.append(self.panel)
            self.compact_body.set_visible(True)
            if self.sidebar_mode in ("empty", "place"):
                self._show_stations()
        else:
            self.panel.remove(self.search_row)
            self.header.pack_end(self.search_row)
            self.remove_css_class("fq-compact")
            self.compact_body.remove(self.panel)
            self.compact_body.set_visible(False)
            self.split.set_sidebar(self.panel)
            self.wide_body.set_visible(True)
            if self.sidebar_mode != "empty" or restore_focus:
                self.split.set_show_sidebar(True)
        self.tagline.set_visible(not compact)
        self.brand_text.set_visible(not compact)
        self.brand_icon.set_pixel_size(36 if compact else 46)
        self.brand_icon.get_parent().set_margin_start(3 if compact else 10)
        self.experimental_button.set_label(self.directory_label.replace("All stations · ", "All · ")
                                           if compact else self.directory_label)
        self.signal.set_visible(not compact)
        self.now_tile.set_visible(not compact)
        self.search.set_size_request(-1 if compact else 190, -1)
        self.search_row.set_hexpand(compact)
        self.brand_rule.set_visible(not compact)
        self.live_card.set_visible(not compact)
        self.tuner_nav.set_visible(compact)
        self._sync_tuner_tabs()
        self._sync_surprise_button()
        self.controls.set_spacing(3 if compact else 9)
        self.player_info.set_margin_start(8 if compact else 16)
        self.player_info.set_size_request(70 if compact else 160,-1)
        self.player_info.set_spacing(8 if compact else 16)
        tile_size = 32 if compact else 42
        self.now_tile.set_size_request(tile_size, tile_size)
        self.player_volume.set_margin_end(12 if compact else 28)
        self.player_volume.set_spacing(8 if compact else 12)
        self.panel.set_spacing(10)
        inset = 14 if compact else 16
        self.panel.set_margin_top(inset)
        self.panel.set_margin_start(inset)
        self.panel.set_margin_end(inset)
        self.panel.set_margin_bottom(14 if compact else 20)
        self.player_bar.set_size_request(-1, COMPACT_PLAYER_HEIGHT if compact else PLAYER_HEIGHT)
        self.volume.set_size_request(68 if compact else 120, -1)
        if restore_focus:
            focus.grab_focus()

    def _build_header(self) -> Adw.HeaderBar:
        header = Adw.HeaderBar(css_classes=["fq-header"])
        header.set_title_widget(Gtk.Box())  # no centred window title: the wordmark sits at the left
        brand = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=12, valign=Gtk.Align.CENTER,
                        margin_start=10)
        self.brand_icon = Gtk.Image.new_from_file(str(asset("brand.png")))
        self.brand_icon.set_pixel_size(46)
        brand.append(self.brand_icon)
        self.brand_text = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=2)
        word = Gtk.Box(spacing=8)
        word.append(Gtk.Label(label="FREQUENZ", css_classes=["fq-wordmark"]))
        self.brand_rule = Gtk.Label(label="BETA", css_classes=["fq-beta"])
        self.tagline = Gtk.Label(label="THE WORLD IS ON AIR", css_classes=["fq-tagline"])
        word.append(self.brand_rule)
        self.brand_text.append(word)
        self.tagline.set_xalign(0)
        self.tagline.set_label(self._tagline_text("THE WORLD IS ON AIR"))
        self.brand_text.append(self.tagline)
        brand.append(self.brand_text)
        header.pack_start(brand)

        switch = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=2, valign=Gtk.Align.CENTER,
                         margin_end=8, css_classes=["fq-theme-switch"])
        self.theme_light = Gtk.ToggleButton(icon_name="fq-sun-symbolic", tooltip_text="Light theme",
                                            css_classes=["flat", "fq-theme-option"])
        self.theme_dark = Gtk.ToggleButton(icon_name="fq-moon-symbolic", tooltip_text="Dark theme",
                                           css_classes=["flat", "fq-theme-option"])
        self.theme_glass = Gtk.ToggleButton(icon_name="fq-glass-symbolic", tooltip_text="Gradient & Glass",
                                            css_classes=["flat", "fq-theme-option"])
        self.theme_glass.set_group(self.theme_light)
        self.theme_dark.set_group(self.theme_light)
        for button in (self.theme_light, self.theme_glass, self.theme_dark):
            label_control(button, button.get_tooltip_text())
            button.connect("toggled", self._on_theme_toggled)
            switch.append(button)
        header.pack_end(switch)
        from .experimental import visible_count
        label = "All stations"
        try:
            total = self.catalog.stats().stations + visible_count()
            label = f"All stations · {total:,}"
        except (OSError, ValueError, KeyError, TypeError):
            log.exception("Experimental manifest unavailable")
        self.directory_label = label
        self.experimental_button = Gtk.Button(label=label, tooltip_text="Search verified and experimental stations together")
        label_control(self.experimental_button, label)
        self.experimental_button.set_valign(Gtk.Align.CENTER)
        self.experimental_button.connect("clicked", self._open_experimental)
        header.pack_end(self.experimental_button)
        self._sync_theme_toggles()
        return header

    def _tagline_text(self, lead: str) -> str:
        counts = self.catalog.tier_counts()
        text = f"{lead}   ·   {counts['verified']} VERIFIED"
        if counts.get("checked"):
            text += f"   ·   {counts['checked']} CHECKED"
        return text

    def directory_total(self, count):
        self._refresh_map()
        self.directory_label = f"All stations · {count:,}"
        self.experimental_button.set_label(f"All · {count:,}" if self.compact else self.directory_label)
        label_control(self.experimental_button, self.directory_label)

    def _open_experimental(self, _button) -> None:
        from .experimental import show
        try:
            show(self)
        except (OSError, ValueError, RuntimeError) as exc:
            log.exception("failed to open the combined private catalog")
            self.toasts.add_toast(Adw.Toast(title=str(exc)))

    def _build_rail(self) -> Rail:
        rail = Rail()
        self.globe_button = rail.add_toggle("globe", "fq-globe-symbolic", "Globe", active=True)
        self.sidebar_button = rail.add_toggle("panel", "fq-radio-symbolic", "Show station panel", active=True,
                                style="fq-rail-panel")
        self.favorites_button = rail.add_toggle("favorites", "fq-heart-symbolic", "Favorites")
        self.recent_button = rail.add_toggle("recent", "fq-history-symbolic", "Recently played")
        self.favorites_button.set_group(self.globe_button)
        self.recent_button.set_group(self.globe_button)
        for button in (self.globe_button, self.favorites_button, self.recent_button):
            button.connect("toggled", self._on_rail_toggled)
        rail.add_button("shuffle", "fq-shuffle-symbolic", "Surprise me (R)").connect("clicked", lambda *_: self.play_random())
        preferences = rail.add_button("settings", "fq-settings-symbolic", "Preferences")
        preferences.connect("clicked", lambda *_: open_preferences(self))
        return rail

    def _build_panel(self) -> Gtk.Box:
        panel = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=10, css_classes=["fq-panel"],
                        margin_top=18, margin_start=8, margin_end=15, margin_bottom=12)
        self.search = Gtk.SearchEntry(placeholder_text="Search stations, places or countries",
                                      css_classes=["fq-search"])
        label_control(self.search, "Search stations, places or countries")
        self.search.connect("search-changed", self._on_search_changed)
        self.search.connect("activate", lambda *_: self._run_search(self.search.get_text()))
        self.search.connect("stop-search", self._stop_search)
        search_row = Gtk.Box(spacing=8)
        self.search.set_valign(Gtk.Align.CENTER)
        self.search.set_hexpand(True)
        self.search.set_size_request(190, -1)
        self.search.set_property("placeholder-text", "Search stations…")
        search_row.append(self.search)
        filters = self._build_station_filters()
        self.primary_genre = self.filter_controls["genre"]
        search_row.append(self.primary_genre)
        search_row.append(filters)
        self.search_row = search_row
        search_row.set_hexpand(False)

        self.tuner_nav = self._build_tuner_nav()
        panel.append(self.tuner_nav)
        panel.append(self.chip_bar)

        self.live_card = LiveCard()
        self.live_card.set_visible(True)
        self.fav_button = self.live_card.fav_button
        self.fav_button.connect("toggled", self._on_fav_button_toggled)
        panel.append(self.live_card)

        self.side_title = SectionHeading()
        self.surprise_button = Gtk.Button(label="Surprise me", tooltip_text="Play a random station (R)",
                                          visible=False, css_classes=["fq-surprise"])
        self.surprise_button.connect("clicked", lambda *_: self.play_random())
        self.side_title.append(self.surprise_button)
        self.surprise_button.set_size_request(0, -1)
        panel.append(self.side_title)

        self.side_stack = Gtk.Stack(vexpand=True)
        # A persistent thumb makes stations below the fold discoverable in short windows.
        scroller = Gtk.ScrolledWindow(vexpand=True, overlay_scrolling=False,
                                      hscrollbar_policy=Gtk.PolicyType.NEVER)
        self.station_list = Gtk.ListBox(selection_mode=Gtk.SelectionMode.NONE, css_classes=["fq-list"])
        self.station_list.connect("row-activated", self._on_row_activated)
        scroller.set_child(self.station_list)
        self.side_stack.add_named(scroller, "list")
        self.empty_page = Adw.StatusPage(icon_name="fq-radio-symbolic", title="No stations here",
                                         description="Pick a place on the globe, or search above.")
        self.side_stack.add_named(self.empty_page, "empty")
        panel.append(self.side_stack)
        self.side_title.set_title("Stations")
        self.empty_page.set_title("Pick a place")
        self.empty_page.set_description("Click a dot on the globe, search above, or press R for a random station.")
        self.side_stack.set_visible_child_name("empty")
        return panel

    def _build_station_filters(self):
        self.filter_options = {
            k: ("", *self.catalog.tuner_options(k)) for k in FACET_NAMES
        }
        self.filter_button = Gtk.MenuButton(
            label="Filters", valign=Gtk.Align.CENTER, css_classes=["fq-filter"]
        )
        label_control(self.filter_button, "Station filters")
        popover = Gtk.Popover(css_classes=["fq-filter-popover"])
        self.filter_button.set_popover(popover)
        fields = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=6)
        popover.set_child(fields)
        self.origin_note = Gtk.Label(
            label="Original labels included · suggestions hidden",
            css_classes=["caption"],
        )
        fields.append(self.origin_note)
        self.filter_controls = {k: FacetMenu(self, k) for k in FACET_NAMES}
        self.filter_controls["genre"].set_valign(Gtk.Align.CENTER)
        for k in ("format", "country", "region", "city", "language"):
            fields.append(self.filter_controls[k])
        others = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=5)
        self.strict = Gtk.CheckButton(label="Reviewed content labels only")
        self.strict.connect("toggled", self._on_filters_changed)
        others.append(self.strict)
        for k in ("topic", "programming", "era", "collection", "tier", "legacy"):
            others.append(self.filter_controls[k])
        self.more = Gtk.Expander(
            label="More filters",
            child=Gtk.ScrolledWindow(child=others, min_content_height=132),
        )
        fields.append(self.more)
        self.filter_clear = Gtk.Button(label="Clear filters", sensitive=False)
        self.filter_clear.connect("clicked", self._clear_filters)
        fields.append(self.filter_clear)
        self.chips = Gtk.Box(spacing=4)
        self.chip_bar = Gtk.ScrolledWindow(
            child=self.chips, visible=False, min_content_height=46
        )
        self.chip_bar.set_policy(Gtk.PolicyType.AUTOMATIC, Gtk.PolicyType.NEVER)
        return self.filter_button

    def _active_filters(self):
        return {
            k: list(control.picks)
            for k, control in self.filter_controls.items()
            if control.picks
        }

    def _on_filters_changed(self, *args):
        if self._resetting_filters:
            return
        filters = self._active_filters()
        if "speech" in filters.get("format", ()):
            self.more.set_expanded(True)
        countries = filters.get("country")
        regions = filters.get("region")
        idx = self.catalog.discovery
        regional = idx.match({"region": regions}) if regions else None
        for key in ("region", "city"):
            values = [
                v
                for v, ids in idx.index[False][key].items()
                if v in filters.get(key, ())
                or (
                    (not countries or v[1] in countries)
                    and (
                        key != "city"
                        or regional is None
                        or not ids.isdisjoint(regional)
                    )
                )
            ]
            self.filter_options[key] = (
                "",
                *sorted(values, key=lambda v: str(v).casefold()),
            )
        while self.chips.get_first_child():
            self.chips.remove(self.chips.get_first_child())
        self.origin_note.set_label(
            "Reviewed content · original languages"
            if self.strict.get_active()
            else "Original labels included · suggestions hidden"
        )
        count = sum(map(len, filters.values())) + int(self.strict.get_active())
        if count:
            clear = Gtk.Button(label="Clear filters")
            clear.connect("clicked", self._clear_filters)
            self.chips.append(clear)
        if self.strict.get_active():
            b = Gtk.Button(label="Reviewed only ×")
            b.connect("clicked", lambda *_: self.strict.set_active(False))
            self.chips.append(b)
        for key, values in filters.items():
            for v in values:
                b = Gtk.Button(label=option_label(key, v) + " ×")
                b.connect(
                    "clicked", lambda _, k=key, v=v: self.filter_controls[k].toggle(v)
                )
                self.chips.append(b)
        self.chip_bar.set_visible(bool(count))
        self.filter_button.set_label(f"Filters ({count})" if count else "Filters")
        label_control(self.filter_button, f"Station filters, {count} active")
        self.filter_clear.set_sensitive(bool(count))
        self._run_search(self.search.get_text())

    def _clear_filters(self, *_args):
        self._resetting_filters = True
        for control in self.filter_controls.values():
            control.set_selected(0)
        self.strict.set_active(False)
        self._resetting_filters = False
        self.filter_button.popdown()
        self._on_filters_changed()

    def _build_tuner_nav(self) -> Gtk.Box:
        row = Gtk.Box(spacing=10, visible=False)
        tabs = Gtk.Box(homogeneous=True, hexpand=True, css_classes=["linked"])
        self.tuner_tabs: dict[str, Gtk.ToggleButton] = {}
        for key, label in (("stations", "Stations"), ("favorites", "Favorites"), ("recent", "Recent")):
            button = Gtk.ToggleButton(label=label, css_classes=["fq-tuner-tab"])
            if key != "stations":
                button.set_group(self.tuner_tabs["stations"])
            button.connect("toggled", self._on_tuner_tab, key)
            self.tuner_tabs[key] = button
            tabs.append(button)
        row.append(tabs)
        settings = Gtk.Button(icon_name="fq-settings-symbolic", tooltip_text="Preferences",
                              action_name="win.preferences", css_classes=["flat", "fq-tuner-tab"])
        label_control(settings, "Preferences")
        row.append(settings)
        return row

    def _on_tuner_tab(self, button: Gtk.ToggleButton, key: str) -> None:
        if not button.get_active() or not self.compact:
            return
        self.search.set_text("")
        if self._search_timeout:
            GLib.source_remove(self._search_timeout)
            self._search_timeout = 0
        if self._matches is not None and not self._active_filters():
            self._set_matches(None)
        {"stations": self._show_stations, "favorites": self._show_favorites,
         "recent": self._show_recent}[key]()

    def _sync_tuner_tabs(self) -> None:
        key = self.sidebar_mode if self.sidebar_mode in ("favorites", "recent") else "stations"
        for button in self.tuner_tabs.values():
            button.handler_block_by_func(self._on_tuner_tab)
        self.tuner_tabs[key].set_active(True)
        for button in self.tuner_tabs.values():
            button.handler_unblock_by_func(self._on_tuner_tab)

    def _build_zoom_scale(self) -> Gtk.Scale:
        scale = Gtk.Scale.new_with_range(Gtk.Orientation.VERTICAL, 0.0, 1.0, 0.01)
        scale.set_draw_value(False)
        scale.set_size_request(-1, 150)
        scale.set_tooltip_text("Zoom: drag here, or scroll over the globe")
        label_control(scale, "Globe zoom")
        scale.add_css_class("fq-zoom-scale")
        scale.connect("value-changed", self._on_zoom_slider)
        return scale

    def _build_zoom_controls(self) -> Gtk.Box:
        controls = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=6, css_classes=["fq-zoom"],
                           halign=Gtk.Align.END, valign=Gtk.Align.END, margin_end=12, margin_bottom=20)
        zoom_in = Gtk.Button(child=icon("fq-plus-symbolic", 18), tooltip_text="Zoom in one level (+)",
                             css_classes=["flat", "fq-zoom-button"])
        label_control(zoom_in, "Zoom in")
        zoom_in.connect("clicked", lambda *_: self.globe.zoom_step(1))
        zoom_out = Gtk.Button(child=icon("fq-minus-symbolic", 18), tooltip_text="Zoom out one level (\u2212)",
                              css_classes=["flat", "fq-zoom-button"])
        label_control(zoom_out, "Zoom out")
        zoom_out.connect("clicked", lambda *_: self.globe.zoom_step(-1))
        controls.append(zoom_in)
        self.zoom_scale.set_visible(False)
        controls.append(self.zoom_scale)
        controls.append(zoom_out)
        return controls

    def _build_player_bar(self) -> Gtk.Box:
        bar = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, css_classes=["rg-player"])
        bar.set_size_request(-1, PLAYER_HEIGHT)

        info = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=16, valign=Gtk.Align.CENTER,
                       margin_start=24)
        self.player_info = info
        self.now_tile = Gtk.Label(label="•", css_classes=["fq-tile"], valign=Gtk.Align.CENTER)
        self.now_tile.set_size_request(42, 42)
        text = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=2, valign=Gtk.Align.CENTER, hexpand=True)
        self.now_title = Gtk.Label(label="Radio idle", xalign=0, ellipsize=Pango.EllipsizeMode.END,
                                   css_classes=["rg-title"], max_width_chars=40)
        self.now_sub = Gtk.Label(xalign=0,
                                 ellipsize=Pango.EllipsizeMode.END, css_classes=["fq-place"], hexpand=True)
        self.play_status = Gtk.Label(xalign=0, visible=False, css_classes=["fq-play-status"],
                                     ellipsize=Pango.EllipsizeMode.END, accessible_role=Gtk.AccessibleRole.STATUS)
        heading = Gtk.Box(spacing=8)
        heading.append(self.now_title)
        heading.append(self.play_status)
        self.track = Gtk.Label(xalign=0, visible=False, css_classes=["fq-track"],
                               max_width_chars=36, ellipsize=Pango.EllipsizeMode.END)
        text.append(heading)
        text.append(self.now_sub)
        text.append(self.track)
        info.append(self.now_tile)
        info.append(text)
        info.set_hexpand(True)
        info.set_size_request(160, -1)

        self.prev_button = Gtk.Button(icon_name="fq-skip-back-symbolic", tooltip_text="Previous (←)",
                                      css_classes=["flat", "circular", "fq-transport"])
        self.prev_button.connect("clicked", lambda *_: self.play_relative(-1))
        self.play_button = Gtk.Button(icon_name="fq-play-symbolic", tooltip_text="Play / pause (Space)", sensitive=False,
                                      css_classes=["circular", "rg-play"])
        self.play_button.connect("clicked", lambda *_: self.toggle_play())
        self.next_button = Gtk.Button(icon_name="fq-skip-forward-symbolic", tooltip_text="Next (→)",
                                      css_classes=["flat", "circular", "fq-transport"])
        self.next_button.connect("clicked", lambda *_: self.play_relative(1))
        label_control(self.prev_button, "Previous station")
        label_control(self.play_button, "Play radio")
        label_control(self.next_button, "Next station")
        controls = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=9, valign=Gtk.Align.CENTER,
                           css_classes=["fq-player-controls"])
        self.controls = controls
        controls.append(Gtk.Separator(orientation=Gtk.Orientation.VERTICAL, css_classes=["fq-rule"]))
        for button in (self.prev_button, self.play_button, self.next_button):
            controls.append(button)
        controls.append(Gtk.Separator(orientation=Gtk.Orientation.VERTICAL, css_classes=["fq-rule"]))
        bar.append(controls)
        bar.append(info)
        self.signal = SignalStrip()
        bar.append(self.signal)

        right = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=12, valign=Gtk.Align.CENTER,
                        margin_end=28)
        self.player_volume = right
        right.append(Gtk.Box(hexpand=True))
        volume_icon = icon("fq-volume-2-symbolic", 20)
        volume_icon.add_css_class("fq-volume-icon")
        right.append(volume_icon)
        self.volume = Gtk.Scale.new_with_range(Gtk.Orientation.HORIZONTAL, 0.0, 1.0, 0.02)
        label_control(self.volume, "Volume")
        self.volume.set_size_request(120, -1)
        self.volume.set_draw_value(False)
        self.volume.set_value(self.state.volume)
        self.volume.connect("value-changed", self._on_volume_changed)
        right.append(self.volume)
        right.set_hexpand(False)
        bar.append(right)
        return bar

    def _on_theme_toggled(self, button) -> None:
        if button.get_active():
            self.set_theme_name("light" if button is self.theme_light else "glass" if button is self.theme_glass else "dark")

    def _sync_theme_toggles(self) -> None:
        for button, theme in ((self.theme_light, "light"), (self.theme_glass, "glass"), (self.theme_dark, "dark")):
            button.handler_block_by_func(self._on_theme_toggled)
            button.set_active(self.theme == theme)
            button.handler_unblock_by_func(self._on_theme_toggled)

    def set_theme_name(self, theme_name: str) -> None:
        """Switch the design tokens (dark or light) and remember the choice."""
        theme = normalize(theme_name)
        if theme == self.theme:
            return
        self.theme = theme
        for name in ("fq-dark", "fq-light", "fq-glass"):
            self.remove_css_class(name)
        self.add_css_class(window_class(self.theme))
        if self.theme == "glass":
            self.add_css_class("fq-light")
        apply_scheme(self.theme)
        self.globe.set_appearance(self.theme)
        self.state.theme = self.theme
        self.state.save()
        self._sync_theme_toggles()

    def set_surface_style(self, value: str) -> None:
        style = normalize_surface_style(value)
        if style == self.state.surface_style:
            return
        if style == "studio":
            self.add_css_class("fq-studio")
        else:
            self.remove_css_class("fq-studio")
        self.state.surface_style = style
        self.state.save()

    # -- actions and keys --------------------------------------------------------
    def _install_actions(self) -> None:
        for name, callback in [
            ("about", lambda *_: self._show_about()),
            ("shortcuts", lambda *_: self._show_shortcuts()),
            ("theme", lambda *_: self.set_theme_name(other(self.theme))),
            ("preferences", lambda *_: open_preferences(self)),
        ]:
            action = Gio.SimpleAction.new(name, None)
            action.connect("activate", callback)
            self.add_action(action)

    def _install_keys(self) -> None:
        controller = Gtk.EventControllerKey.new()
        controller.connect("key-pressed", self._on_key_pressed)
        self.add_controller(controller)

    def _on_key_pressed(self, controller, keyval, keycode, state) -> bool:
        name = Gdk.keyval_name(keyval) or ""
        ctrl = bool(state & _primary_mask())
        if ctrl and name.lower() == "f":
            self._focus_search()
            return True
        focus = self.get_focus()
        if isinstance(focus, Gtk.Editable):
            if name == "Escape":
                self._stop_search()
                return True
            return False
        if self.compact and name in ("plus", "equal", "minus", "0", "a"):
            return False
        actions = {
            "space": self.toggle_play,
            "Left": lambda: self.play_relative(-1),
            "Right": lambda: self.play_relative(1),
            "p": lambda: self.play_relative(-1),
            "n": lambda: self.play_relative(1),
            "f": self.toggle_current_favorite,
            "r": self.play_random,
            "slash": self._focus_search,
            "plus": lambda: self.globe.zoom_step(1),
            "equal": lambda: self.globe.zoom_step(1),
            "minus": lambda: self.globe.zoom_step(-1),
            "0": self.globe.reset_view,
            "a": lambda: self.set_auto_rotate(not self.globe.auto_rotate),
            "Escape": self._clear_selection,
        }
        action = actions.get(name)
        if action is None:
            return False
        action()
        return True

    def _focus_search(self) -> None:
        if not self.compact:
            self.split.set_show_sidebar(True)
        self.search.grab_focus()

    def _stop_search(self, *_args) -> None:
        self.search.set_text("")
        self._run_search("")
        if self.compact:
            key = self.sidebar_mode if self.sidebar_mode in ("favorites", "recent") else "stations"
            self.tuner_tabs[key].grab_focus()

    # -- catalog views -----------------------------------------------------------
    def _reload_places(self) -> None:
        if self._closing:
            return
        from .experimental import map_groups
        import sqlite3
        rows = self.catalog.places()
        self._map_revision = map_groups.revision()
        try:
            extra, self.map_groups = map_groups.groups(self.catalog.checked_places())
        except (OSError, sqlite3.Error, ValueError, KeyError, TypeError):
            log.exception("Private marker data unavailable")
            extra, self.map_groups = [], {}
            self._map_revision = None
        rows = map_groups.combine(rows, extra, self.map_groups)
        self._full_places = rows
        self._beta_place = {
            r["id"]: key for key, group in self.map_groups.items() for r in group
        }
        self._set_matches(getattr(self, "_matches", None))

    def _set_matches(self, ids):
        self._matches = ids
        rows = self._full_places
        if ids is not None:
            from collections import Counter

            stations = self.catalog.discovery.rows
            counts = Counter(
                self._beta_place.get(i, stations[i]["place_id"]) for i in ids
            )
            rows = [dict(p, size=counts[p["id"]]) for p in rows if counts[p["id"]]]
        self.selected_index = self.playing_index = None
        self.hover_label.set_visible(False)
        self.places = PlaceSet.from_rows(rows)
        self.globe.set_places(self.places)
        if self.current_row is not None:
            self._update_place_marker(self.current_row)
        else:
            self._sync_globe_markers()
        total = int(self.places.counts.sum())
        preview = max(0, total - len(self.catalog.discovery.ids)) if ids is None else 0
        caption = f"Globe · {total:,} stations · {len(rows)} markers"
        if preview:
            caption += f" · includes {preview} previews"
        self.globe_button.set_tooltip_text(
            caption
            + "\nCity areas: GeoNames (CC BY 4.0) · Radio Browser\nRegions and country groups: Natural Earth · Not transmitter positions"
        )
        label_control(self.globe_button, caption)
        self.tagline.set_label(self._tagline_text(f"{total:,} ON GLOBE"))

    def _refresh_map(self):
        from .experimental import map_groups
        if self._closing:
            return GLib.SOURCE_REMOVE
        if map_groups.revision() == self._map_revision:
            return GLib.SOURCE_CONTINUE
        selected = self.places.ids[self.selected_index] if self.selected_index is not None else None
        self._reload_places()
        self.selected_index = self.places.index_by_id.get(selected)
        self.hover_label.set_visible(False)
        if self.current_row is not None:
            self._update_place_marker(self.current_row)
        else:
            self._sync_globe_markers()
        if self.sidebar_mode == "map-group":
            if self.selected_index is None:
                self._clear_selection()
            else:
                self.open_place(self.selected_index, play=False)
        return GLib.SOURCE_CONTINUE

    PAGE = 250

    def _render_more(self, *_args) -> None:
        """Append the next page of rows; a final "Show more" row loads the rest on demand."""
        if self._more_row is not None:
            self.station_list.remove(self._more_row)
            self._more_row = None
        start, end = self._rendered, min(len(self._sidebar_rows), self._rendered + self.PAGE)
        for row in self._sidebar_rows[start:end]:
            self.station_list.append(self._station_row(row))
        self._rendered = end
        left = len(self._sidebar_rows) - end
        if left > 0:
            button = Gtk.Button(label=f"Show {min(left, self.PAGE)} more  ·  {left:,} left", css_classes=["flat", "fq-more"])
            button.connect("clicked", self._render_more)
            self._more_row = Gtk.ListBoxRow(child=button, activatable=False, selectable=False)
            self.station_list.append(self._more_row)
        self._highlight_playing_row()

    def _clear_list(self) -> None:
        self._more_row = None
        self._rendered = 0
        child = self.station_list.get_first_child()
        while child is not None:
            nxt = child.get_next_sibling()
            self.station_list.remove(child)
            child = nxt

    def _sync_surprise_button(self) -> None:
        """Show "Surprise me" only in the compact station list (R plays a random station in any layout).

        Re-evaluated whenever the layout or the list changes; before 0.5.3 only list refreshes did it, so the
        button stayed hidden after the window turned compact until something refreshed the list.
        """
        self.surprise_button.set_visible(self.compact and self.sidebar_mode == "stations" and bool(self._sidebar_rows))

    def _show_rows(self, title: str, subtitle: str, rows: list, *, empty_text: str) -> None:
        self._sync_tuner_tabs()
        self.side_title.set_title(title)
        self.side_title.set_subtitle(subtitle)
        self._clear_list()
        self._sidebar_rows = list(rows)
        self._sync_surprise_button()
        if not rows:
            self.empty_page.set_title("Nothing here")
            self.empty_page.set_description(empty_text)
            self.side_stack.set_visible_child_name("empty")
            return
        self._render_more()
        self.side_stack.set_visible_child_name("list")

    @staticmethod
    def _station_location(row) -> str:
        city = _field(row, "city") or _field(row, "place_title")
        if city and _field(row, "approximate"):
            city = "≈ " + city
        parts = (city, None if _field(row, "city") else _field(row, "region"), _field(row, "country"))
        return ", ".join(dict.fromkeys(x.strip() for x in parts if x and x.strip())) or "Radio station"

    @staticmethod
    def _station_details(row) -> str:
        genres = [g.strip() for g in (_field(row, "genres") or "").split(",") if g.strip()][:3]
        codec = _field(row, "codec") or ""
        bitrate = _field(row, "bitrate") or 0
        sound = f"{codec} {bitrate} kbps".strip() if bitrate else codec
        return "  ·  ".join(x for x in (", ".join(genres), _field(row, "language") or "", sound) if x)

    def _show_now(self, row) -> None:
        """Keep the location visible even when song titles arrive."""
        place = self._station_location(row)
        self.track.set_label("")
        self.track.set_visible(False)
        self.now_tile.set_label(monogram(row["title"]))
        self.now_title.set_label(row["title"])
        self.now_sub.set_label(place)
        self.now_sub.set_tooltip_text(place)
        self.now_title.set_tooltip_text(row["title"])
        self.live_card.set_station(row["title"], place)
        self.live_card.set_state(self.player.state)
        self.live_card.set_visible(not self.compact)
        self.play_button.set_sensitive(True)
        if self.sidebar_mode == "stations":
            self.side_title.set_title("Stations")

    def _station_row(self, row) -> Gtk.ListBoxRow:
        station_id = row["id"]
        content = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=0)
        line = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=14, css_classes=["fq-station-line"])
        play = Gtk.Button(icon_name="fq-play-symbolic", tooltip_text="Play", css_classes=["flat", "fq-row-play"],
                          valign=Gtk.Align.CENTER)
        label_control(play, f"Play {row['title']}")
        beta = isinstance(row, dict) and 'badge' in row
        tier = None if beta else _field(row, "tier", "verified")
        if beta:
            play.set_tooltip_text("Listen to a short preview")
            label_control(play, f"Preview {row['title']}")
            play.connect("clicked", lambda *_: self._open_map_station(station_id, listen=True))
        else:
            play.connect("clicked", self._on_row_play, station_id)
        line.append(play)
        text = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=3, hexpand=True, valign=Gtk.Align.CENTER)
        title = Gtk.Label(label=row["title"], xalign=0, ellipsize=Pango.EllipsizeMode.END,
                          css_classes=["fq-row-title"], max_width_chars=44)
        title.set_tooltip_text(row["title"])
        place = Gtk.Label(label=self._station_location(row),
                          xalign=0, ellipsize=Pango.EllipsizeMode.END, css_classes=["fq-row-place"],
                          hexpand=True)
        if beta:
            where = ("≈ " + row["place_title"]) if row.get("approximate") else self._station_location(row)
            place.set_text(f"{where} · {row['badge']}")
        place.set_tooltip_text(("Approximate city · " if beta and row.get('approximate') else "") + place.get_text())
        if tier:
            place.set_tooltip_text(place.get_text() + (
                "\nVerified: identity and stream reviewed." if tier == "verified" else
                "\nChecked: stream decoded in a silent check; identity not yet reviewed."))
        text.append(title)
        text.append(place)
        if tier:
            meta = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6)
            badge = Gtk.Label(label="Verified" if tier == "verified" else "Checked", valign=Gtk.Align.CENTER,
                              css_classes=["fq-tier", "fq-tier-" + tier])
            badge.set_tooltip_text("Identity and stream reviewed" if tier == "verified" else
                                   "Stream decoded in a silent check; identity not yet reviewed")
            meta.append(badge)
            details = self._station_details(row)
            if details:
                meta.append(Gtk.Label(label=details, xalign=0, hexpand=True, ellipsize=Pango.EllipsizeMode.END,
                                      css_classes=["fq-row-place", "fq-row-meta"], tooltip_text=details))
            text.append(meta)
        description = self.station_descriptions.get(station_id) or ("" if beta else _field(row, "description", ""))
        if description:
            text.append(Gtk.Label(label=description, xalign=0, wrap=True, wrap_mode=Pango.WrapMode.WORD_CHAR,
                                  lines=2, ellipsize=Pango.EllipsizeMode.END,
                                  css_classes=["fq-row-place"]))
        line.append(text)
        if beta:
            line.append(Gtk.Image(icon_name="go-next-symbolic"))
            content.append(line)
            content.append(Gtk.Separator(orientation=Gtk.Orientation.HORIZONTAL, css_classes=["fq-hairline"]))
            item = Gtk.ListBoxRow(child=content, activatable=True)
            item.station_id, item.title_label = station_id, title
            item.set_tooltip_text(f"{row['title']} · Open station details")
            return item
        is_favorite = self.catalog.is_favorite(station_id)
        fav = Gtk.ToggleButton(css_classes=["flat", "fq-row-fav"],
                               valign=Gtk.Align.CENTER)
        label_favorite(fav, row["title"], is_favorite)
        fav.set_active(is_favorite)
        fav.connect("toggled", self._on_row_fav_toggled, station_id, row["title"])
        line.append(fav)
        content.append(line)
        content.append(Gtk.Separator(orientation=Gtk.Orientation.HORIZONTAL, css_classes=["fq-hairline"]))
        list_row = Gtk.ListBoxRow(child=content, activatable=True)
        if description:
            list_row.set_tooltip_text(description)
        list_row.station_id = station_id
        list_row.heart = fav
        list_row.title_label = title
        return list_row

    def _on_row_play(self, button, station_id: str) -> None:
        ids = [r["id"] for r in self._sidebar_rows if not (isinstance(r, dict) and "badge" in r)]
        self.play_station(station_id, queue=ids)

    def _highlight_playing_row(self) -> None:
        current = self.current_row["id"] if self.current_row is not None else None
        child = self.station_list.get_first_child()
        while child is not None:
            if hasattr(child, "title_label"):
                if getattr(child, "station_id", None) == current:
                    child.add_css_class("fq-selected")
                    child.title_label.add_css_class("rg-now")
                else:
                    child.remove_css_class("fq-selected")
                    child.title_label.remove_css_class("rg-now")
            child = child.get_next_sibling()

    def _on_row_fav_toggled(self, button, station_id: str, title: str) -> None:
        self.catalog.set_favorite(station_id, button.get_active())
        label_favorite(button, title, button.get_active())
        if self.current_row is not None and self.current_row["id"] == station_id:
            self._sync_fav_button()
        if self.favorites_button.get_active():
            self._show_favorites()

    def _open_map_station(self, sid, *, listen=False):
        from .experimental import show
        from .experimental.screen import can_listen
        self._refresh_map()
        if not any(r['id'] == sid for group in self.map_groups.values() for r in group):
            return
        try:
            view = show(self)
            if sid not in view.by_id or not can_listen(view.by_id[sid], view.states):
                view.close()
                return
            offset = next((i for i, r in enumerate(view.visible) if r['id'] == sid), None)
            if offset is None:
                view.close()
                return
            view.page = offset // view.pagesize
            view.current = sid
            view.refresh(preserve=True)
            item = view.lst.get_selected_row()
            if item is not None and item.station_id == sid and view.current == sid:
                item.grab_focus()
                if listen:
                    view.listen()
        except (OSError, ValueError, RuntimeError) as exc:
            self.toast(str(exc))

    def _on_row_activated(self, listbox, row) -> None:
        station_id = getattr(row, "station_id", None)
        if station_id is None:
            return
        if self.sidebar_mode == "map-group" and any(r["id"] == station_id and isinstance(r, dict) and "badge" in r for r in self._sidebar_rows):
            self._open_map_station(station_id)
            return
        ids = [r["id"] for r in self._sidebar_rows if not (isinstance(r, dict) and "badge" in r)]
        self.play_station(station_id, queue=ids)

    def open_place(self, index: int, *, play: bool) -> None:
        if self.places is None:
            return
        place_id = self.places.ids[index]
        title = self.places.titles[index]
        if self._matches is not None:
            rows = [
                r
                for sid, r in self.catalog.discovery.rows.items()
                if sid in self._matches
                and self._beta_place.get(sid, r["place_id"]) == place_id
            ]
            self.sidebar_mode = "map-group"
            self._set_rail_view("globe")
            if not self.compact:
                self.split.set_show_sidebar(True)
            self._show_rows(
                title,
                f"{len(rows)} matching stations",
                rows,
                empty_text="No matches here.",
            )
            return
        if place_id in self.map_groups:
            native = (
                self.catalog.stations_in_place(place_id)
                if not place_id.startswith("beta:")
                else []
            )
            group = [
                self.catalog.station(r["id"]) or r for r in self.map_groups[place_id]
            ]
            rows = group + native
            checked = sum(1 for r in group if not isinstance(r, dict))
            preview = len(group) - checked
            parts = [f"{len(native)} verified" if native else "", f"{checked} checked" if checked else "",
                     f"{preview} preview" if preview else ""]
            detail = " · ".join(x for x in parts if x)
            if not native:
                detail += " · " + ("Region" if place_id.startswith("beta:region:") else
                                   "Country only" if place_id.count(":") == 1 else "City area")
            self.sidebar_mode = "map-group"
            self._set_rail_view("globe")
            if not self.compact:
                self.split.set_show_sidebar(True)
            self._show_rows(title, detail, rows, empty_text="No stations here.")
            self.side_stack.get_child_by_name("list").get_vadjustment().set_value(0)
            return  # A marker browses a group. Only an explicit Listen action starts audio.
        rows = self.catalog.stations_in_place(place_id)
        self.sidebar_mode = "place"
        self._set_rail_view("globe")
        self._show_rows(f"Stations in {title}", f"({len(rows)})", rows,
                        empty_text="This place has no stations in the catalog yet.")
        if play and rows:
            ids = [r["id"] for r in rows]
            self.play_station(ids[0], queue=ids)

    def _show_stations(self) -> None:
        if self._active_filters() or self.search.get_text().strip():
            self._run_search(self.search.get_text())
            return
        rows = self.catalog.browse_stations(limit=20000)
        counts = self.catalog.tier_counts()
        total = sum(counts.values())
        subtitle = (f"{total:,} stations" if len(rows) == total
                    else f"First {len(rows)} of {total:,} · search or filter for more")
        self.sidebar_mode = "stations"
        self._set_rail_view("globe")
        title = "Start listening" if self.current_row is None and rows else "Stations"
        self._show_rows(title, subtitle, rows, empty_text="No stations are available in the catalog.")

    def _show_favorites(self) -> None:
        rows = self.catalog.favorites()
        self.sidebar_mode = "favorites"
        self._set_rail_view("favorites")
        self._show_rows("Favorites", f"{len(rows)} saved", rows,
                        empty_text="Press the heart on any station to save it here.")

    def _show_recent(self) -> None:
        rows = self.catalog.recent(limit=30)
        self.sidebar_mode = "recent"
        self._set_rail_view("recent")
        self._show_rows("Recently played", f"{len(rows)} stations", rows,
                        empty_text="Stations you play appear here.")

    def _run_search(self, text: str) -> None:
        text = text.strip()
        filters = self._active_filters()
        if not filters and not text:
            if self._matches is not None:
                self._set_matches(None)
                if self.sidebar_mode not in ("favorites", "recent"):
                    self._show_stations()
            return
        index = self.catalog.discovery
        strict = self.strict.get_active()
        ids = index.match(filters, self.catalog.discovery_scope(text, strict), strict)
        rows = [row for i, row in index.rows.items() if i in ids]
        self._set_matches(ids)
        self.sidebar_mode = "search"
        self._set_rail_view("globe")
        count = "1 station found" if len(rows) == 1 else f"{len(rows)} stations found"
        self._show_rows(
            "Filtered stations" if filters else f"“{text}”",
            count,
            rows,
            empty_text="No station matches. Remove a filter or change the search.",
        )
        if hasattr(self.side_title, "announce"):
            self.side_title.announce(count, Gtk.AccessibleAnnouncementPriority.MEDIUM)

    def _on_search_changed(self, entry) -> None:
        if self._search_timeout:
            GLib.source_remove(self._search_timeout)
        text = entry.get_text()
        self._search_timeout = GLib.timeout_add(220, self._search_now, text)

    def _search_now(self, text: str) -> bool:
        self._search_timeout = 0
        if self._closing:
            return GLib.SOURCE_REMOVE
        self._run_search(text)
        return GLib.SOURCE_REMOVE

    def _on_rail_toggled(self, button) -> None:
        """Rail views: globe (default), favorites and recent. Only the view that was switched on acts."""
        if not button.get_active():
            return
        if button is self.favorites_button:
            self._show_favorites()
        elif button is self.recent_button:
            self._show_recent()
        else:
            self._clear_selection()

    def _set_rail_view(self, view: str) -> None:
        """Mark the rail item for the list on screen, without running its action."""
        for key, button in (("globe", self.globe_button), ("favorites", self.favorites_button),
                            ("recent", self.recent_button)):
            button.handler_block_by_func(self._on_rail_toggled)
            button.set_active(key == view)
            button.handler_unblock_by_func(self._on_rail_toggled)

    def _clear_selection(self) -> None:
        self.selected_index = None
        self._sync_globe_markers()
        self._show_stations()

    # -- playback ----------------------------------------------------------------
    def play_station(self, station_id: str, *, queue: list[str] | None = None) -> None:
        row = self.catalog.station(station_id)
        if row is None:
            return
        if queue is not None:
            self.queue = list(queue)
        if station_id not in self.queue:
            self.queue = [station_id]
        self.queue_index = self.queue.index(station_id)
        self.current_row = row
        self._pending_listen = station_id
        self._show_now(row)
        self._sync_fav_button()
        self._update_place_marker(row)
        self._highlight_playing_row()
        self.player.load(row["url"])  # the bundled directory stores the direct HTTPS stream

    def _update_place_marker(self, row) -> None:
        place_id = self._beta_place.get(row["id"], row["place_id"])
        self.playing_index = self.places.index_by_id.get(place_id) if self.places is not None else None
        self._sync_globe_markers()

    def _sync_globe_markers(self) -> None:
        on_air = self.playing_index if self.player.state == "playing" else None
        self.globe.set_states(selected=self.selected_index, playing=on_air)

    def _restore_last_station(self) -> None:
        last = self.state.last_station
        if not last:
            return
        row = self.catalog.station(last)
        if row is None:
            return
        self.current_row = row
        self.queue = [last]
        self.queue_index = 0
        self._show_now(row)
        self._sync_fav_button()
        self._update_place_marker(row)
        # Reopen the last place's station list on the right, without auto-playing,
        # and turn the globe to that place immediately (no animation on startup).
        if self.playing_index is not None:
            self.selected_index = self.playing_index
            self._sync_globe_markers()
            place = self.catalog.place(row["place_id"])
            if place is not None:
                self.globe.yaw, self.globe.pitch = geo.camera_angles_for(place["lng"], place["lat"])
            self.open_place(self.playing_index, play=False)

    def toggle_play(self) -> None:
        if self.current_row is None:
            return
        if self.player.uri is None:
            self.play_station(self.current_row["id"], queue=self.queue or None)
            return
        self.player.toggle()

    def play_relative(self, delta: int) -> None:
        if not self.queue:
            if self.current_row is None:
                return
            self.queue = [self.current_row["id"]]
            self.queue_index = 0
        index = ((self.queue_index or 0) + delta) % len(self.queue)
        self.play_station(self.queue[index], queue=self.queue)

    def play_random(self) -> None:
        row = self.catalog.random_station()
        if row is None:
            self.toast("No station is available in the bundled directory.")
            return
        self.play_station(row["id"], queue=[row["id"]])
        if not self.compact and row["place_id"] and self.places is not None:
            index = self.places.index_by_id.get(self._beta_place.get(row["id"], row["place_id"]))
            if index is not None:
                self.selected_index = index
                self._sync_globe_markers()
                place_row = self.catalog.place(row["place_id"])
                if place_row is not None:
                    self.globe.focus_place(place_row["lng"], place_row["lat"], 3.3)
                self.open_place(index, play=False)

    def toggle_current_favorite(self) -> None:
        if self.current_row is None:
            return
        station_id = self.current_row["id"]
        value = not self.catalog.is_favorite(station_id)
        self.catalog.set_favorite(station_id, value)
        self._sync_fav_button()
        self._update_row_heart(station_id, value)
        if self.favorites_button.get_active():
            self._show_favorites()
        self.toast("Added to favorites" if value else "Removed from favorites")

    def _sync_fav_button(self) -> None:
        if self.current_row is None:
            return
        active = self.catalog.is_favorite(self.current_row["id"])
        self.fav_button.handler_block_by_func(self._on_fav_button_toggled)
        self.fav_button.set_active(active)
        label_favorite(self.fav_button, self.current_row["title"], active)
        self.fav_button.handler_unblock_by_func(self._on_fav_button_toggled)

    def _update_row_heart(self, station_id, active):
        item = self.station_list.get_first_child()
        while item:
            if item.station_id == station_id and item.heart.get_active() != active:
                item.heart.handler_block_by_func(self._on_row_fav_toggled)
                item.heart.set_active(active)
                label_favorite(item.heart, item.title_label.get_label(), active)
                item.heart.handler_unblock_by_func(self._on_row_fav_toggled)
            item = item.get_next_sibling()

    def _on_fav_button_toggled(self, button) -> None:
        if self.current_row is None:
            return
        self.catalog.set_favorite(self.current_row["id"], button.get_active())
        label_favorite(button, self.current_row["title"], button.get_active())
        self._update_row_heart(self.current_row["id"], button.get_active())
        if self.favorites_button.get_active():
            self._show_favorites()

    def _on_player_state(self, name: str) -> None:
        self.live_card.set_state(name)
        self.signal.set_running(name == "playing")
        self._sync_globe_markers()
        status = PLAYBACK_STATUS.get(name, "")
        self.play_status.set_label(status)
        self.play_status.set_visible(bool(status))
        if name == "playing":
            self.play_status.add_css_class("on-air")
            if self._pending_listen is not None:
                station_id, self._pending_listen = self._pending_listen, None
                self.catalog.record_play(station_id)
                self.state.last_station = station_id
                self.state.save()
        else:
            self.play_status.remove_css_class("on-air")
        if name == "error":
            station = self.current_row["title"] if self.current_row is not None else "station"
            self.play_button.set_label("Retry")
            label_control(self.play_button, f"Retry {station}")
            self.play_button.set_tooltip_text("Retry this station (Space)")
        else:
            can_pause = name in PAUSE_STATES
            self.play_button.set_icon_name("fq-pause-symbolic" if can_pause else "fq-play-symbolic")
            label_control(self.play_button, "Pause radio" if can_pause else "Play radio")
            self.play_button.set_tooltip_text("Pause (Space)" if can_pause else "Play (Space)")

    def _on_player_title(self, title: str) -> None:
        if self.current_row is not None:
            track = (title or "").strip()
            self.track.set_label(track)
            self.track.set_tooltip_text(track or None)
            self.track.set_visible(bool(track) and track != self.now_title.get_label())

    def _on_player_error(self, text: str) -> None:
        log.warning("playback error: %s", text)

    def _on_volume_changed(self, scale) -> None:
        value = scale.get_value()
        self.player.set_volume(value)
        self.state.volume = value

    # -- globe callbacks ---------------------------------------------------------
    def _on_globe_select(self, index: int) -> None:
        if index < 0:
            return
        self.selected_index = index
        self._sync_globe_markers()
        self.open_place(index, play=True)

    def _on_zoom_changed(self, distance: float) -> None:
        """Keep the zoom slider in step with the globe, and say why the globe is missing when it is."""
        self._zoom_guard = True
        self.zoom_scale.set_value(geo.zoom_fraction(distance))
        self._zoom_guard = False
        note = ""
        if self.globe.gl_error:
            note = f"3D globe unavailable: {str(self.globe.gl_error)[:160]}"
        elif self.globe.data_error:
            note = f"Globe map could not be loaded: {self.globe.data_error}"
        elif not self.globe.vector_map_ready:
            note = "Vector map not built: run 'frequenz build-globe'"
        self.globe_note.set_label(note)
        self.globe_note.set_visible(bool(note))

    def _on_globe_hover(self, index: int | None, x: float, y: float) -> None:
        if index is None or self.places is None:
            self.hover_label.set_visible(False)
            return
        title = self.places.titles[index]
        country = self.places.countries[index]
        count = int(self.places.counts[index])
        text = f"{title} · {country} · {count} station{'s' if count != 1 else ''}"
        self.hover_label.set_label(text)
        self.hover_label.set_margin_start(int(max(0, x + 14)))
        self.hover_label.set_margin_top(int(max(0, y + 14)))
        self.hover_label.set_visible(True)

    def set_globe_palette(self, name: str) -> None:
        """Switch the globe colours (lime or classic) and remember the choice."""
        self.globe.set_palette(name)
        self.state.globe_palette = self.globe.palette_name
        self.state.save()

    def set_auto_rotate(self, active: bool) -> None:
        self.globe.auto_rotate = active
        self.state.auto_rotate = active

    def _on_zoom_slider(self, scale) -> None:
        if not self._zoom_guard:
            self.globe.zoom_to(geo.zoom_distance(scale.get_value()))

    def toast(self, text: str) -> None:
        self.toasts.add_toast(Adw.Toast.new(text))

    def _persist_view(self) -> bool:
        self.state.yaw = self.globe.yaw
        self.state.pitch = self.globe.pitch
        self.state.dist = self.globe.dist
        self.state.auto_rotate = self.globe.auto_rotate
        self.state.save()
        return GLib.SOURCE_CONTINUE

    def _on_close_request(self, window) -> bool:
        if self._closing:
            return False
        self._closing = True
        GLib.source_remove(self._map_timer)
        self._persist_view()
        try:
            self.player.shutdown()
        finally:
            self.catalog.close()
        return False

    def _show_about(self) -> None:
        about = Adw.AboutDialog(
            application_name=APP_NAME,
            application_icon=APP_ICON,
            developer_name="LAPS AB",
            version=__version__,
            comments=("A native, local and ad-free radio globe for Fedora, Ubuntu and macOS. "
                      "Station data and streams belong to their owners; see the README.\n\n"
                      "Private Beta 0.5: Verified stations passed identity review. Checked stations "
                      "decoded in a silent stream check and are not yet identity-reviewed.\n\n"
                      "City areas: GeoNames (CC BY 4.0) and Radio Browser. Regions and country groups: Natural Earth. "
                      "None of them are transmitter positions."),
        )
        about.present(self)

    def _show_shortcuts(self) -> None:
        text = (
            "Space — play / pause\n← / → (or P / N) — previous / next station\n"
            "F — favorite the playing station\nR — random station\n"
            "/ or Ctrl+F — search\n+ / − — zoom one level in or out, 0 — reset view, A — slow auto-rotate\n"
            "Click a dot — tune in; double-click — zoom to the place\n"
            "Escape — return to stations; Ctrl+Q — quit"
        )
        text = text.replace("Ctrl+", primary_label() + "+")  # ⌘ on macOS; unchanged on Linux
        dialog = Adw.AlertDialog(heading="Keyboard shortcuts", body=text)
        dialog.add_response("close", "Close")
        dialog.present(self)