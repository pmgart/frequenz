"""Environment check for the desktop app: GTK 4, libadwaita, GStreamer, OpenGL, catalog."""

from __future__ import annotations

import os
import platform
import sys
from pathlib import Path

from .geodata import is_built
from .osinfo import is_macos
from .paths import catalog_path, globe_dir

GST_ELEMENTS = ("playbin3", "souphttpsrc", "decodebin", "autoaudiosink")
# A group is satisfied by any of its elements: distributions package the same decoder
# under different names. MP3 and AAC are the formats radio streams actually use.
AUDIO_DECODERS = {
    "MP3": ("mpg123audiodec", "mad", "avdec_mp3"),
    "AAC": ("avdec_aac", "faad"),
    "Opus": ("opusdec",),
    "Vorbis": ("vorbisdec",),
    "FLAC": ("flacdec",),
}


def _version_series(version: str) -> str:
    """``3.14.8`` -> ``3.14``: the part that decides which site-packages folder a venv uses."""
    return ".".join(version.split(".")[:2])


def _declared_venv_version(cfg_path: Path) -> str:
    """The ``version`` recorded in ``pyvenv.cfg``, or an empty string if it cannot be read."""
    try:
        text = cfg_path.read_text(encoding="utf-8")
    except OSError:
        return ""
    for line in text.splitlines():
        key, _, value = line.partition("=")
        if key.strip() == "version":
            return value.strip()
    return ""


def _gtk_display_opens() -> bool:
    """True when GTK can open a display; on macOS that is the window server."""
    import gi

    gi.require_version("Gtk", "4.0")
    from gi.repository import Gtk

    return bool(Gtk.init_check())


def _display_status() -> tuple[bool, str]:
    """Display check. macOS sets neither WAYLAND_DISPLAY nor DISPLAY, so GTK is asked instead."""
    if is_macos():
        try:
            ok = _gtk_display_opens()
        except Exception as exc:  # noqa: BLE001 - doctor reports everything
            return False, str(exc)
        return ok, "macOS window server" if ok else "no window server"
    ok = bool(os.environ.get("WAYLAND_DISPLAY") or os.environ.get("DISPLAY"))
    return ok, os.environ.get("XDG_SESSION_TYPE", "unknown session")


def run_doctor() -> int:
    failures = 0

    def report(name: str, ok: bool, detail: str = "", warn_only: bool = False) -> None:
        nonlocal failures
        if not ok and not warn_only:
            failures += 1
        status = "ok" if ok else ("warn" if warn_only else "FAIL")
        print(f"[{status:>4}] {name}" + (f": {detail}" if detail else ""))

    report("Python", True, f"{platform.python_version()} ({sys.executable})")

    cfg_path = Path(sys.prefix) / "pyvenv.cfg"
    if cfg_path.is_file():
        declared = _declared_venv_version(cfg_path)
        running = platform.python_version()
        if not declared:
            report("virtualenv matches the interpreter", False, f"cannot read {cfg_path}", warn_only=True)
        else:
            same = _version_series(declared) == _version_series(running)
            report(
                "virtualenv matches the interpreter",
                same,
                f"pyvenv.cfg says {declared}, running {running}"
                + ("" if same else "; rebuild with scripts/install-desktop.sh --repair"),
            )

    try:
        import gi

        gi.require_version("Gtk", "4.0")
        gi.require_version("Adw", "1")
        gi.require_version("Gst", "1.0")
        from gi.repository import Adw, Gst, Gtk

        report(
            "GTK 4 + libadwaita (PyGObject)",
            True,
            f"GTK {Gtk.get_major_version()}.{Gtk.get_minor_version()}.{Gtk.get_micro_version()}, "
            f"libadwaita {Adw.get_major_version()}.{Adw.get_minor_version()}",
        )
        Gst.init(None)
        report("GStreamer", True, Gst.version_string())
        for name in GST_ELEMENTS:
            report(f"GStreamer element '{name}'", Gst.ElementFactory.find(name) is not None)
        for codec, candidates in AUDIO_DECODERS.items():
            found = [name for name in candidates if Gst.ElementFactory.find(name)]
            missing_is_error = codec in ("MP3", "AAC")
            report(
                f"audio decoder for {codec}",
                bool(found),
                ", ".join(found) if found else f"missing ({' / '.join(candidates)})",
                warn_only=not missing_is_error,
            )
    except Exception as exc:  # noqa: BLE001 - doctor reports everything
        report("GTK / GStreamer bindings", False, str(exc))

    try:
        import importlib

        import OpenGL

        importlib.import_module("OpenGL.GL")  # availability check: the GL bindings must load
        report("PyOpenGL", True, f"{OpenGL.__version__} (platform {os.environ.get('PYOPENGL_PLATFORM', 'auto')})")
    except Exception as exc:  # noqa: BLE001
        report("PyOpenGL", False, str(exc))

    display_ok, display_detail = _display_status()
    report("display", display_ok, display_detail)

    path = catalog_path()
    if path.exists():
        from .directory import read_directory_cache

        try:
            with read_directory_cache(path) as db:
                stations = db.execute("SELECT COUNT(*) FROM stations").fetchone()[0]
                places = db.execute("SELECT COUNT(*) FROM places").fetchone()[0]
                indexed = db.execute("SELECT COUNT(*) FROM stations_fts").fetchone()[0]
        except Exception as exc:  # sqlite3.DatabaseError, OSError, bad schema
            report(
                "station catalog",
                False,
                f"{path}: {exc}; move the file aside and run 'frequenz sync'",
            )
        else:
            report("station catalog", stations > 0, f"{stations} stations, {places} places ({path})", warn_only=True)
            report("search index complete", indexed == stations, f"{indexed}/{stations} stations searchable",
                   warn_only=True)
    else:
        report("station catalog", False, f"cache not built at {path}; start the app or run 'frequenz sync' offline", warn_only=True)

    built = is_built(globe_dir())
    report("vector map for the globe (Natural Earth 1:10m)", built,
           str(globe_dir()) if built else "not built; run 'frequenz build-globe'", warn_only=True)
    return 1 if failures else 0