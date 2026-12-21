"""Editorial descriptions and facet labels for the reviewed, bundled station IDs.

This overlay carries no playback URLs and cannot add stations to a snapshot.
"""

STATION_METADATA = {
    "kexp": (
        "Listener-supported Seattle radio spanning music styles and eras.",
        "https://www.kexp.org/about/",
        {"format": ("music",), "language": ("English",), "topic": ("Music discovery",)},
    ),
    "radio-swiss-classic": (
        "Classical works across eras, with German announcements.",
        "https://www.radioswissclassic.ch/en/about-us",
        {"format": ("music",), "genre": ("classical",), "language": ("German",)},
    ),
    "radio-swiss-jazz": (
        "Jazz standards, bebop and Latin music.",
        "https://www.radioswissjazz.ch/en/about-us",
        {"format": ("music",), "genre": ("jazz", "latin"), "topic": ("Swiss jazz",)},
    ),
    "radio-swiss-pop": (
        "Current pop hits and favorites from past decades.",
        "https://www.radioswisspop.ch/en/about-us",
        {"format": ("music",), "genre": ("pop",)},
    ),
}

FACET_NAMES = {"genre": "Music genre", "country": "Country", "region": "Region", "city": "City",
               "language": "Language", "format": "Format", "topic": "Topic", "tier": "Status"}
