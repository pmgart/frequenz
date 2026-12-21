# Private Beta release line

This branch records **exactly what was installed** at `~/.local/opt/frequenz-private-beta`.
It is the Git history for the private Beta. The public line is `main` with tags `v*`.

| Ref | Meaning |
|---|---|
| `private/beta-releases` | One commit per installed private version. Local only. |
| `private-beta-0.3.0-installed` | Installed tree before 0.4.0: 184 verified stations, app 0.3.0 (2026-12-19). |
| `private-beta-0.4.0` | Private Beta 0.4.0: 184 verified + 980 checked, Country/Region/City filters. |
| `private-beta-0.5.0` | Private Beta 0.5.0: 184 verified + 4934 checked on the globe; tier v2; paged list. |
| `private-beta-0.5.1` | Private Beta 0.5.1: region markers (348 in the tier); same 5118 stations. |
| `private-beta-0.5.1-data1` | 0.5.1 data refresh 1: globe batch B (FCC cities), installed 2026-12-19 (data refresh, app 0.5.1). |
| `private-beta-0.5.2` | Private Beta 0.5.2: light theme on a gray canvas (#e5e5e5); same 5118 stations. |
| `private-beta-0.5.2-data1` | 0.5.2 data refresh 1: globe batch C (Wikidata places), installed 2026-12-19 (data refresh, app 0.5.2). |
| `private-beta-0.5.2-data2` | 0.5.2 data refresh 2: globe batch D (town in the station name), installed 2026-12-20 (data refresh, app 0.5.2). |
| `private-beta-0.5.3` | Private Beta 0.5.3: "Surprise me" follows the window size; same 5118 stations. |
| `private-beta-0.5.4` | Private Beta 0.5.4: icon source files record the five redrawn controls and the glass icon; same 5118 stations. |
| `private-beta-0.6.0` | Faceted discovery and map parity; same 5118 stations. |
| `private-beta-0.6.1` | Publisher-backed classifications for 392 services; same 5118 stations. |
| `private-beta-0.6.3` | Publisher-backed classifications for 44 services; same 5118 stations. |

**What changed between two versions:** `git diff private-beta-0.3.0-installed private-beta-0.4.0 --stat`

**Never push this branch or its tags.** `frequenzradio/directory.py` holds private station endpoints.
A `pre-push` hook in the shared Git directory refuses `private/*` branches and `private-beta-*` tags.

Private station data (stream URL lists, locations) and the generated globe atlas (36 MB, rebuilt by frequenzradio/globe_build.py) are not committed. Their SHA-256 values are in `docs/private-beta/EXCLUDED-DATA.sha256`, so the installed
files can be checked against this commit.

Layout on the workstation, current version, and the rollback archive:
`~/Developer/code review/00-START-HERE.md`.

The launcher is `packaging/private-beta/launch`. It runs with the stable checkout's virtualenv,
`~/Developer/Frequenz/.venv`.
