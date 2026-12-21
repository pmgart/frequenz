"""Widgets for the FREQUENZ window: section heading, left rail and the now-playing card.

They show what the app already knows. None of them plays audio or reads the catalog.
"""

from __future__ import annotations

import gi

gi.require_version("Gtk", "4.0")
from gi.repository import Gtk, Pango, Gdk, Graphene  # noqa: E402

RAIL_WIDTH = 58

# Use the same state language in the primary player and the wide card.
PLAYBACK_STATUS = {
    "playing": "On air",
    "loading": "Connecting",
    "buffering": "Buffering",
    "reconnecting": "Reconnecting",
    "paused": "Paused",
    "error": "Unavailable",
}


def icon(name: str, size: int) -> Gtk.Image:
    image = Gtk.Image.new_from_icon_name(name)
    image.set_pixel_size(size)
    return image


def label_control(widget: Gtk.Widget, label: str) -> None:
    """Give an unlabeled control a stable name independent of its tooltip and glyph."""
    widget.update_property([Gtk.AccessibleProperty.LABEL], [label])


def label_favorite(button: Gtk.ToggleButton, station: str, active: bool) -> None:
    label = f"Remove {station} from favorites" if active else f"Add {station} to favorites"
    button.set_icon_name("fq-heart-filled-symbolic" if active else "fq-heart-symbolic")
    if active:
        button.add_css_class('fq-saved')
    else:
        button.remove_css_class('fq-saved')
    button.set_tooltip_text(label)
    label_control(button, label)


class SectionHeading(Gtk.Box):
    """Uppercase heading above the station list, with a count or status on the right."""

    def __init__(self) -> None:
        super().__init__(orientation=Gtk.Orientation.HORIZONTAL, spacing=8, css_classes=["fq-section"])
        self._title = Gtk.Label(xalign=0, hexpand=True, ellipsize=Pango.EllipsizeMode.END,
                                css_classes=["fq-section-title"])
        self._count = Gtk.Label(xalign=1, ellipsize=Pango.EllipsizeMode.END,
                                css_classes=["fq-section-count"])
        self.append(self._title)
        self.append(self._count)

    def set_title(self, text: str) -> None:
        self._title.set_label(text.upper())

    def set_subtitle(self, text: str) -> None:
        self._count.set_label(text)


class Rail(Gtk.Box):
    """Left rail. Only items with a feature behind them are added."""

    def __init__(self) -> None:
        super().__init__(orientation=Gtk.Orientation.VERTICAL, spacing=6,
                         css_classes=["fq-rail"], margin_top=14, margin_bottom=14)
        self.set_size_request(RAIL_WIDTH, -1)
        self.items: dict[str, Gtk.Widget] = {}

    def add_toggle(self, key: str, icon_name: str, tooltip: str, *, active: bool = False,
                   style: str = "fq-rail-item") -> Gtk.ToggleButton:
        button = Gtk.ToggleButton(icon_name=icon_name, tooltip_text=tooltip, active=active,
                                  css_classes=["flat", style], halign=Gtk.Align.CENTER)
        label_control(button, tooltip)
        self._add(key, button)
        return button

    def add_button(self, key: str, icon_name: str, tooltip: str) -> Gtk.Button:
        button = Gtk.Button(icon_name=icon_name, tooltip_text=tooltip,
                            css_classes=["flat", "fq-rail-item"], halign=Gtk.Align.CENTER)
        label_control(button, tooltip)
        self._add(key, button)
        return button

    def add_spacer(self) -> None:
        self.append(Gtk.Box(vexpand=True))

    def _add(self, key: str, widget: Gtk.Widget) -> None:
        self.items[key] = widget
        self.append(widget)


class SignalStrip(Gtk.Widget):
    """Decorative signal motif, animated only while the player is running."""
    def __init__(self, tall=False):
        super().__init__(hexpand=True, height_request=66 if tall else 38, valign=Gtk.Align.CENTER)
        self.phase = 0
        self.tall = tall
        self.tick = None
        self.running = False


    def set_running(self, active):
        self.running = active
        if self.tick is not None:
            self.remove_tick_callback(self.tick)
            self.tick = None
        if active and self.get_settings().get_property('gtk-enable-animations'):
            self.tick = self.add_tick_callback(self.advance)
        self.queue_draw()

    def advance(self, widget, clock):
        phase = clock.get_frame_time() // 65000
        if phase != self.phase:
            self.phase = phase
            self.queue_draw()
        return True

    def do_snapshot(self, snapshot):
        width, height = self.get_width(), self.get_height()
        from math import sin, pi
        dark = self.get_root().has_css_class('fq-dark')
        color = Gdk.RGBA()
        count = max(1, width // 7)
        for i in range(count):
            x = (i + .5) / count
            p = self.phase * .135 if self.running else 0
            h = (.12 + .8 * abs(sin(x*pi*3+p))**2) * (.44 + .53 * abs(sin(i*2.35+p)))
            half = max(.7, h * height * .48 * sin(pi*x)**.44)
            lit = self.tall or (self.running and x < .55)
            if lit:
                color.parse('#ccfc09' if dark or self.get_root().has_css_class('fq-glass') else '#a7cc00')
            else:
                color.parse('rgba(179,197,215,.46)' if dark else 'rgba(45,64,76,.38)')
            snapshot.append_color(color, Graphene.Rect().init(round(x*width)-1,round(height/2-half),3,round(half)*2+1))


class LiveCard(Gtk.Box):
    """Now-playing card: state pill, station title, location and the favorite toggle."""

    def __init__(self) -> None:
        super().__init__(orientation=Gtk.Orientation.VERTICAL, spacing=8, css_classes=["fq-card"])
        top = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
        self.pill = Gtk.Label(halign=Gtk.Align.START, css_classes=["fq-pill"], visible=False)
        top.append(self.pill)
        top.append(Gtk.Box(hexpand=True))
        self.fav_button = Gtk.ToggleButton(icon_name="fq-heart-symbolic", tooltip_text="Add to favorites (F)",
                                           css_classes=["flat", "fq-card-action"], valign=Gtk.Align.CENTER)
        label_control(self.fav_button, "Add station to favorites")
        top.append(self.fav_button)
        self.append(top)

        self.title = Gtk.Label(xalign=0, ellipsize=Pango.EllipsizeMode.END, max_width_chars=28,
                               css_classes=["fq-card-title"])
        self.append(self.title)

        place_row = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6)
        pin = icon("fq-map-pin-symbolic", 14)
        pin.add_css_class("fq-card-icon")  # the card's muted colour, not the window text colour
        place_row.append(pin)
        self.place = Gtk.Label(xalign=0, hexpand=True, ellipsize=Pango.EllipsizeMode.END,
                               css_classes=["fq-card-place"])
        place_row.append(self.place)
        self.append(place_row)
        self.signal = SignalStrip(tall=True)
        self.append(self.signal)
        self.set_empty()

    def set_station(self, title: str, place: str) -> None:
        self.title.set_label(title)
        self.place.set_label(place)
        self.fav_button.set_sensitive(True)

    def set_empty(self) -> None:
        self.set_station("Pick a station", "Click a dot on the globe")
        self.fav_button.set_sensitive(False)
        self.set_state(None)

    def set_state(self, name: str | None) -> None:
        self.signal.set_running(name == "playing")
        text = PLAYBACK_STATUS.get(name or "", "Ready").upper()
        self.pill.set_label(text)
        self.pill.set_visible(bool(text))
