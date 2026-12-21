"""Adw.Application entry point for the desktop app."""

from __future__ import annotations

import logging
import os
import shutil
import sys
from pathlib import Path

import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")
from gi.repository import Adw, Gdk, GLib, Gtk  # noqa: E402

from .geodata import is_built  # noqa: E402
from .osinfo import quit_accels  # noqa: E402
from .paths import APP_ICON, APP_ID, APP_NAME, asset, globe_dir  # noqa: E402


def seed_bundled_globe() -> None:
    """Inside the Mac app bundle, copy the pre-built globe map into the data folder on first launch."""
    bundle = os.environ.get("FREQUENZ_BUNDLE_RESOURCES")
    if not bundle:
        return
    source = Path(bundle) / "globe"
    target = globe_dir()
    if is_built(source) and not is_built(target):
        shutil.copytree(source, target, dirs_exist_ok=True)

log = logging.getLogger("frequenzradio.app")


class FrequenzApp(Adw.Application):
    def __init__(self) -> None:
        review = os.environ.get("FREQUENZ_CATEGORY_REVIEW")
        super().__init__(application_id=f"{APP_ID}.CategoryReview" if review else APP_ID)
        self._category_review = Path(review) if review else None
        self.window = None
        self._snapshot_path = os.environ.get("FREQUENZ_SNAPSHOT")
        self.connect("startup", self._on_startup)
        self.connect("activate", self._on_activate)

    def _on_startup(self, app) -> None:
        try:
            if self._category_review is None:
                seed_bundled_globe()
        except OSError as exc:  # a read-only or full data folder must not stop the app
            print(f"could not copy the bundled globe map: {exc}", file=sys.stderr)
        from .state import AppState
        from .theme import apply_scheme, normalize

        if self._category_review is None:
            apply_scheme(normalize(AppState.load().theme))
        provider = Gtk.CssProvider()
        provider.load_from_path(str(asset("style.css")))
        display = Gdk.Display.get_default()
        if display is not None:
            # The design tokens must win over personal GTK CSS (for example ~/.config/gtk-4.0/gtk.css,
            # which sets dark headerbar and sidebar colours). GTK ranks user CSS above app CSS, so the
            # stylesheet is added at the user-override priority.
            Gtk.StyleContext.add_provider_for_display(display, provider,
                                                      Gtk.STYLE_PROVIDER_PRIORITY_USER)
            icon_theme = Gtk.IconTheme.get_for_display(display)
            icon_theme.add_search_path(str(asset("icons")))
            icon_theme.add_search_path(str(asset("icons") / "symbolic"))
        Gtk.Window.set_default_icon_name(APP_ICON)

        from gi.repository import Gio

        quit_action = Gio.SimpleAction.new("quit", None)
        # Close the window instead of quitting outright: close-request performs the
        # player/catalog teardown and the final state save.
        quit_action.connect(
            "activate",
            lambda *_: self.window.close() if self.window is not None else self.quit(),
        )
        self.add_action(quit_action)
        self.set_accels_for_action("app.quit", quit_accels())

    def _on_activate(self, app) -> None:
        if self.window is None:
            try:
                if self._category_review is not None:
                    from .category_review_window import CategoryReviewWindow
                    self.window = CategoryReviewWindow(app, self._category_review)
                else:
                    from .window import MainWindow
                    self.window = MainWindow(app)
                    self.window.set_title(APP_NAME)
            except Exception as exc:  # e.g. no playbin element, broken GTK install
                log.exception("application startup failed")
                dialog = Adw.AlertDialog(
                    heading="FREQUENZ could not start",
                    body=str(exc),
                )
                dialog.add_response("close", "Close")
                dialog.connect("response", lambda *_: self.quit())
                dialog.present(None)
                return
            if self._snapshot_path:
                try:
                    delay = max(0, int(os.environ.get("FREQUENZ_SNAPSHOT_AFTER", "6")))
                except ValueError:
                    delay = 6
                GLib.timeout_add_seconds(delay, self._take_snapshot)
        self.window.present()

    def _take_snapshot(self) -> bool:
        """Test hook: write the window's current rendering to PNG and quit."""
        try:
            window = self.window
            if window is None:
                raise RuntimeError("no window to snapshot")
            paintable = Gtk.WidgetPaintable.new(window)
            snapshot = Gtk.Snapshot.new()
            paintable.snapshot(snapshot, window.get_width(), window.get_height())
            node = snapshot.to_node()
            if node is None:
                raise RuntimeError("window produced no render node")
            native = window.get_native()
            renderer = native.get_renderer() if native is not None else None
            if renderer is None:
                raise RuntimeError("window has no renderer")
            texture = renderer.render_texture(node, None)
            texture.save_to_png(self._snapshot_path)
            print(f"snapshot written: {self._snapshot_path}", file=sys.stderr)
        except Exception as exc:  # a broken hook must not hang the app
            print(f"snapshot failed: {exc}", file=sys.stderr)
        finally:
            self.quit()
        return False


def run_gui(argv: list[str]) -> int:
    app = FrequenzApp()
    return app.run(argv)
