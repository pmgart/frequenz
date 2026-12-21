# Frequenz station directory

The private station library is the source of truth. [`frequenzradio/data/stations.json`](../frequenzradio/data/stations.json) is the app's current approved export: a small, curated **pilot**, not a copy of the historical Radio Garden catalog. The app builds its SQLite search cache from this checked-in snapshot, with no network on first launch. Playback goes to the link published by the broadcaster, including any broadcaster CDN redirect. The app does not download, host or rebroadcast the audio. The directory does not require Hermes, FFmpeg or a service at runtime; only the maintainer's stream checker uses FFmpeg. See [Beta catalog policy](BETA.md#catalog-policy) for the offline export check.

## Provenance and inclusion

| Publisher | Evidence for this pilot | Review boundary |
| --- | --- | --- |
| KEXP | [Live URLs explicitly for third-party players](https://www.kexp.org/streaming-urls/); [Seattle studio](https://www.kexp.org/visit/). | Use a published direct link as-is; do not copy artwork or broadcast content. |
| Radio Swiss Jazz, Classic and Pop | External media-player instructions and direct links: [Jazz](https://www.radioswissjazz.ch/en/reception/internet), [Classic](https://www.radioswissclassic.ch/en/reception/internet), [Pop](https://www.radioswisspop.ch/en/reception/internet). Studio addresses: [Jazz](https://www.radioswissjazz.ch/en/contact) and [Classic](https://www.radioswissclassic.ch/en/contact) in Basel; [Pop](https://www.radioswisspop.ch/en/contact) in Zürich. | Link only to the published streams. |
| Sveriges Radio | [Public stream links](https://om.sverigesradio.se/lankar-till-ljudstrommar-for-alla-kanaler); [SR support distinguishes these from its APIs](https://teknisk-support.sverigesradio.se/org/teknisk-support/d/sveriges-radios-apier/). The [open API terms](https://www.sverigesradio.se/artikel/api-villkor) require written approval for linear-channel use. | **Hold.** We do not use either SR API. Clarify third-party directory inclusion of these direct links with SR before bundling any channel. The checker reports them as leads but does not probe them. |
| SomaFM | [Terms for third-party use](https://somafm.com/contact/tos.html). | **Exclude.** It says it is not approving new third-party apps, even noncommercial ones. An external-player link is not enough by itself. |

Coordinates are approximate **city points**, not transmitter locations, from [Natural Earth populated places](https://www.naturalearthdata.com/downloads/10m-cultural-vectors/10m-populated-places/) ([public-domain terms](https://www.naturalearthdata.com/about/terms-of-use/)). Country codes are stored separately from display names. An approved station has an app-owned ID that stays unchanged when its endpoint or display name changes.

A maintainer can use [Radio Browser](https://www.radio-browser.info/) to find leads, then check the broadcaster's official page for identity, external-player intent, and the exact stream. The directory maintainer must approve the publisher and exact permitted host (and any CDN redirect family) in `directory.py` before probing a candidate. Do not copy station rows, place data, IDs or URLs from Radio Garden. Reject duplicate streams, private/credentialed endpoints, playlists, unsupported codecs, and unclear provenance; leave region-restricted or rights-sensitive links on hold. Never bypass station restrictions. Only short samples are decoded in memory for verification, and the report keeps no audio or personal listening data.

## Repeat once a month

Run from the checkout or a locally installed copy with `ffmpeg` on `PATH`. Reuse the same local report directory each time:

```bash
frequenz catalog-review --discover --report-dir reviews
```

- `--discover` checks the documented Sveriges Radio external-listening page for unlisted MP3 leads; it does not probe or approve those links. Research other broadcasters on their official websites. A source outage or unexpected page is reported separately from an empty list.
- To stage proposed adds or fixes, use the same snapshot schema with just the proposed stations and their locations. Pass `--candidates reviews/candidates.json`. A change to an existing station shows the old and proposed values; an omitted station is **not** a removal request.
- `--report-dir` writes a new dated report and uses the previous dated report in that directory for the last successful decode and failure history. For a one-off check, use `--output path.json` and optionally `--previous path.json`. Repeated failures count at most once per 24 hours and trigger a review, not a deletion. A check from one location is not proof of global availability.
- Review `health`, `proposals`, and `research` in the report. Investigate `retry` and `review-unavailable`; only promote `review-add` or `review-fix` after checking evidence and explicitly approving the change. To approve a change, edit the snapshot in a review branch, run the tests and package the reviewed snapshot. The checker cannot replace an existing file or update a shipped catalog. Catalog updates in this pilot are bundled with the app, not published by a job.

A local scheduler can run this same command without an LLM. Hermes can summarize the resulting JSON for human review; the app and its listeners do not need Hermes. Use an absolute executable and report path in a scheduled job, and restrict writes to the report directory. The discovery adapter covers one official source today; use documented broadcaster pages to research beyond it. Schedule activation and public distribution are separate decisions. See [Hermes scheduled tasks](https://hermes-agent.nousresearch.com/docs/user-guide/features/cron).

## Existing installations

The current pilot uses `station-directory.sqlite`, separate from the historical `catalog.sqlite`. Nothing is imported from the latter. Legacy favorites and history remain in the old file; they are not yet mapped to new station IDs. Favorites within this directory are kept by stable ID across snapshot updates. `frequenz sync` only seeds or refreshes the local cache from the packaged snapshot (offline); `frequenz catalog-review` is the network-using maintainer command. Point `FREQUENZ_CATALOG` only at new paths or caches created by this directory. The old client code and historical research notes still exist in the source tree, but are not used by application startup, search, playback, or catalog maintenance.
