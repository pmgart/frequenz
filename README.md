# FREQUENZ

A native, local and **ad-free** radio globe for **Fedora, Ubuntu and macOS**. Turn the globe,
tune in to live stations and search the catalog. Built with GTK 4 and libadwaita, GStreamer for
audio and an OpenGL globe. Browsing, search and favorites run from a local SQLite catalog. Only
the audio stream itself needs the network.

## Beta test build 0.6.4 (Fedora 45 and Ubuntu 26.04)

> **This is the `beta` branch.** It is a test build for people who want to help find problems
> before the next release. Expect rough edges. The stable release is on `main`.

**What is in it:** 5,118 stations in 102 countries, all bundled and searchable offline:

- **185 Verified** stations: checked by hand against the broadcaster's own player or published
  stream list.
- **4,933 Checked** stations: passed an automated, silent playback check and a metadata check
  (name, country, place), but have **no editorial review yet**. Some may be wrong, offline or
  mislabelled. Telling us about those is the most useful thing a tester can do.

The globe map is bundled, so there is no `build-globe` step. Filters cover music, format, topic,
language, country, region and city.

| | Download | Install |
|---|---|---|
| Ubuntu 26.04 | [frequenz-beta_0.6.4-1_all.deb](https://github.com/pmgart/frequenz/releases/download/v0.6.4-beta/frequenz-beta_0.6.4-1_all.deb) | `sudo apt install ./frequenz-beta_0.6.4-1_all.deb` |
| Fedora 45 | [frequenz-beta-0.6.4-1.fc45.noarch.rpm](https://github.com/pmgart/frequenz/releases/download/v0.6.4-beta/frequenz-beta-0.6.4-1.fc45.noarch.rpm) | `sudo dnf install ./frequenz-beta-0.6.4-1.fc45.noarch.rpm` |

[Release notes and checksums](https://github.com/pmgart/frequenz/releases/tag/v0.6.4-beta) ·
[How to test and report problems](docs/BETA.md)

Start it from the app menu (**FREQUENZ Beta**) or run `frequenz-beta`. The package is called
`frequenz-beta` and **replaces the stable `frequenz` package** while installed (they cannot be
installed together). Favorites, history and settings stay in `~/.local/share/frequenz-beta`.
Remove it with `sudo apt remove frequenz-beta` or `sudo dnf remove frequenz-beta`, then
`rm -rf ~/.local/share/frequenz-beta` to delete your favorites and history.

*The sections below describe the stable app on `main` (0.3.0) and its source build.*

> This source branch uses a small, independently sourced starter catalog. It links to broadcasters’
> public streams without hosting or rebroadcasting them. Existing downloads may still use the
> historical directory. See the [station directory and source policy](docs/STATION_DIRECTORY.md).

## Download for macOS

**[Download FREQUENZ 0.3.0 for macOS (.dmg)](https://github.com/pmgart/frequenz/releases/download/v0.3.0-macos/FREQUENZ-0.3.0-arm64.dmg)**

**Requires Apple Silicon and macOS 27 or newer.** This is a pre-release; Intel Macs are not
supported by this download.

1. Download and open the `.dmg` file.
2. Drag **FREQUENZ** to **Applications**.
3. Open **FREQUENZ** from Applications.

Python, GTK and GStreamer are bundled; no Homebrew or Terminal setup is needed.
The app is ad-hoc signed but **not notarised by Apple**. If macOS blocks the first launch,
open **System Settings → Privacy & Security → Open Anyway** and confirm.

[Release notes](https://github.com/pmgart/frequenz/releases/tag/v0.3.0-macos) ·
[SHA-256 checksums](https://github.com/pmgart/frequenz/releases/download/v0.3.0-macos/SHA256SUMS)

## Features

- **Globe**: a 3D globe drawn from Natural Earth vector data (land, lakes, glaciers, borders and rivers),
  lit by the real sun for the current time. Places are sized by station count. Six zoom
  levels run from the whole globe to 100 km above the surface, with inertial drag, hover labels, click
  to tune in and double-click to zoom.
- **Stations**: place lists, search (prefix and diacritic-insensitive), favorites, history and a
  random station.
- **Player**: GStreamer `playbin3` with live ICY titles ("now playing"), automatic reconnect,
  volume, previous and next within the current list.
- **Local first**: the bundled station directory is available on first launch, even offline.
- **No app ads**: Frequenz inserts no ads or tracking. A broadcaster may play ads in its own stream.

## Platforms

| Platform | Supported version | How it is packaged |
|---|---|---|
| Fedora | 45 | RPM; GTK 4, libadwaita and GStreamer come from the distribution |
| Ubuntu | 26.04 | DEB; the same libraries come from the distribution |
| macOS | 27 or newer, Apple Silicon | Self-contained `.dmg`; GTK, GStreamer and Python are inside the app |

The Flatpak runs on any Flatpak host. Ubuntu 24.04 is not tested.

Linux needs:

- OpenGL 3.3 core (or OpenGL ES 3.0 through EGL). Works with Mesa and NVIDIA drivers.
- PipeWire or PulseAudio for audio output (autoaudiosink).

macOS needs no Homebrew install: the app carries its own libraries. It is ad-hoc
signed but not notarised, so the first launch needs System Settings › Privacy &
Security › Open Anyway.

### Install a package

| Platform | Command |
|----------|---------|
| Fedora 45 | `sudo dnf install ./frequenz-<version>-1.fc45.noarch.rpm` |
| Ubuntu 26.04 | `sudo apt install ./frequenz_<version>-1_all.deb` |
| macOS | open `FREQUENZ-<version>-arm64.dmg` and drag FREQUENZ to Applications |
| Flatpak | `flatpak-builder --user --install packaging/flatpak/se.laps.Frequenz.yml` (see `packaging/README.md`) |

PyGObject, GTK, libadwaita and GStreamer come from the distribution; the packages pull them in.

### Run from source

On Ubuntu:

```bash
sudo apt install python3-gi python3-venv gir1.2-gtk-4.0 gir1.2-adw-1 gir1.2-gstreamer-1.0 \
    gstreamer1.0-plugins-good gstreamer1.0-plugins-bad gstreamer1.0-plugins-ugly gstreamer1.0-libav
```

On Fedora:

```bash
sudo dnf install python3-gobject gtk4 libadwaita gstreamer1-plugins-good \
    gstreamer1-plugins-bad-free gstreamer1-plugins-ugly-free rsms-inter-fonts
```

## Install and first run

```bash
cd Frequenz
python3 -m venv --system-site-packages .venv   # system site packages give access to PyGObject
.venv/bin/pip install -e '.[build]'            # [build] adds shapely, needed once to build the map
.venv/bin/frequenz doctor                      # checks GTK, libadwaita, GStreamer and OpenGL
.venv/bin/frequenz build-globe                 # one-time vector map for the globe (about 50 MB download)
scripts/install-desktop.sh                     # optional: app-menu launcher and icon
.venv/bin/frequenz                             # start the app
```

### Station directory

The app seeds the local SQLite cache from the bundled snapshot without contacting a directory service.
`frequenz sync` can apply the bundled snapshot manually, entirely offline. `frequenz search jazz`
and `frequenz stats` also work from a new data directory without network access.

To propose or verify catalog changes, see [Station directory and monthly review](docs/STATION_DIRECTORY.md).
`frequenz catalog-review` fetches broadcaster evidence and tests links only when explicitly run by a maintainer.

## Globe and map data

The globe is drawn from [Natural Earth](https://www.naturalearthdata.com) 1:10 m vector data, which is
public domain. It shows land, lakes, glaciated areas, country borders and rivers. The ocean is one
colour: Natural Earth's 10 m depth bands are not used (see below). Positions use geodetic coordinates
on the WGS84 ellipsoid, so the poles are flattened by about 1/300 as on Earth. The day side follows the
real sun for the current time.

`frequenz build-globe` builds the map once. It downloads about 31 MB of Natural Earth files into
`~/.local/share/frequenz/naturalearth/` and records their SHA-256 checksums in `manifest.json`. It
then writes about 36 MB of triangle arrays to `~/.local/share/frequenz/globe/`. The build takes about
half a minute on four processes and needs the `build` extra (shapely). Viewing needs only numpy.

Zoom levels, from far to close, with the altitude above the surface:

| Level | Altitude | Detail |
|---|---|---|
| Far | about 31,900 km | whole globe, coastlines simplified to about 13 km |
| Globe (start) | about 15,900 km | whole globe, coastlines simplified to about 13 km |
| Close globe | about 6,400 km | coastlines simplified to about 2 km, country borders |
| Region | 2,000 km | full 10 m data, borders and rivers |
| Country | 500 km | full 10 m data, borders and rivers |
| City | 100 km | full 10 m data, borders and rivers |

`+` and `−` move one level, and the mouse wheel zooms smoothly. The readout in the corner shows the level
and the altitude.

The ocean is one colour because Natural Earth's 10 m depth bands (200, 1,000, 2,000 and 3,000 m) contain
straight lines that the seafloor does not have. Measured on the outline of each merged band, there were 9
(200 m), 16 (1,000 m), 43 (2,000 m) and 52 (3,000 m) straight runs longer than 5°, the longest 91°. The
globe would show these as false steps in the shading, so the bands are left out. Showing depth needs a
cleaner source, for example contours from the GEBCO grid. The globe has no labels, roads or city lights.

## Keyboard and mouse

| Key / action | What it does |
|---|---|
| Click a dot | Tune in to a station from that place and list its stations |
| Double-click a dot | Zoom to that place |
| Drag / scroll | Turn the globe / zoom smoothly |
| Space | Play or pause |
| ← / → (or P / N) | Previous or next station in the current list |
| F | Add or remove the playing station from favorites |
| R | Random station |
| / or Ctrl+F | Search |
| + / − | Zoom one level in / out (see [Globe and map data](#globe-and-map-data)) |
| 0 | Reset view |
| Escape | Clear the list and selection |
| Ctrl+Q | Quit |

## Data and privacy

- The local database is `~/.local/share/frequenz/station-directory.sqlite` on Linux outside Flatpak
  (or a new path set with `FREQUENZ_CATALOG`). The old `catalog.sqlite` stays untouched; its favorites
  have not been migrated. The new one stores the local search index, favorites and listening history.
- `state.json` stores player and window state. No account or app telemetry is required.
- Playback contacts broadcasters and their stream infrastructure directly. Broadcasters retain
  rights over the content, and may serve ads or limit availability.
- The map is public-domain [Natural Earth data](https://www.naturalearthdata.com/about/terms-of-use/).
  The old directory integration is documented in [the historical reverse-engineering notes](docs/REVERSE_ENGINEERING.md).

## Architecture

| Module | Responsibility |
|---|---|
| `frequenzradio/directory.py` | Validates and installs the approved local station snapshot |
| `frequenzradio/catalog.py` | SQLite schema (WAL), FTS5 search, favorites, history, station details |
| `frequenzradio/directory_review.py` | Maintainer-only research, stream checks, and review reports |
| `frequenzradio/geo.py` | Ellipsoid geometry (WGS84): coordinates, camera, projection, picking, zoom levels, daylight |
| `frequenzradio/globe.py` | OpenGL 3.0/3.3 globe in a `Gtk.GLArea` (desktop GL or GLES): vector layers, atmosphere, places |
| `frequenzradio/geodata.py` | Loads the triangulated map arrays (numpy only) |
| `frequenzradio/globe_build.py` | Builds the vector map from Natural Earth 1:10m (needs shapely) |
| `frequenzradio/player.py` | GStreamer `playbin3` wrapper: ICY titles, reconnects, per-session pipelines |
| `frequenzradio/window.py`, `app.py` | GTK 4 / libadwaita window, sidebar, player bar, actions |
| `frequenzradio/cli.py`, `doctor.py` | Command line: GUI, `sync`, `stats`, `search`, `catalog-review`, `build-globe`, `doctor` |

The globe draws vector layers (no map tiles): one triangle mesh per layer and detail level. Places are
GPU point sprites with the web app's size classes, and picking runs on the CPU.

## Tests

```bash
.venv/bin/pip install -e .[test]
.venv/bin/python -m pytest -q          # map-specific tests need the built map and source data
.venv/bin/python tests/e2e_gui_check.py  # manual: runs the real window and plays real streams
.venv/bin/python tests/globe_zoom_check.py  # manual: flies through the zoom levels and saves screenshots
```

`tests/e2e_gui_check.py` needs a display and network access. Use an isolated data directory. It plays streams,
moves to the next station, pauses and resumes, toggles a favorite, searches, plays a random
station and checks globe picking. Screenshots are written to `/tmp/frequenz-e2e`.

`tests/globe_zoom_check.py` needs a display and the built map. It flies to each zoom level, takes a
screenshot, checks the detail level, the zoom buttons and the wheel, and reports render times and GL errors.
Screenshots are written to `/tmp/frequenz-globe`.

For a quick visual check, `FREQUENZ_SNAPSHOT=/tmp/rg.png .venv/bin/frequenz` writes the window
to a PNG after six seconds and quits (`FREQUENZ_SNAPSHOT_AFTER` changes the delay).

To rebuild the vector map after changing the build code, run `.venv/bin/frequenz build-globe`. It
reuses the downloaded files.

## macOS

A native Mac app for Apple Silicon Macs running macOS 27 or newer, built from the
same GTK 4 code as the Linux versions. [Download the macOS `.dmg`](https://github.com/pmgart/frequenz/releases/download/v0.3.0-macos/FREQUENZ-0.3.0-arm64.dmg),
open it and drag FREQUENZ to Applications (see [installation steps above](#download-for-macos)). The build is
ad-hoc signed and not notarised, so the first launch needs System Settings ›
Privacy & Security › Open Anyway. On a Mac the data folder is `~/Library/Application
Support/frequenz` and the shortcuts show ⌘ instead of Ctrl. This checkout uses the bundled
station snapshot on first launch; the older macOS download follows its own release notes.

From a checkout:

```
scripts/macos-setup.sh
.venv/bin/frequenz
```

`packaging/macos/build-app.sh` builds a self-contained `dist/FREQUENZ.app` with
Python, GTK, libadwaita, GStreamer, the GIR typelibs, the Adwaita icons, Inter
and the globe map inside it; `packaging/macos/make-dmg.sh` turns it into the
`.dmg`. Developer notes: `docs/macos/HANDOFF.md`.

## Known limitations

- The included catalog is a pilot snapshot, not a comprehensive global directory. Catalog changes are reviewed before release.
- Some streams take 10–12 seconds before the first audio. That is the broadcaster's latency.
- No MPRIS or media-key integration yet. Shortcuts work while the window has focus.
- Only Wayland with GNOME was tested. X11 should work through EGL or GLX but has not been checked.
- The globe has no labels, roads or city lights. The closest zoom level is about 100 km above the surface.
  The ocean is one colour; the depth bands are not drawn (see "Globe and map data").

## Troubleshooting

### The app stops starting after a Fedora release upgrade

Symptom: the app menu entry, or `.venv/bin/frequenz`, exits immediately with

```
ModuleNotFoundError: No module named 'frequenzradio'
```

Cause: a virtualenv records the interpreter it was built with and keeps its packages in
`lib/pythonX.Y/site-packages`. `python3 -m venv` points `.venv/bin/python3` at `/usr/bin/python3`, and a
Fedora release upgrade (`dnf system-upgrade`) moves that symlink to a new minor version. The venv then runs
on a different Python than the one it was built for, so its `site-packages` folder is no longer on
`sys.path` and the package cannot be imported. The code, the catalog and the map are fine.

Fix: rebuild the venv against the new interpreter, then reinstall the package and the launcher:

```bash
scripts/install-desktop.sh --repair
```

The catalog, the vector map and the favourites in `~/.local/share/frequenz` are not touched. If
`/usr/bin/python3` is not the interpreter you want, set `FREQUENZ_PYTHON` to another one first; it must be a
system Python, because the venv imports PyGObject, GTK and GStreamer from the OS.

`frequenz doctor` prints the interpreter and its `pyvenv.cfg` version, and fails when the two disagree:

```
[  ok] Python: 3.15.2 (/home/pablo/src/frequenz/.venv/bin/python)
[  ok] virtualenv matches the interpreter: pyvenv.cfg says 3.15.2, running 3.15.2
```

## Uninstall

```bash
scripts/install-desktop.sh --remove
rm -rf .venv
rm -rf ~/.local/share/frequenz      # catalog, favorites and history
```

## License

Copyright © 2026 LAPS AB. Written by Pablo Magana.

FREQUENZ is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version. It is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY. See [LICENSE](LICENSE).

The license covers this code. It does not cover the station data: place and station names, stream addresses and related metadata belong to the directory service and the broadcasters (see "Data, privacy and the service").