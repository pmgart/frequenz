# Testing FREQUENZ Beta 0.6.4

Thank you for helping. This page says what to try and how to report what you find.

## Install

Download the package for your system from the
[v0.6.4-beta release](https://github.com/pmgart/frequenz/releases/tag/v0.6.4-beta) and check it
against `SHA256SUMS` if you like (`sha256sum -c --ignore-missing SHA256SUMS`).

- **Ubuntu 26.04:** `sudo apt install ./frequenz-beta_0.6.4-1_all.deb`
- **Fedora 45:** `sudo dnf install ./frequenz-beta-0.6.4-1.fc45.noarch.rpm`

Open **FREQUENZ Beta** from the app menu, or run `frequenz-beta`. If the window does not open,
run `frequenz-beta doctor` in a terminal and include its output in your report.

The package replaces the stable `frequenz` package while it is installed. It keeps its own
favorites, history and settings in `~/.local/share/frequenz-beta`.

## What to try

1. **Search** for your own city, a station you know and a genre. Does the right station come up?
2. **Play** stations from different countries. Note any that stay silent, play the wrong station,
   or show the wrong name, country or city.
3. **Globe:** spin, zoom and click markers. Do the markers sit in the right place?
4. **Filters:** combine music, format, topic, language and place filters. Do the counts and results
   make sense?
5. **Favorites and history:** add favorites, quit, start again. Are they still there?
6. **Light and dark theme, small and large windows:** anything hard to read or cut off?

## Verified and Checked

- **Verified** (185 stations): checked by hand against the broadcaster's own player or stream list.
- **Checked** (4,933 stations): passed an automated, silent playback check and a metadata check,
  but nobody has reviewed them by hand yet. These are where most mistakes will be.

The app links to each broadcaster's own public stream. It does not host, record or relay audio.

## Report a problem

Open an issue at <https://github.com/pmgart/frequenz/issues> with:

- your system (Ubuntu 26.04 or Fedora 45) and whether you use Wayland or X11,
- the station name as shown in the app (and its country/city), or the screen you were on,
- what you expected and what happened; a screenshot helps,
- for a crash or a window that does not open: the output of `frequenz-beta doctor` and of running
  `frequenz-beta -v` in a terminal.

A broadcaster who wants a station removed or corrected can open an issue too; it will be handled
quickly.

## Data sources

Candidate stations come from the [Radio Browser](https://www.radio-browser.info/) community
directory and broadcasters' own websites. City areas use [GeoNames](https://www.geonames.org/)
(CC BY 4.0); US community cities use FCC CDBS facility data; regions, country groups and the globe
use [Natural Earth](https://www.naturalearthdata.com/) (public domain). Station names, streams and
programming belong to the broadcasters.
