# Frequenz beta development

`beta/frequenz` is the development branch for the first update. It starts from the current `main` baseline (`381ac53`) plus the independent-catalog work at `861e541`. The stable branch, release tags, installed app and data are outside this worktree. This is a local source beta, not an installer or a published release.

## Run locally

From this checkout, using a Python environment with GTK 4, libadwaita, GStreamer, and the dependencies declared in `pyproject.toml`:

```sh
env -u FREQUENZ_CATALOG python -m frequenzradio gui
```

On the development workstation, the existing `~/Developer/Frequenz/.venv/bin/python` can run the beta's source from `~/Developer/Frequenz-beta` without installing the beta over stable. The runtime application ID is `se.laps.Frequenz.Beta`; preferences, favorites, history, and caches use their own `frequenz-beta` data directory. On Linux this defaults to `~/.local/share/frequenz-beta`; on macOS, `~/Library/Application Support/frequenz-beta`. Never point the `FREQUENZ_CATALOG` override at stable storage. If the beta lacks globe map files, `python -m frequenzradio build-globe` builds them in its own data directory. Installing side by side requires separate packaging metadata and is not part of this source milestone.

## Use the compact tuner

Quit any earlier beta process and reopen this checkout. Unmaximize the beta window, then drag it narrower. At a content width of 1,000 logical pixels or less, the globe and its rail give way to a searchable station list with Stations, Favorites, and Recent tabs. The bottom player and volume control stay visible. When rows extend below the window, the station list keeps its scrollbar visible. Widen it again to get the globe back without restarting playback or clearing your query. Use Ctrl+F (or Command+F on macOS) to focus search and Escape to clear it. A large catalog shows a bounded initial list; search covers the full local station index.

## Try the Studio finish

Open the settings gear, then **Appearance → Studio finish**. The default is Flat. Studio uses a recessed search field, a layered player deck, and raised transport controls. It works with Light or Dark, saves your choice in the beta settings, and does not change the globe palette or playback. Settings uses [Phosphor Gear Light](https://phosphoricons.com/); other owned controls use [Iconoir](https://iconoir.com/). Both sets are bundled offline with their MIT notices and pinned source manifests in `frequenzradio/data/icons/symbolic/`.

## First Listen

On a fresh start, **Start listening** lists stations from the bundled catalog in both layouts. Play a station from its row, search, explore on the globe, or use **Surprise me** to pick at random. The player does not start a random station when you press Play or Space before selecting one. The bottom player reports Connecting, On air, Buffering, Reconnecting, Paused, or Unavailable. If a station remains unavailable after reconnect attempts, the app keeps it selected and offers **Retry** instead of switching stations. Recently played and the resume station update only when playback starts. Restarting restores the last successful station without autoplay.

## Milestones

1. **Foundation:** isolated local app and data; fix the stale result list when a search clears; verify offline station search against the bundled snapshot and check the approved streams.
2. **Compact tuner:** implemented in the source beta. Verified at 480 × 600 and 420 × 500 on Linux; the resize regression also checks search and a running GStreamer pipeline in both directions. macOS runtime testing is still pending.
3. **Visual polish:** Iconoir controls with accessible labels, optional Studio finish, and light-theme contrast fixes. Linux GTK checks cover both finishes, compact and wide layouts, and settings persistence.
4. **First Listen:** implemented and verified on Linux with a fresh profile and local GStreamer fixtures, including a failed source, retry, resize without interruption, and restart without autoplay. macOS and uncoached usability testing are pending.
5. **Beta validation:** test a clean install, real broadcaster streams, platform accessibility and target-platform packaging before distribution. Keep packaging, tags and publication away from stable until explicitly approved.

## Catalog policy

The initial snapshot is the four approved stations, byte-identical to the private station library's snapshot. Keep the private library as the source of truth; package only cleared exports with stable station IDs. Add stations in reviewed batches as the beta progresses: require publisher evidence, inclusion and territory clearance, duplicate checks, and successful playback verification. Do not copy Radio Garden records or ship the research database. A scheduled report-only research/health check is separate from the desktop runtime and cannot publish changes. Qwen stays paused until explicitly resumed.

Before replacing the bundled export, run from the beta checkout with its Python environment:

```bash
python -m frequenzradio catalog-verify-export \
  ../Frequenz-station-library/catalog/stations.json \
  ../Frequenz-station-library/catalog/provenance.json
```

The command checks the snapshot hash, per-station provenance, publisher/host rules, and import into a temporary copy of the app's SQLite search index. It reports added, changed, and removed station IDs as counts, but does not deploy the export, check permission or territory online, or play any streams. Never pass the research SQLite file as `FREQUENZ_CATALOG`: that setting is for an app cache, not a catalog source. After approval, use the reviewed `stations.json` as the bundled snapshot and run `sync` to refresh a beta cache. The database and review records stay private.
