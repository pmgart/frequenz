# Private Beta changelog

## 0.6.3, installed 2026-12-20

Publisher-backed classification refresh for 44 existing stations. Same 5118 stations. Filter engine revision 7aa77a5.
- 14 more known formats; 5 first content labels. Four music services leave News & Talk.
- Classification sidecar at install: af098556b177ba43778e8d4306335cb6823602a966e19a3279cd1bf6e7a7391e. Checked tier: 0bbad5301245db4cb20031d59d5adc786cef07634f3f3958c0bf37675a50c4fe.
- Local handoff: Developer/code review/25-release-0.6.3.md. No promotion or public release.

## 0.6.1, installed 2026-12-20

Publisher-backed classification refresh for 392 existing stations. Same 5118 stations. Filter engine revision 7aa77a5.
- 384 additional known listening formats; 140 first content labels. Four incorrect filter memberships suppressed.
- Classification sidecar at install: 87a6d678d88e1e11985144af4ebef75e50175ae0a412829b57ef4a7bd546ae65. Checked tier: 0bbad5301245db4cb20031d59d5adc786cef07634f3f3958c0bf37675a50c4fe.
- Local handoff: Developer/code review/22-release-0.6.1.md. No promotion or public release.

## 0.6.0, installed 2026-12-20

Private discovery system. Same 5118 stations and same tier files. Source: private/beta-dev 7aa77a5.
- Canonical IDs, explicit alias and music parent graph, distinct filter counts, multi-select, chips and map filtering.
- Original content labels and reviewed-only mode; pending directory claims stay outside filter membership.
- Exact service binding, private SQLite evidence generations and offline audits in private/beta-tooling.
- Operator handoff: Developer/code review/20-release-0.6.0.md. Not a public release or station promotion.

## 0.5.4, installed 2026-12-20

**The icon source files record every bundled icon again.** No code change; same 5118 stations and the same Checked
tier as 0.5.3.

- Five controls were drawn again for FREQUENZ on 2026-12-16 (same motif, new geometry, mostly filled even-odd
  contours because GTK symbolic tinting can fill stroke-only paths): globe, heart, filled heart, radio and sun.
  Their `iconoir-source.json` entries now carry the shipped sha256, the adapted Iconoir file each one replaced
  (`replaces_sha256`), the date (`redrawn`) and a short description (`redraw`).
- The glass theme icon was drawn for FREQUENZ in the same change, with no third-party source. It is recorded in the
  new `frequenz-source.json`, under the application license (GPL-3.0-or-later, `LICENSE`).
- Date evidence: the archived generation of 2026-12-16 08:17 still had the pinned Iconoir files; the one of 14:23 is
  the first with the redrawn icons and the glass icon.
- Every bundled SVG is now in exactly one of `iconoir-source.json`, `phosphor-source.json` and
  `frequenz-source.json`, with the hash of the shipped file. `tests/test_iconoir_assets.py` (on `private/beta-dev`)
  no longer carries exceptions, and `beta-500/icon_check.py` checks an installed tree (0.5.3 fails it, 0.5.4 passes).

| File | Change |
|---|---|
| `frequenzradio/data/icons/symbolic/iconoir-source.json` | Five entries marked `redrawn`; adaptation note (`private/beta-dev` cfdbf71) |
| `frequenzradio/data/icons/symbolic/frequenz-source.json` | New: the glass icon |
| `frequenzradio/__init__.py` | `0.5.4` |

## 0.5.3, installed 2026-12-20

**"Surprise me" follows the window size.** Same 5118 stations and the same Checked tier as 0.5.2 data refresh 2
(globe batch D).

- Bug in 0.5.2: "Surprise me" belongs to the compact layout (window narrower than 1080 px). When the window turned
  compact, the button stayed hidden until something refreshed the station list, for example a tab switch. When the
  window turned wide again, the button stayed in the wide layout until the next refresh.
- Fix: one rule, `_sync_surprise_button()` (compact layout, Stations list, list not empty), now runs on every layout
  change as well as on every list refresh.
- Found by the Beta's GUI tests on `private/beta-dev`. `tests/test_beta_gui.py` covers both directions and the tab
  switch; the 0.5.3 smoke (`beta-500/smoke053.py`) checks the installed package and fails on 0.5.2.

| File | Change |
|---|---|
| `frequenzradio/window.py` | `_sync_surprise_button()`, called from `_set_compact()` and `_show_rows()` (`private/beta-dev` 8bbfdf2) |
| `frequenzradio/__init__.py` | `0.5.3` |

## 0.5.2 data refresh 2: globe batch D (town in the station name), installed 2026-12-20

Same app (0.5.2) and the same 5,118 stations; only `checked-tier.sqlite` changed. Since the last refresh the verification pipeline promoted one Checked station (WGVD 97.3 Dwight, Illinois) to Verified, so the list is now 185 Verified + 4,933 Checked.

- **334 Checked stations** now sit on the town their own station name gives, for example "COPE Lleida", "RRI PRO 1 Palembang", "Chérie FM Poitiers" or "LRA 17 Radio Nacional Zapala".
  - Offline: GeoNames cities500 and the region names already on disk; no requests to any service.
  - 273 towns in 43 countries; 210 of them had no dot before. 144 stations came off a country dot and 190 off a region dot.
  - City labels are exact (not "≈"): the station names the town itself.
- **Rules (v2):**
  - The town must be in the station's country.
  - One-word names need ≥ 5,000 people and must not be a common word.
  - Words inside a region name are not towns ("Castilla y León", "Nuevo León").
  - Saint and generic names count only for large towns, or when the station's region confirms them by name.
  - Religious titles count only towns of ≥ 100,000 people.
  - Titles naming two places are skipped.
  - A station on a region dot must land inside that region.
- **Review:** every match was checked by hand.
  - The first version had 341 matches; 26 were wrong (20) or unconfirmable (6), for example "Onda Cero", "4U Motown", "St. Gabriel Catholic Radio" and "Nostalgie … 45 Tours".
  - They led to the v2 rules plus hand exclusions, each with its reason in `title_places.py`: 5 stations, 1 stream host and 4 brand names.
- **Globe:** markers 1,493 → 1,656. Stations on country dots: 2,127 → 1,983. Stations with a city: 36 % → 42 % (exact labels 760 → 1,095).
- **Tooling:** `beta-500/title_places.py` writes `beta-500/titles/matches.json` and `beta-500/titles/review.txt`. `build_tier2.py` applies them after the FCC and Wikidata matches, before region markers.
- Installed `checked-tier.sqlite` sha256: `0bbad5301245db4cb20031d59d5adc786cef07634f3f3958c0bf37675a50c4fe`.

## 0.5.2 data refresh 1: globe batch C (Wikidata places), installed 2026-12-19

Same app (0.5.2) and the same 5,118 stations; only `checked-tier.sqlite` changed.

- **300 Checked stations** now sit on a city found through their homepage: homepage → Wikidata radio-station item (official website, P856) → its city.
  - The city comes from the item's statements, in this order: licensed to broadcast to (P1408), headquarters (P159), location (P276), located in (P131). Fallback: the item's own coordinate (P625), marked "≈".
  - 232 cities are exact and 68 approximate ("≈").
  - The cities span 79 places in 32 countries; 204 of the stations are French.
- **Identity rules:** the item must be a radio station (subclass of Q14350), not a network, programme or broadcaster. Its name must be in the station's title.
  - Rejected: titles with a place name the item lacks, such as "Eska Suwalki" on "Radio Eska" (42).
  - Rejected: names that differ (94); items that are not a radio station (196); items without a city (168).
- **Districts and other names:** city districts map to their city ("Novi Zagreb – istok" → ≈ Zagreb, "Beyoğlu" → ≈ Istanbul). GeoNames alternate names are matched, so "Ghent" joins the "Gent" dot.
- **Region check:** 43 stations with a Radio Browser region were compared with their new city; all were consistent.
- **Policy:** `query.wikidata.org` disallows `/sparql` in robots.txt. Pablo approved a one-off use for this batch: an identified User-Agent, one request at a time with a 2 s pause, and every answer cached on disk. The batch used 49 queries in total, against an agreed limit of about 80. Wikidata content is CC0.
- **Globe:** markers 1,457 → 1,493. Stations on country dots: 2,384 → 2,127. France country dot: 430 → 231. Stations with a city: 30 % → 36 % (exact labels 528 → 760).
- **Tooling:** `beta-500/wikidata_places.py` (`candidates | pilot [N] | full`) writes `beta-500/wikidata/matches.json` and its cache in `beta-500/wikidata/cache/`. `build_tier2.py` applies the matches after the FCC matches, before region markers.
- Installed `checked-tier.sqlite` sha256: `263f70edba2b545eb24e27e0ebef8a8cf9fca532118073c8870f266a2e408ada`.

## 0.5.2, installed 2026-12-19

**Light theme: gray canvas instead of white** (Pablo: "too flat and bright"). Same 5118 stations and the same
Checked tier as 0.5.1 data refresh 1.

- The light window background is `#e5e5e5` (top-left) to `#dde1e6` (bottom-right) instead of `#ffffff` to `#edf2f7`.
  The header, rail, station cards, "Pick a station" card, zoom and player keep their white surfaces, so they now
  stand out from the canvas. Same diagonal light as before.
- Glass and dark themes are unchanged. Text on the canvas keeps at least 5.9:1 contrast (muted text `#465668`).

| File | Change |
|---|---|
| `frequenzradio/data/style.css` | `window.fq-light` background gradient |
| `frequenzradio/__init__.py` | `0.5.2` |

## 0.5.1 data refresh 1: globe batch B (FCC cities), installed 2026-12-19

Same app (0.5.1) and the same 5,118 stations; only `checked-tier.sqlite` changed.

- **357 US Checked stations** now sit on their FCC community of license instead of a state or country marker, for example WNUR → Evanston, IL and KZOO → Honolulu, HI.
  - Source: the FCC CDBS `facility.dat` (public domain). The FCC froze that file on 2023-10-01; LMS, its successor, disallows robots.
  - Matching: a call sign alone is never enough. A match also needs the call sign in the stream URL or homepage, or the station's frequency in its name.
  - Rejected: any match that contradicts the frequency in the name or the station's state.
  - Cities come from GeoNames; the city label is exact, not "≈".
- **Globe markers:** 1,202 → 1,457. Stations on country markers: 2,420 → 2,384. Region markers: 345 → 342.
- **New tier columns:** `geo_source` and `geo_ref` record where each location comes from: pinned city, review location, coordinates, fcc, region or country.
- **Tooling:** `beta-500/fcc_cities.py` writes `beta-500/fcc/matches.json`; `build_tier2.py` applies it; `refresh_tier.py` installs it.
- Installed `checked-tier.sqlite` sha256: `e24af7b5740067b868af95758b805e625ad2121402dee8a916b3103820bab384`.

## 0.5.1, installed 2026-12-19

**Batch A: region markers on the globe.** Same 5118 stations as 0.5.0 (184 Verified + 4934 Checked).

### Features
- **Region markers:** Checked stations without a known city but with an ISO 3166-2 region (from Radio Browser) get a
  marker on that region's Natural Earth label point ("Texas", "Bayern", "Dubayy") instead of the country group.
  345 region markers on the globe.
- **One location source:** every Checked station is placed where its tier row says (city area, region or country),
  also when it comes from the older review overlay, so the list and the globe agree. 148 overlay stations moved
  from a country group to their GeoNames city area.
- Marker detail says "Region"; tooltip and About credit Natural Earth (public domain) for regions.

### Files
| File | Change |
|---|---|
| `frequenzradio/experimental/map_groups.py` | `_place()`, `_get()`; tier placement for tier rows; region titles |
| `frequenzradio/catalog.py` | `checked_places()` also returns `region` |
| `frequenzradio/window.py` | "Region" marker detail; Natural Earth credit in tooltip and About |
| `frequenzradio/__init__.py` | `0.5.1` |

### Data (not in Git)
`checked-tier.sqlite` schema 2 with `beta:region:<ISO 3166-2>` place ids, built by `beta-500/build_tier2.py` with
`beta-500/regions.py` (Natural Earth 5.1.1 admin-1 label points, `naturalearth/admin1.json`).

## 0.5.0, installed 2026-12-19

**Goal:** 5,000 searchable stations on the globe (plan 09; decisions D1–D3 approved 2026-12-19).

**Result:** 184 Verified + 4934 Checked = **5118** stations in the main list and on the globe.

### Features
- **Checked tier v2:** the re-checked overlay rows plus stations from cohort 2, which were never in the Beta before. Each
  passed a fresh, silent, sandboxed audio check on 2026-12-19. Robots.txt was respected.
- **Globe markers from the tier DB.** Every Checked station has a city-area marker (GeoNames, shown "≈") or a
  country-group marker, and plays from it.
- **Paged station list:** 250 rows, then "Show more". List and filter caps raised to 20,000.
- About text credits GeoNames (CC BY 4.0) and Radio Browser for city areas.

### Files
| File | Change |
|---|---|
| `frequenzradio/catalog.py` | `checked_places()`; caps 2,000 → 20,000 |
| `frequenzradio/experimental/map_groups.py` | `groups(tier_rows)` adds markers for tier rows outside the overlay |
| `frequenzradio/window.py` | Globe uses tier rows; paged list (`_render_more`, `PAGE = 250`); About text |
| `frequenzradio/__init__.py` | `0.5.0` |

### Data (not in Git)
`checked-tier.sqlite` schema 2 (adds `lat`, `lng`, `source`), built by `beta-500/build_tier2.py` from
`beta-500/recheck` and `beta-500/cohort2` (+ `retry1`) receipts.

## 0.4.0, installed 2026-12-19

**Goal:** first step to 500 playable stations with Country/City filtering and more metadata.

**Result:** 1,164 stations in the main list = 184 Verified + 980 Checked, in 69 countries.

### Features
- **Checked tier.** Stations that passed a fresh, silent, sandboxed audio check on 2026-12-19. They
  play in the main player and appear in search, favorites, history and random. They are labelled
  separately and never counted as verified.
- **Region and City filters**, combinable with Country, Language, Genre, Format, Topic and Status.
  Choosing a country narrows Region and City to that country.
- **Status filter** (Verified / Checked) under "More filters".
- **Globe markers** list their Checked stations as playable rows. A playing Checked station
  highlights its marker.
- List cap raised from 1,000 to 2,000 rows.

### Look
- Second line on each station row: tier badge + genre · language · codec bitrate.
- Location shows city where documented (≈ when approximate), otherwise region, then country.
- The station's own description is shown when there is no editorial one.
- Tagline: `N ON GLOBE · 184 VERIFIED · 980 CHECKED`. The About box explains the two tiers.

### Files
| File | Change |
|---|---|
| `frequenzradio/catalog.py` | TEMP view `all_stations` = verified ∪ read-only attached Checked tier; facet queries; `places_for()`; `tier_counts()` |
| `frequenzradio/window.py` | Filter panel, cascading Country → Region/City, row metadata line and badge, globe marker rows, tagline |
| `frequenzradio/directory.py` | Attaches `$FREQUENZ_CHECKED` read-only after the snapshot install |
| `frequenzradio/station_metadata.py` | `FACET_NAMES` adds region, city, tier |
| `frequenzradio/data/style.css` | `.fq-tier*`, `.fq-row-meta` |
| `frequenzradio/__init__.py` | `0.4.0` |
| `packaging/private-beta/launch` | `export FREQUENZ_CHECKED="$ROOT/checked-tier.sqlite"` |

### Unchanged
The verified SQLite table, `verified.json`, the receipts, the pipeline installer contract (its own
`direct-review/smoke.py` passes on 0.4.0), user favorites and history.

### Data (not in Git)
`checked-tier.sqlite` is built by `~/.local/state/frequenz-catalog/beta-500/build_tier.py` from the
re-check receipts. Removing it, or the launcher line, gives a verified-only app.

## 0.3.0 (installed), snapshot recorded 2026-12-19

- The installed tree as it stood before 0.4.0: 184 verified stations from guarded pipeline installs.
- Not a clean export of `beta/frequenz`. It adds the experimental overlay (`frequenzradio/experimental/`),
  `genres.py`, `station_metadata.py`, category review, the globe atlas and newer icons.
- Every pipeline install between 2026-12-14 and 2026-12-18 kept `__version__ = "0.3.0"`. Station
  counts in the archive index tell those generations apart.
