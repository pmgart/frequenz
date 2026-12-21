"""Private display-only genres. Exact station IDs, not inferred from user activity.
Existing editorial facets, station/program names and locally indexed source tags.
Unknown genres stay unset. Never changes the verified directory or review status.
"""
GENRES = {
 "wrti-classical": ["Classical"], "wrti-jazz": ["Jazz"],
 "on-gothic": ["Gothic"],
 "vermont-public": ["News & Talk"],
 "laut-fraktal-phere": ["Electronic"],
 "1a-2000er": [
  "2000s"
 ],
 "1a-60er": [
  "60s"
 ],
 "1a-70er": [
  "70s"
 ],
 "1a-80er": [
  "80s"
 ],
 "1a-90er": [
  "90s"
 ],
 "1a-charts": [
  "Hits & Charts"
 ],
 "1a-chillout": [
  "Chillout"
 ],
 "1a-christmas": [
  "Christmas"
 ],
 "1a-classicrock": [
  "Classic Rock",
  "Rock"
 ],
 "1a-deutschpop": [
  "German Pop",
  "Pop"
 ],
 "1a-deutschrap": [
  "German Rap",
  "Hip-Hop"
 ],
 "1a-entspannt": [
  "Relaxation"
 ],
 "1a-hits": [
  "Hits & Charts"
 ],
 "1a-jazz": [
  "Jazz"
 ],
 "1a-oldies": [
  "Oldies"
 ],
 "1a-party": [
  "Party"
 ],
 "1a-pop": [
  "Pop"
 ],
 "1a-relax": [
  "Relaxation"
 ],
 "1a-rock": [
  "Rock"
 ],
 "1a-schlager": [
  "Schlager"
 ],
 "1a-schlagergold": [
  "Schlager"
 ],
 "1a-schlagerkult": [
  "Schlager"
 ],
 "1a-volksmusik": [
  "Volksmusik"
 ],
 "1a-weihnachten": [
  "Christmas"
 ],
 "exp-1046": [
  "Hits & Charts",
  "Pop"
 ],
 "exp-1049": [
  "Hip-Hop",
  "Hits & Charts",
  "R&B"
 ],
 "exp-1050": [
  "Country",
  "Eclectic",
  "Pop",
  "Rock"
 ],
 "exp-1051": [
  "Pop"
 ],
 "exp-1055": [
  "Chanson",
  "Electro",
  "Electronic",
  "Rock"
 ],
 "exp-1058": [
  "Folk"
 ],
 "exp-1060": [
  "Dance",
  "Electronic"
 ],
 "exp-1065": [
  "Electronic",
  "Hip-Hop",
  "House",
  "Jazz",
  "R&B",
  "Soul",
  "Techno"
 ],
 "exp-1236": [
  "Islamic",
  "Religious"
 ],
 "exp-1241": [
  "Anime",
  "Downtempo",
  "Drum & Bass",
  "Eclectic",
  "Electronic",
  "Experimental",
  "Jazz",
  "Psychedelic",
  "Rock",
  "Trance"
 ],
 "exp-1242": [
  "Dance",
  "EDM",
  "Electronic"
 ],
 "exp-1243": [
  "Ambient",
  "Electro",
  "Electronic",
  "Hip-Hop",
  "House",
  "R&B",
  "Soul"
 ],
 "exp-1247": [
  "Alternative",
  "Eclectic",
  "Freeform",
  "Indie"
 ],
 "exp-1250": [
  "2000s",
  "90s",
  "Dance",
  "Hits & Charts",
  "Pop"
 ],
 "exp-1252": [
  "Rock"
 ],
 "exp-1263": [
  "Hip-Hop",
  "Hits & Charts",
  "Rap"
 ],
 "exp-1264": [
  "News & Talk"
 ],
 "exp-1283": [
  "Classic Rock",
  "Dance",
  "Disco",
  "Eclectic",
  "Oldies",
  "Pop",
  "Rock"
 ],
 "exp-202": [
  "Classic Rock",
  "News & Talk",
  "Pop",
  "Rock"
 ],
 "exp-216": [
  "Afrobeats",
  "Highlife",
  "Hiplife",
  "News & Talk",
  "Sports"
 ],
 "exp-250": [
  "News & Talk"
 ],
 "exp-257": [
  "African Music",
  "News & Talk"
 ],
 "exp-258": [
  "Alternative",
  "Indie",
  "Rock"
 ],
 "exp-335": [
  "Eclectic",
  "Electronic",
  "Indie",
  "Pop",
  "Rock"
 ],
 "exp-336": [
  "Christian",
  "Religious"
 ],
 "exp-344": [
  "Funk",
  "Lounge",
  "Rare Groove",
  "Soul"
 ],
 "exp-352": [
  "Hits & Charts",
  "Rock"
 ],
 "exp-355": [
  "Hip-Hop",
  "Rap",
  "Urban"
 ],
 "exp-371": [
  "Classical"
 ],
 "exp-373": [
  "Pop"
 ],
 "exp-376": [
  "EDM",
  "Electronic"
 ],
 "exp-378": [
  "News & Talk"
 ],
 "exp-381": [
  "Pop",
  "Pop Rock",
  "Rock"
 ],
 "exp-382": [
  "News & Talk"
 ],
 "exp-386": [
  "Classic Rock",
  "Rock"
 ],
 "exp-394": [
  "Arrocha",
  "Forró",
  "Latin",
  "Pisadinha",
  "Pop",
  "Sertanejo"
 ],
 "exp-403": [
  "Dance",
  "Electro",
  "Electronic",
  "Hits & Charts",
  "Pop"
 ],
 "exp-412": [
  "Cumbia",
  "Latin",
  "Salsa",
  "Tropical",
  "Vallenato"
 ],
 "exp-425": [
  "Country"
 ],
 "exp-501": [
  "News & Talk"
 ],
 "exp-502": [
  "Alternative",
  "Alternative Rock",
  "Grunge",
  "Rock"
 ],
 "exp-516": [
  "Christian",
  "Gospel",
  "Religious"
 ],
 "exp-525": [
  "News & Talk"
 ],
 "exp-529": [
  "Alternative Rock",
  "Ambient",
  "Americana",
  "Chillhop",
  "Classical",
  "Country",
  "EDM",
  "Eclectic",
  "Electronic",
  "Jazz",
  "Lo-Fi",
  "Lounge",
  "Organ",
  "Rock",
  "Singer-Songwriter",
  "Soundtracks"
 ],
 "exp-533": [
  "Eclectic"
 ],
 "exp-540": [
  "Classic Rock",
  "Rock"
 ],
 "exp-544": [
  "Greek Pop",
  "Pop"
 ],
 "exp-552": [
  "Pop"
 ],
 "exp-561": [
  "News & Talk"
 ],
 "exp-592": [
  "2000s",
  "80s",
  "90s",
  "Dance",
  "Pop"
 ],
 "exp-593": [
  "Celtic",
  "Folk"
 ],
 "exp-599": [
  "Christian",
  "Gospel",
  "Religious",
  "Worship"
 ],
 "exp-601": [
  "News & Talk"
 ],
 "exp-603": [
  "News & Talk"
 ],
 "exp-605": [
  "Ballads",
  "Latin",
  "Love Songs",
  "Pop",
  "Rock",
  "Spanish Pop",
  "Spanish Rock"
 ],
 "exp-610": [
  "Blues",
  "Rock",
  "Roots Rock"
 ],
 "exp-612": [
  "Classic Rock",
  "Hard Rock",
  "Heavy Metal",
  "Metal",
  "Punk",
  "Rock"
 ],
 "exp-622": [
  "Adult Contemporary",
  "Country"
 ],
 "exp-626": [
  "Classical"
 ],
 "exp-634": [
  "Sports"
 ],
 "exp-636": [
  "2000s",
  "80s",
  "90s",
  "Dance",
  "Pop"
 ],
 "exp-642": [
  "Disco",
  "Electronic",
  "Funk",
  "Happy Hardcore",
  "Hits & Charts",
  "House",
  "Pop",
  "R&B",
  "Rock",
  "Soul"
 ],
 "exp-648": [
  "Dance",
  "Pop"
 ],
 "exp-651": [
  "Alternative",
  "Dance",
  "Dub",
  "Dub Techno",
  "Dubstep",
  "Electronic",
  "Experimental",
  "House",
  "Indie",
  "Techno"
 ],
 "exp-657": [
  "Breakbeats",
  "Drum & Bass",
  "Electronic",
  "Jungle",
  "Liquid Drum & Bass"
 ],
 "exp-659": [
  "Chillout",
  "Dangdut",
  "Electronic",
  "Hits & Charts",
  "Pop"
 ],
 "exp-660": [
  "80s",
  "90s",
  "News & Talk"
 ],
 "exp-665": [
  "News & Talk"
 ],
 "exp-666": [
  "Dance",
  "Electronic",
  "House",
  "Progressive",
  "Techno",
  "Trance"
 ],
 "exp-702": [
  "Chanson",
  "News & Talk",
  "Pop"
 ],
 "exp-703": [
  "Alternative",
  "Eclectic"
 ],
 "exp-712": [
  "Christian",
  "Flamenco",
  "Gospel",
  "Religious",
  "Worship"
 ],
 "exp-714": [
  "Sports"
 ],
 "exp-717": [
  "Christian",
  "Religious"
 ],
 "exp-72": [
  "Christian",
  "Religious",
  "Spoken Word"
 ],
 "exp-720": [
  "News & Talk"
 ],
 "exp-73": [
  "Country"
 ],
 "exp-757": [
  "Dance",
  "Disco Polo",
  "Electronic",
  "House",
  "Trance"
 ],
 "exp-760": [
  "Ambient",
  "Chillout",
  "Deep House",
  "Downtempo",
  "Electronic",
  "House",
  "Instrumental",
  "Lounge"
 ],
 "exp-763": [
  "Classical"
 ],
 "exp-824": [
  "Deep House",
  "Electronic",
  "House",
  "Techno"
 ],
 "exp-828": [
  "Eclectic",
  "Pop",
  "Rock",
  "World"
 ],
 "exp-829": [
  "Pop"
 ],
 "exp-831": [
  "Greek Pop",
  "News & Talk",
  "Pop"
 ],
 "exp-837": [
  "Amapiano",
  "Eclectic",
  "Electronic",
  "Hip-Hop",
  "House",
  "Pop",
  "R&B",
  "Rock"
 ],
 "exp-854": [
  "Hip-Hop",
  "Hits & Charts",
  "Pop",
  "Rap"
 ],
 "exp-857": [
  "Hits & Charts",
  "News & Talk"
 ],
 "exp-859": [
  "German Pop",
  "Pop"
 ],
 "exp-865": [
  "Electronic",
  "House",
  "Soul",
  "Soulful House"
 ],
 "exp-876": [
  "Christian",
  "Religious"
 ],
 "exp-882": [
  "Hard Rock",
  "Heavy Metal",
  "Metal",
  "Punk",
  "Rock",
  "Rock & Roll"
 ],
 "exp-891": [
  "70s",
  "80s",
  "Pop"
 ],
 "exp-892": [
  "Electronic",
  "Folk",
  "News & Talk"
 ],
 "exp-897": [
  "Comedy",
  "Pop"
 ],
 "exp-899": [
  "Chanson",
  "Eclectic",
  "Electronic",
  "Funk",
  "Hip-Hop",
  "Reggae",
  "Rock",
  "Samba",
  "Trip-Hop"
 ],
 "exp-905": [
  "Eclectic",
  "Highlife",
  "Hip-Hop",
  "Reggae"
 ],
 "exp-910": [
  "Garage Punk",
  "Garage Rock",
  "Hard Rock",
  "Psychedelic",
  "Punk",
  "Rock",
  "Surf Rock"
 ],
 "exp-912": [
  "Rock"
 ],
 "exp-916": [
  "News & Talk"
 ],
 "exp-917": [
  "News & Talk"
 ],
 "exp-918": [
  "Folk",
  "Pop"
 ],
 "exp-921": [
  "Ambient",
  "Bossa Nova",
  "Deep House",
  "Electronic",
  "Experimental",
  "House",
  "Lo-Fi",
  "Synthwave"
 ],
 "exp-923": [
  "Chanson",
  "Eclectic"
 ],
 "exp-927": [
  "Dance",
  "Pop"
 ],
 "exp-945": [
  "60s",
  "70s",
  "80s",
  "Disco",
  "Funk",
  "Motown",
  "Oldies",
  "P-Funk",
  "R&B",
  "Rare Groove",
  "Soul"
 ],
 "exp-951": [
  "Ambient",
  "Electronic"
 ],
 "exp-979": [
  "Pop"
 ],
 "exp-981": [
  "Hits & Charts",
  "Pop",
  "World"
 ],
 "exp-985": [
  "Chillout",
  "Disco",
  "Eclectic",
  "Electronic",
  "Hip-Hop",
  "Pop"
 ],
 "exp-995": [
  "Alternative Rock",
  "Rock"
 ],
 "fred-film-bulgarian": [
  "Film & Culture"
 ],
 "fred-film-entertainment": [
  "Film & Culture"
 ],
 "fred-film-extra": [
  "Film & Culture"
 ],
 "fred-film-german": [
  "Film & Culture"
 ],
 "fred-film-italian": [
  "Film & Culture"
 ],
 "fred-film-spanish": [
  "Film & Culture"
 ],
 "fred-fredfilmfr": [
  "Film & Culture"
 ],
 "fred-fredradiocz": [
  "Film & Culture"
 ],
 "fred-fredradiodk": [
  "Film & Culture"
 ],
 "fred-fredradioedu": [
  "Film & Culture"
 ],
 "fred-fredradioen": [
  "Film & Culture"
 ],
 "fred-fredradiogr": [
  "Film & Culture"
 ],
 "fred-fredradiohr": [
  "Film & Culture"
 ],
 "fred-fredradiohu": [
  "Film & Culture"
 ],
 "fred-fredradioind": [
  "Film & Culture"
 ],
 "fred-fredradiois": [
  "Film & Culture"
 ],
 "fred-fredradiolt": [
  "Film & Culture"
 ],
 "fred-fredradiolv": [
  "Film & Culture"
 ],
 "fred-fredradionl": [
  "Film & Culture"
 ],
 "fred-fredradiopo": [
  "Film & Culture"
 ],
 "fred-fredradiopt": [
  "Film & Culture"
 ],
 "fred-fredradioru": [
  "Film & Culture"
 ],
 "fred-fredradiosar": [
  "Film & Culture"
 ],
 "fred-fredradiosi": [
  "Film & Culture"
 ],
 "fred-fredradiosk": [
  "Film & Culture"
 ],
 "kexp": [
  "Eclectic"
 ],
 "kgnu-community": [
  "Eclectic",
  "News & Talk"
 ],
 "krac-ambient": [
  "Ambient",
  "Chillout",
  "Downtempo",
  "Electronic",
  "Instrumental"
 ],
 "krac-country": [
  "Country"
 ],
 "krac-ebm-industrial": [
  "Aggrotech",
  "Dark Electro",
  "EBM",
  "Electronic",
  "Industrial",
  "Pop",
  "Synthpop"
 ],
 "krac-electro": [
  "Electro",
  "Electronic",
  "House",
  "Synthwave",
  "Techno"
 ],
 "krac-folk": [
  "Acoustic",
  "Americana",
  "Folk",
  "Singer-Songwriter"
 ],
 "krac-franco": [
  "Chanson",
  "Indie",
  "Indie Rock",
  "Rock"
 ],
 "krac-indie": [
  "Alternative",
  "Indie",
  "Indie Pop",
  "Indie Rock",
  "Pop",
  "Rock"
 ],
 "krac-jazz": [
  "Bebop",
  "Contemporary Jazz",
  "Instrumental",
  "Jazz",
  "Smooth Jazz"
 ],
 "krac-kracradio": [
  "Alternative",
  "Alternative Rock",
  "Electronic",
  "Indie",
  "Rock"
 ],
 "krac-metal": [
  "Black Metal",
  "Death Metal",
  "Heavy Metal",
  "Metal",
  "Rock"
 ],
 "krac-pop": [
  "Pop"
 ],
 "krac-postpunk": [
  "Coldwave",
  "Darkwave",
  "New Wave",
  "Post-Punk",
  "Punk",
  "Rock"
 ],
 "krac-rock": [
  "Alternative",
  "Classic Rock",
  "Indie Rock",
  "Punk",
  "Rock"
 ],
 "laut-mountainreggaeradio": [
  "Reggae"
 ],
 "laut-onedrop": [
  "Dub",
  "Reggae"
 ],
 "laut-swingtime": [
  "1930s",
  "1940s",
  "Big Band",
  "Jazz",
  "Swing"
 ],
 "omaneo-genussreise": [
  "Bossa Nova",
  "Chillout",
  "Eclectic",
  "Lounge",
  "World"
 ],
 "omaneo-instrumental": [
  "Acoustic",
  "Ambient",
  "Chillout",
  "Electronic",
  "Instrumental",
  "Lounge"
 ],
 "omaneo-kaffeewissen": [
  "News & Talk",
  "Podcast"
 ],
 "omaneo-kaffeewissen-en": [
  "News & Talk",
  "Podcast"
 ],
 "omaneo-kaffeewissen-es": [
  "News & Talk",
  "Podcast"
 ],
 "omaneo-kaffeewissen-fr": [
  "News & Talk",
  "Podcast"
 ],
 "omaneo-omaneo-podcast": [
  "News & Talk",
  "Podcast"
 ],
 "omaneo-omaneo-radio": [
  "Ambient",
  "Chillout",
  "Electronic",
  "Jazz",
  "Lounge"
 ],
 "omaneo-omaneo-radio-en": [
  "Ambient",
  "Chillout",
  "Eclectic",
  "Electronic",
  "Jazz",
  "Lounge"
 ],
 "on-2000s": [
  "2000s"
 ],
 "on-2010s": [
  "2010s"
 ],
 "on-50s": [
  "50s"
 ],
 "on-60s": [
  "60s"
 ],
 "on-70s": [
  "70s"
 ],
 "on-80s": [
  "80s"
 ],
 "on-90s": [
  "90s"
 ],
 "on-blues": [
  "Blues"
 ],
 "on-charts": [
  "Hits & Charts"
 ],
 "on-chillout": [
  "Chillout"
 ],
 "on-christmas": [
  "Christmas"
 ],
 "on-classicrock": [
  "Classic Rock",
  "Rock"
 ],
 "on-country": [
  "Country"
 ],
 "on-dance": [
  "Dance"
 ],
 "on-deutschpop": [
  "German Pop",
  "Pop"
 ],
 "on-deutschrap": [
  "German Rap",
  "Hip-Hop"
 ],
 "on-disco": [
  "Disco"
 ],
 "on-electro": [
  "Electro",
  "Electronic"
 ],
 "on-evergreens": [
  "Oldies"
 ],
 "on-greatesthits": [
  "Hits & Charts"
 ],
 "on-heavymetal": [
  "Heavy Metal",
  "Metal"
 ],
 "on-hits": [
  "Hits & Charts"
 ],
 "on-house": [
  "Electronic",
  "House"
 ],
 "on-indie": [
  "Indie"
 ],
 "on-jazz": [
  "Jazz"
 ],
 "on-klassik": [
  "Classical"
 ],
 "on-kpop": [
  "K-Pop",
  "Pop"
 ],
 "on-latin": [
  "Latin"
 ],
 "on-lounge": [
  "Lounge"
 ],
 "on-love": [
  "Love Songs"
 ],
 "on-movies": [
  "Soundtracks"
 ],
 "on-newwave": [
  "New Wave"
 ],
 "on-oldies": [
  "Oldies"
 ],
 "on-party": [
  "Party"
 ],
 "on-pop": [
  "Pop"
 ],
 "on-reggae": [
  "Reggae"
 ],
 "on-relax": [
  "Relaxation"
 ],
 "on-rock": [
  "Rock"
 ],
 "on-schlager": [
  "Schlager"
 ],
 "on-schlagergold": [
  "Schlager"
 ],
 "on-schlagerkult": [
  "Schlager"
 ],
 "on-smoothjazz": [
  "Jazz",
  "Smooth Jazz"
 ],
 "on-softpop": [
  "Pop",
  "Soft Pop"
 ],
 "on-softrock": [
  "Rock",
  "Soft Rock"
 ],
 "on-techno": [
  "Electronic",
  "Techno"
 ],
 "on-top40": [
  "Hits & Charts"
 ],
 "on-volksmusik": [
  "Volksmusik"
 ],
 "on-weihnachten": [
  "Christmas"
 ],
 "radio-swiss-classic": [
  "Classical"
 ],
 "radio-swiss-jazz": [
  "Jazz",
  "Latin"
 ],
 "radio-swiss-pop": [
  "Pop"
 ],
 "sr-ekot-direkt": [
  "News & Talk"
 ],
 "sr-knattekanalen": [
  "Children’s"
 ],
 "sr-p1": [
  "News & Talk"
 ],
 "vermont-classical": [
  "Classical"
 ],
 "wpr-news": [
  "News & Talk"
 ],
 "wxtj": [
  "Eclectic",
  "Rock"
 ]
}


# Metadata-rich Experimental cohort. Not verified entries.
GENRES.update({
 "exp-3401": [
  "Blues",
  "Classic Rock",
  "Hard Rock",
  "Heavy Metal"
 ],
 "exp-3063": [
  "Funk",
  "Jazz",
  "Latin",
  "Soul",
  "World"
 ],
 "exp-1786": [
  "Techno",
  "Dance",
  "Pop",
  "Trance",
  "Urban"
 ],
 "exp-2433": [
  "Hard Rock",
  "80s",
  "Heavy Metal",
  "Metal",
  "Rock"
 ],
 "exp-5095": [
  "Cumbia",
  "Latin",
  "Salsa"
 ],
 "exp-5012": [
  "Smooth Jazz",
  "Chillout",
  "Instrumental",
  "Lounge",
  "Jazz"
 ],
 "exp-1829": [
  "Smooth Jazz",
  "Classic Rock",
  "Jazz",
  "Lounge"
 ],
 "exp-2309": [
  "Indie Rock",
  "Indie",
  "Rock"
 ],
 "exp-1302": [
  "Hard Rock",
  "Pop Rock",
  "Rock"
 ],
 "exp-3211": [
  "Downtempo",
  "Chillout",
  "Deep House",
  "House",
  "Lounge"
 ],
 "exp-2945": [
  "80s",
  "90s",
  "Disco",
  "Rock"
 ],
 "exp-2812": [
  "Hard Rock",
  "Heavy Metal",
  "Metal",
  "Rock"
 ],
 "exp-2834": [
  "90s",
  "Dance",
  "EDM",
  "Electronic"
 ],
 "exp-2643": [
  "Classic Rock",
  "60s",
  "70s",
  "80s",
  "Rock"
 ],
 "exp-3405": [
  "Electronic",
  "Jazz",
  "Pop",
  "Reggae",
  "Rock"
 ],
 "exp-2870": [
  "Heavy Metal",
  "Metal",
  "Post-Punk",
  "Punk",
  "Rock"
 ],
 "exp-2526": [
  "Alternative Rock",
  "Indie Rock",
  "Rock"
 ],
 "exp-4310": [
  "House",
  "Deep House",
  "Electronic",
  "Soulful House",
  "Techno"
 ],
 "exp-3015": [
  "Cumbia",
  "Salsa",
  "Tropical",
  "Latin"
 ],
 "exp-1756": [
  "Alternative",
  "Eclectic",
  "Indie",
  "Indie Pop",
  "Indie Rock"
 ],
 "exp-8010": [
  "Jazz",
  "News & Talk",
  "World"
 ],
 "exp-4961": [
  "News & Talk",
  "Oldies",
  "Pop",
  "Rock"
 ],
 "exp-3396": [
  "Classic Rock",
  "Pop Rock",
  "Rock"
 ],
 "exp-499": [
  "Indie Rock",
  "Indie",
  "Rock"
 ],
 "exp-3457": [
  "Country",
  "Pop",
  "Rock",
  "Eclectic"
 ],
 "exp-1656": [
  "Disco",
  "Electro",
  "Funk",
  "Reggae",
  "Soul"
 ],
 "exp-4859": [
  "House",
  "Dance",
  "Deep House",
  "Electronic"
 ],
 "exp-5082": [
  "Alternative",
  "Darkwave",
  "Metal",
  "Post-Punk",
  "Rock"
 ],
 "exp-3552": [
  "Classic Rock",
  "Hard Rock",
  "Rock"
 ],
 "exp-1575": [
  "Alternative Rock",
  "Classic Rock",
  "Hip-Hop",
  "Indie Rock",
  "Jazz"
 ],
 "exp-1676": [
  "Chillout",
  "Pop",
  "World"
 ],
 "exp-1815": [
  "80s",
  "90s",
  "Pop"
 ],
 "exp-2380": [
  "Cumbia",
  "Latin",
  "Salsa"
 ],
 "exp-1323": [
  "90s",
  "Pop",
  "Rock"
 ],
 "exp-614": [
  "Downtempo",
  "Chillout",
  "Deep House",
  "Electronic",
  "House"
 ],
 "exp-2540": [
  "Ambient",
  "Electronic",
  "Lounge",
  "World"
 ],
 "exp-2468": [
  "Dance",
  "Hits & Charts",
  "Pop"
 ],
 "exp-1901": [
  "Experimental",
  "Pop",
  "World",
  "Eclectic"
 ],
 "exp-4872": [
  "House",
  "Dance",
  "Instrumental",
  "Pop",
  "Electronic"
 ],
 "exp-7300": [
  "60s",
  "70s",
  "80s"
 ],
 "exp-5058": [
  "Disco",
  "Funk",
  "House",
  "Lounge",
  "World"
 ],
 "exp-3054": [
  "Alternative Rock",
  "Indie Rock",
  "Rock"
 ],
 "exp-4830": [
  "Dance",
  "Hits & Charts",
  "Pop"
 ],
 "exp-2357": [
  "80s",
  "90s",
  "Hits & Charts",
  "Oldies",
  "Pop"
 ],
 "exp-3554": [
  "Classic Rock",
  "Heavy Metal",
  "Metal",
  "Pop Rock",
  "Rock"
 ],
 "exp-2996": [
  "Dance",
  "Hits & Charts",
  "News & Talk",
  "Pop"
 ],
 "exp-2946": [
  "Smooth Jazz",
  "Downtempo",
  "Lounge",
  "Jazz"
 ],
 "exp-1481": [
  "Afrobeats",
  "Hip-Hop",
  "Rap",
  "Urban"
 ],
 "exp-3174": [
  "Christian",
  "Instrumental",
  "Worship",
  "Religious"
 ],
 "exp-4743": [
  "Adult Contemporary",
  "Pop",
  "Rock",
  "Hits & Charts"
 ],
 "exp-5103": [
  "Gospel",
  "News & Talk",
  "Hits & Charts",
  "Religious"
 ],
 "exp-3456": [
  "Adult Contemporary",
  "Pop",
  "News & Talk"
 ],
 "exp-2323": [
  "Chillout",
  "World",
  "Pop"
 ],
 "exp-2867": [
  "Comedy",
  "Disco",
  "Funk",
  "Hip-Hop",
  "House"
 ],
 "exp-1348": [
  "House",
  "Dance",
  "EDM",
  "Electronic"
 ],
 "exp-537": [
  "Dance",
  "Pop",
  "Electronic"
 ],
 "exp-3932": [
  "Ambient",
  "Chillout",
  "Electronic"
 ],
 "exp-1566": [
  "Dub",
  "Eclectic",
  "Electronic",
  "Funk",
  "Jazz"
 ],
 "exp-8640": [
  "Country",
  "Jazz",
  "Rock",
  "News & Talk"
 ],
 "exp-1289": [
  "2000s",
  "Hits & Charts",
  "Pop",
  "Pop Rock"
 ],
 "exp-4864": [
  "Cumbia",
  "Salsa",
  "Tropical",
  "Vallenato",
  "Latin"
 ],
 "exp-761": [
  "Ambient",
  "Chillout",
  "Lounge",
  "Electronic"
 ],
 "exp-1614": [
  "Pop",
  "Rock",
  "Eclectic"
 ],
 "exp-3936": [
  "Christian",
  "Dance",
  "EDM",
  "Religious"
 ],
 "exp-1574": [
  "Alternative",
  "Experimental",
  "Eclectic"
 ],
 "exp-2360": [
  "Alternative",
  "Pop Rock",
  "Rock"
 ],
 "exp-2802": [
  "House",
  "Dance",
  "Electronic",
  "Pop",
  "Techno"
 ],
 "exp-5100": [
  "Blues",
  "Deep House",
  "Pop",
  "Rock",
  "Eclectic"
 ],
 "exp-4324": [
  "90s",
  "Dance",
  "Electronic"
 ],
 "exp-3858": [
  "Disco",
  "Funk",
  "Soulful House"
 ],
 "exp-2388": [
  "2000s",
  "80s",
  "90s",
  "Dance",
  "House"
 ],
 "exp-4269": [
  "House",
  "Soulful House",
  "Electronic"
 ],
 "exp-1079": [
  "Heavy Metal",
  "Metal",
  "Rock"
 ],
 "exp-3395": [
  "House",
  "Chillout",
  "Deep House",
  "Jazz",
  "Electronic"
 ],
 "exp-3273": [
  "Dance",
  "House",
  "Pop",
  "Trance",
  "Electronic"
 ],
 "exp-3842": [
  "Alternative Rock",
  "Downtempo",
  "Electronic",
  "Jazz",
  "Pop Rock"
 ],
 "exp-5033": [
  "Folk",
  "Pop",
  "Relaxation",
  "Eclectic"
 ],
 "exp-4843": [
  "Christian",
  "News & Talk",
  "Religious"
 ],
 "exp-3157": [
  "House",
  "EDM",
  "Pop",
  "Urban",
  "Electronic"
 ],
 "exp-4887": [
  "Alternative",
  "Classic Rock",
  "Indie",
  "Rock"
 ],
 "exp-3210": [
  "Dance",
  "Lounge",
  "Pop"
 ],
 "exp-5005": [
  "House",
  "EDM",
  "Electronic",
  "Techno"
 ],
 "exp-2297": [
  "Pop",
  "Rock",
  "Hits & Charts"
 ],
 "exp-3236": [
  "Ambient",
  "Instrumental",
  "Electronic"
 ],
 "exp-3435": [
  "Alternative",
  "Punk",
  "Rock",
  "News & Talk"
 ],
 "exp-2630": [
  "Ambient",
  "Eclectic",
  "Electronic",
  "Indie",
  "Instrumental"
 ],
 "exp-3126": [
  "Soul",
  "70s"
 ],
 "exp-3081": [
  "Folk",
  "Pop",
  "Eclectic"
 ],
 "exp-4756": [
  "Hits & Charts",
  "Oldies",
  "Pop Rock",
  "Rock"
 ],
 "exp-4747": [
  "House",
  "Chillout",
  "Deep House",
  "Lounge",
  "Electronic"
 ],
 "exp-9013": [
  "Blues",
  "Jazz",
  "Metal",
  "Pop",
  "Rock"
 ],
 "exp-3227": [
  "News & Talk",
  "Pop",
  "Hits & Charts"
 ],
 "exp-2392": [
  "Alternative",
  "Ambient",
  "Downtempo",
  "Electronic"
 ],
 "exp-2295": [
  "Classical",
  "News & Talk"
 ],
 "exp-2261": [
  "News & Talk",
  "Pop"
 ],
 "exp-1716": [
  "Adult Contemporary",
  "Pop",
  "Hits & Charts"
 ],
 "exp-2518": [
  "Country",
  "Hip-Hop",
  "Indie",
  "Pop",
  "Eclectic"
 ],
 "exp-1697": [
  "Dance",
  "Hits & Charts",
  "Pop"
 ],
 "exp-3083": [
  "Hits & Charts",
  "Pop"
 ],
 "exp-5832": [
  "70s",
  "80s",
  "90s"
 ]
})


def choices(ids):
    return tuple(sorted({g for sid in ids for g in GENRES.get(sid, ())}, key=str.casefold))

GENRES.update({"exp-2623": ["House", "Deep House", "Drum & Bass", "Electronic", "Jungle", "Techno"], "exp-4818": ["Classic Rock", "60s", "70s", "80s", "90s", "Rock"], "exp-563": ["Swing", "1930s", "1940s", "50s", "Big Band", "Jazz"], "exp-3845": ["60s", "70s", "80s", "Oldies", "Spanish Pop", "Pop"], "exp-4851": ["50s", "60s", "Christmas", "Oldies", "Rock & Roll", "Rock"], "exp-3055": ["House", "Progressive", "Techno", "Trance", "Electronic"], "exp-236": ["Cumbia", "Latin", "Salsa", "Tropical", "Vallenato"], "exp-557": ["Ambient", "Chillout", "Lounge", "Soundtracks", "Electronic"], "exp-1002": ["House", "Dance", "EDM", "Electronic", "Hits & Charts"], "exp-1004": ["House", "Dance", "EDM", "Electronic", "Hits & Charts"], "exp-1254": ["Ambient", "Chillout", "Deep House", "Electronic", "Lounge"], "exp-855": ["Trance", "Chillout", "EDM", "Progressive", "Electronic"], "exp-1871": ["Alternative Rock", "Indie Rock", "Pop Rock", "Rock", "Soft Rock"], "exp-3016": ["2000s", "2010s", "90s", "Oldies", "Pop"], "exp-4265": ["Cumbia", "Hits & Charts", "Salsa", "Tropical", "Latin"], "exp-4354": ["Classic Rock", "60s", "70s", "80s", "Rock"], "exp-1938": ["House", "Dance", "Electronic", "Techno"], "exp-2299": ["Dance", "Deep House", "Drum & Bass", "Electronic"], "exp-2303": ["House", "Dance", "EDM", "Electronic"], "exp-4301": ["Christian", "Gospel", "Religious", "Worship"], "exp-4305": ["80s", "90s", "Hits & Charts", "Eclectic"], "exp-3403": ["Blues", "Classic Rock", "Hard Rock", "Heavy Metal"], "exp-235": ["Indie Rock", "Indie", "Singer-Songwriter", "Rock"], "exp-240": ["House", "Electro", "Techno", "Electronic"], "exp-990": ["70s", "80s", "Adult Contemporary", "Rock"], "exp-1044": ["House", "Dance", "Electronic", "Hits & Charts"], "exp-1349": ["Ballads", "Love Songs", "Soft Pop", "Pop"], "exp-1964": ["House", "Dance", "EDM", "Electronic"], "exp-2456": ["House", "Dance", "Party", "Electronic"], "exp-2997": ["Trance", "2000s", "Dance", "Electronic"], "exp-3262": ["Ambient", "Chillout", "Lounge", "Electronic"], "exp-3263": ["Ambient", "Chillout", "Lounge", "Electronic"], "exp-3264": ["Ambient", "Chillout", "Lounge", "Electronic"], "exp-4357": ["Christian", "Gospel", "Worship", "Religious"], "exp-312": ["Swing", "Big Band", "Jazz", "Smooth Jazz"], "exp-313": ["Ambient", "Chillout", "Downtempo", "Electronic"], "exp-644": ["House", "Dance", "Electronic", "Techno"], "exp-678": ["70s", "80s", "Soft Rock", "Rock"], "exp-767": ["2000s", "Dance", "Oldies", "Electronic"], "exp-1071": ["2000s", "2010s", "90s", "Pop"], "exp-1121": ["House", "Dance", "Trance", "Electronic"], "exp-1407": ["Indie Rock", "Indie", "Metal", "Rock"], "exp-2348": ["Ambient", "Chillout", "Lo-Fi", "Electronic"], "exp-2956": ["Christian", "Gospel", "Worship", "Religious"], "exp-2976": ["Christian", "Gospel", "Worship", "Religious"], "exp-3085": ["House", "EDM", "Electronic", "Techno"], "exp-3921": ["Christian", "Gospel", "Worship", "Religious"], "exp-4799": ["Christian", "Gospel", "Worship", "Religious"], "exp-4831": ["2000s", "2010s", "Hits & Charts", "Pop"], "exp-4852": ["Christmas", "Instrumental", "Jazz", "Lounge"], "exp-547": ["Chillout", "Lounge", "Electronic"], "exp-2334": ["Dance", "EDM", "Electronic"], "exp-2536": ["Heavy Metal", "Metal", "Rock"], "exp-2635": ["90s", "Dance", "Electronic"], "exp-3051": ["Classic Rock", "Pop Rock", "Rock"], "exp-3269": ["Afrobeats", "Amapiano", "Reggae"], "exp-4312": ["Indie Rock", "Indie", "Rock"], "exp-4874": ["Funk", "Disco", "Soul"], "exp-192": ["Alternative Rock", "90s", "Rock"], "exp-194": ["Christian", "Gospel", "Religious"], "exp-571": ["Dance", "Deep House", "Electronic"], "exp-618": ["Chillout", "Psychedelic", "Electronic"], "exp-1326": ["Techno", "Dance", "Electronic"], "exp-1418": ["Adult Contemporary", "Hits & Charts", "Pop"], "exp-1457": ["Dance", "Hits & Charts", "Electronic"], "exp-1484": ["Hip-Hop", "Rap", "Urban"], "exp-1568": ["Deep House", "Lounge", "Electronic"], "exp-1674": ["Chillout", "Lo-Fi", "Electronic"], "exp-1782": ["Funk", "70s", "80s"], "exp-2369": ["Christmas", "Disco", "Pop"], "exp-2373": ["Dance", "Electro", "Electronic"], "exp-2427": ["Indie Rock", "Indie", "Rock"], "exp-2453": ["House", "Deep House", "Electronic"], "exp-2502": ["House", "Electronic", "Progressive"], "exp-2544": ["House", "EDM", "Electronic"], "exp-2597": ["Heavy Metal", "Metal", "Rock"], "exp-2652": ["Adult Contemporary", "Chillout", "Electronic"], "exp-2968": ["Dance", "K-Pop", "Electronic"], "exp-3445": ["Punk", "Post-Punk", "Rock"], "exp-4347": ["Dance", "Electronic", "Hits & Charts"], "exp-4730": ["Indie Rock", "Indie", "Rock"], "exp-4751": ["80s", "90s", "Pop"], "exp-4782": ["Chillout", "Lo-Fi", "Electronic"], "exp-4875": ["House", "Dance", "Electronic"], "exp-5060": ["House", "Deep House", "Electronic"], "exp-587": ["Indie Rock", "Indie", "Rock"], "exp-708": ["Heavy Metal", "Metal", "Rock"], "exp-4940": ["2000s", "90s", "Pop"], "exp-147": ["Christian", "Christmas", "Religious"], "exp-309": ["Chillout", "Lounge", "Electronic"], "exp-546": ["Chillout", "Lounge", "Electronic"], "exp-565": ["Swing", "Big Band", "Jazz"], "exp-569": ["Hard Rock", "Garage Rock", "Rock"], "exp-578": ["Adult Contemporary", "Oldies", "Pop"], "exp-675": ["90s", "Grunge", "Rock"], "exp-768": ["2010s", "Hits & Charts", "Pop"], "exp-816": ["Indie Rock", "Indie", "Rock"], "exp-942": ["Hits & Charts", "Pop", "Urban"], "exp-1040": ["Heavy Metal", "Metal", "Rock"], "exp-1118": ["Hip-Hop", "Rap", "Urban"], "exp-1296": ["Smooth Jazz", "Adult Contemporary", "Jazz"], "exp-1304": ["House", "Deep House", "Electronic"], "exp-1314": ["2000s", "Pop", "Hits & Charts"], "exp-1379": ["Swing", "Oldies", "Jazz"], "exp-1422": ["Hits & Charts", "Oldies", "Pop"], "exp-1423": ["Adult Contemporary", "News & Talk", "Oldies"], "exp-1424": ["Adult Contemporary", "Hits & Charts", "Pop"], "exp-1463": ["Hits & Charts", "News & Talk", "Oldies"], "exp-1473": ["Hits & Charts", "Oldies", "Pop"], "exp-2138": ["Salsa", "Vallenato", "Latin"], "exp-2321": ["Ambient", "Experimental", "Electronic"], "exp-2329": ["Electronic", "Industrial", "Synthwave"], "exp-2349": ["Dance", "Disco", "Electronic"], "exp-2352": ["Techno", "Electronic", "Industrial"], "exp-2354": ["House", "Electronic", "Techno"], "exp-2361": ["Smooth Jazz", "Jazz", "Lounge"], "exp-2486": ["Drum & Bass", "Jungle", "Electronic"], "exp-2504": ["Techno", "Progressive", "Electronic"], "exp-2622": ["Christian", "Gospel", "Religious"], "exp-2689": ["Christian", "Gospel", "Religious"], "exp-2690": ["Christian", "Gospel", "Religious"], "exp-2691": ["Christian", "Gospel", "Religious"], "exp-2692": ["Christian", "Gospel", "Religious"], "exp-2693": ["Christian", "Gospel", "Religious"], "exp-2694": ["Christian", "Gospel", "Religious"], "exp-2695": ["Christian", "Gospel", "Religious"], "exp-2698": ["Christian", "Gospel", "Religious"], "exp-2700": ["Christian", "Gospel", "Religious"], "exp-2701": ["Christian", "Gospel", "Religious"], "exp-2702": ["Christian", "Gospel", "Religious"], "exp-2703": ["Christian", "Gospel", "Religious"], "exp-2704": ["Christian", "Gospel", "Religious"], "exp-2705": ["Christian", "Gospel", "Religious"], "exp-2706": ["Christian", "Gospel", "Religious"], "exp-2707": ["Christian", "Gospel", "Religious"], "exp-2708": ["Christian", "Gospel", "Religious"], "exp-2710": ["Christian", "Gospel", "Religious"], "exp-2711": ["Christian", "Gospel", "Religious"], "exp-2713": ["Christian", "Gospel", "Religious"], "exp-2714": ["Christian", "Gospel", "Religious"], "exp-2715": ["Christian", "Gospel", "Religious"], "exp-2716": ["Christian", "Gospel", "Religious"], "exp-2717": ["Christian", "Gospel", "Religious"], "exp-2718": ["Christian", "Gospel", "Religious"], "exp-2719": ["Christian", "Gospel", "Religious"], "exp-2720": ["Christian", "Gospel", "Religious"], "exp-2723": ["Christian", "Gospel", "Religious"], "exp-2724": ["Christian", "Gospel", "Religious"], "exp-2726": ["Christian", "Gospel", "Religious"], "exp-2727": ["Christian", "Gospel", "Religious"], "exp-2728": ["Christian", "Gospel", "Religious"], "exp-2729": ["Christian", "Gospel", "Religious"], "exp-2730": ["Christian", "Gospel", "Religious"], "exp-2731": ["Christian", "Gospel", "Religious"], "exp-2732": ["Christian", "Gospel", "Religious"], "exp-2733": ["Christian", "Gospel", "Religious"], "exp-2734": ["Christian", "Gospel", "Religious"], "exp-2735": ["Christian", "Gospel", "Religious"], "exp-2736": ["Christian", "Gospel", "Religious"], "exp-2737": ["Christian", "Gospel", "Religious"], "exp-2738": ["Christian", "Gospel", "Religious"], "exp-2739": ["Christian", "Gospel", "Religious"], "exp-2740": ["Christian", "Gospel", "Religious"], "exp-2741": ["Christian", "Gospel", "Religious"], "exp-2742": ["Christian", "Gospel", "Religious"], "exp-2743": ["Christian", "Gospel", "Religious"], "exp-2744": ["Christian", "Gospel", "Religious"], "exp-2745": ["Christian", "Gospel", "Religious"], "exp-2746": ["Christian", "Gospel", "Religious"], "exp-2747": ["Christian", "Gospel", "Religious"], "exp-2748": ["Christian", "Gospel", "Religious"], "exp-2749": ["Christian", "Gospel", "Religious"], "exp-2750": ["Christian", "Gospel", "Religious"], "exp-2751": ["Christian", "Gospel", "Religious"], "exp-2752": ["Christian", "Gospel", "Religious"], "exp-2753": ["Christian", "Gospel", "Religious"], "exp-2754": ["Christian", "Gospel", "Religious"], "exp-2755": ["Christian", "Gospel", "Religious"], "exp-2756": ["Christian", "Gospel", "Religious"], "exp-2757": ["Christian", "Gospel", "Religious"], "exp-2759": ["Christian", "Gospel", "Religious"], "exp-2760": ["Christian", "Gospel", "Religious"], "exp-2761": ["Christian", "Gospel", "Religious"], "exp-2762": ["Christian", "Gospel", "Religious"], "exp-2763": ["Christian", "Gospel", "Religious"], "exp-2764": ["Christian", "Gospel", "Religious"], "exp-2765": ["Christian", "Gospel", "Religious"], "exp-2766": ["Christian", "Gospel", "Religious"], "exp-2767": ["Christian", "Gospel", "Religious"], "exp-2768": ["Christian", "Gospel", "Religious"], "exp-2769": ["Christian", "Gospel", "Religious"], "exp-2770": ["Christian", "Gospel", "Religious"], "exp-2771": ["Christian", "Gospel", "Religious"], "exp-2772": ["Christian", "Gospel", "Religious"], "exp-2773": ["Christian", "Gospel", "Religious"], "exp-2774": ["Christian", "Gospel", "Religious"], "exp-2775": ["Christian", "Gospel", "Religious"], "exp-2776": ["Christian", "Gospel", "Religious"], "exp-2777": ["Christian", "Gospel", "Religious"], "exp-2778": ["Christian", "Gospel", "Religious"], "exp-2779": ["Christian", "Gospel", "Religious"], "exp-2780": ["Christian", "Gospel", "Religious"], "exp-2781": ["Christian", "Gospel", "Religious"], "exp-2782": ["Christian", "Gospel", "Religious"], "exp-2784": ["Christian", "Gospel", "Religious"], "exp-2785": ["Christian", "Gospel", "Religious"], "exp-2786": ["Christian", "Gospel", "Religious"], "exp-2787": ["Christian", "Gospel", "Religious"], "exp-2788": ["Christian", "Gospel", "Religious"], "exp-2789": ["Christian", "Gospel", "Religious"], "exp-2790": ["Christian", "Gospel", "Religious"], "exp-2791": ["Christian", "Gospel", "Religious"], "exp-2923": ["Indie Rock", "Indie", "Rock"], "exp-2936": ["Dance", "Dubstep", "Electronic"], "exp-2942": ["House", "Dance", "Electronic"], "exp-2943": ["House", "Lounge", "Electronic"], "exp-2966": ["House", "Dance", "Electronic"], "exp-2985": ["Christian", "Gospel", "Religious"], "exp-3090": ["80s", "Synthwave", "Rock"], "exp-3099": ["Hits & Charts", "Oldies", "Rock"], "exp-3237": ["Chillhop", "Instrumental", "News & Talk"], "exp-3240": ["Instrumental", "Lo-Fi", "News & Talk"], "exp-3449": ["Indie Rock", "Indie", "Rock"], "exp-3530": ["Ambient", "Chillout", "Electronic"], "exp-4495": ["Heavy Metal", "Metal", "Rock"], "exp-4729": ["Alternative", "Eclectic", "Freeform"], "exp-4822": ["Alternative Rock", "Indie Rock", "Rock"], "exp-4845": ["Christian", "Gospel", "Religious"], "exp-1025": ["Greek Pop", "Pop"], "exp-1350": ["Alternative", "Eclectic"], "exp-1741": ["Pop", "Hits & Charts"], "exp-1742": ["EDM", "Electronic"], "exp-1780": ["Classic Rock", "Rock"], "exp-1824": ["Greek Pop", "Pop"], "exp-1856": ["Christian", "Religious"], "exp-1890": ["Dance", "Electronic"], "exp-1891": ["Dance", "Electronic"], "exp-1965": ["Alternative", "Eclectic"], "exp-2397": ["Dance", "Electronic"], "exp-2413": ["Hip-Hop", "Rap"], "exp-2607": ["Alternative", "Eclectic"], "exp-2634": ["Dance", "Electronic"], "exp-2995": ["Hits & Charts", "Pop"], "exp-3049": ["Soft Pop", "Pop"], "exp-3059": ["Alternative", "Eclectic"], "exp-3908": ["Freeform", "Eclectic"], "exp-3934": ["Techno", "Electronic"], "exp-4785": ["Ambient", "Electronic"], "exp-538": ["Oldies", "Pop"], "exp-870": ["Hits & Charts", "Pop"], "exp-1023": ["Greek Pop", "Pop"], "exp-1412": ["Alternative", "Eclectic"], "exp-1949": ["Pop", "Hits & Charts"], "exp-2438": ["Alternative Rock", "Rock"], "exp-2505": ["Electronic", "Psychedelic"], "exp-3855": ["Classic Rock", "Rock"], "exp-3915": ["Christian", "Religious"], "exp-3939": ["Alternative", "Eclectic"], "exp-4771": ["Alternative", "Eclectic"], "exp-4844": ["90s", "Pop"], "exp-637": ["Alternative Rock", "Rock"], "exp-222": ["Gospel", "Religious"], "exp-233": ["Downtempo", "Electronic"], "exp-234": ["Christmas", "Rock"], "exp-239": ["Salsa", "Latin"], "exp-254": ["Classic Rock", "Rock"], "exp-397": ["Oldies", "Reggae"], "exp-509": ["Hip-Hop", "Rap"], "exp-573": ["Classic Rock", "Rock"], "exp-654": ["Salsa", "Latin"], "exp-759": ["Classic Rock", "Rock"], "exp-1285": ["Dance", "Electronic"], "exp-1347": ["Classic Rock", "Rock"], "exp-1363": ["Electro", "Eclectic"], "exp-1388": ["Deep House", "Electronic"], "exp-1426": ["Classic Rock", "Rock"], "exp-1597": ["Hip-Hop", "Rap"], "exp-1598": ["Dance", "Electronic"], "exp-1685": ["Christian", "Religious"], "exp-1748": ["Christian", "Religious"], "exp-1771": ["Hip-Hop", "Rap"], "exp-1897": ["Adult Contemporary", "News & Talk"], "exp-2022": ["Christian", "Religious"], "exp-2040": ["Hits & Charts", "Pop"], "exp-2134": ["Dance", "Electronic"], "exp-2344": ["Comedy", "News & Talk"], "exp-2345": ["Gospel", "Religious"], "exp-2368": ["Dance", "Electronic"], "exp-2422": ["Ambient", "Electronic"], "exp-2435": ["Hits & Charts", "Pop"], "exp-2451": ["Blues", "Soul"], "exp-2455": ["Americana", "Country"], "exp-2458": ["Classic Rock", "Rock"], "exp-2459": ["Ambient", "Electronic"], "exp-2462": ["Smooth Jazz", "Jazz"], "exp-2463": ["Smooth Jazz", "Jazz"], "exp-2501": ["Electronic", "Psychedelic"], "exp-2519": ["Dance", "Electronic"], "exp-2545": ["Trance", "Electronic"], "exp-2548": ["Cumbia", "Latin"], "exp-2549": ["Latin", "Urban"], "exp-2585": ["Salsa", "Latin"], "exp-2587": ["Folk", "Acoustic"], "exp-2589": ["Blues", "Soul"], "exp-2590": ["Classical", "Instrumental"], "exp-2592": ["EDM", "Electronic"], "exp-2593": ["Hip-Hop", "Rap"], "exp-2595": ["Jazz", "Smooth Jazz"], "exp-2600": ["Alternative Rock", "Rock"], "exp-2606": ["Pop", "Hits & Charts"], "exp-2631": ["Christmas", "Pop"], "exp-2914": ["EDM", "Electronic"], "exp-2941": ["Bossa Nova", "Jazz"], "exp-2975": ["Dance", "Electronic"], "exp-3004": ["Hip-Hop", "Rap"], "exp-3026": ["Dance", "Electronic"], "exp-3067": ["House", "Electronic"], "exp-3094": ["Experimental", "Electronic"], "exp-3198": ["Hip-Hop", "Rap"], "exp-3215": ["Dance", "Electronic"], "exp-3271": ["Hits & Charts", "Rock"], "exp-3291": ["Hip-Hop", "Rap"], "exp-3386": ["German Pop", "Pop"], "exp-3415": ["Christian", "Religious"], "exp-3462": ["Gospel", "Religious"], "exp-3474": ["Party", "Pop"], "exp-3570": ["Drum & Bass", "Electronic"], "exp-3571": ["Dance", "Electronic"], "exp-3572": ["House", "Electronic"], "exp-3573": ["Trance", "Electronic"], "exp-3860": ["Hip-Hop", "Rap"], "exp-4270": ["Hits & Charts", "Pop"], "exp-4286": ["Dance", "Electronic"], "exp-4331": ["Alternative", "Eclectic"], "exp-4722": ["Christian", "Religious"], "exp-4727": ["Christian", "Religious"], "exp-4885": ["Hits & Charts", "Pop"], "exp-5030": ["Oldies", "Rock"], "exp-5047": ["Soul", "R&B"], "exp-5074": ["Pop", "Hits & Charts"], "exp-5097": ["Religious", "Worship"], "exp-1921": ["Dance", "Electronic"], "exp-710": ["Funk", "Soul"], "exp-928": ["Pop", "Urban"], "exp-2437": ["Pop", "Pop Rock"], "exp-1831": ["Classic Rock", "Rock"], "exp-69": ["Classic Rock", "Rock"], "exp-197": ["Christian", "Religious"], "exp-206": ["Sertanejo", "Latin"], "exp-310": ["80s", "Pop"], "exp-315": ["Motown", "Rock"], "exp-337": ["Hits & Charts", "Pop"], "exp-514": ["Hits & Charts", "Pop"], "exp-541": ["Classic Rock", "Rock"], "exp-558": ["Christian", "Religious"], "exp-576": ["Christian", "Religious"], "exp-590": ["Christian", "Religious"], "exp-611": ["Heavy Metal", "Rock"], "exp-676": ["Hits & Charts", "Pop"], "exp-718": ["Christian", "Religious"], "exp-719": ["Christian", "Religious"], "exp-721": ["Christian", "Religious"], "exp-769": ["Hits & Charts", "Pop"], "exp-772": ["Spoken Word", "News & Talk"], "exp-822": ["Soft Rock", "Rock"], "exp-866": ["Dance", "Electronic"], "exp-869": ["Eclectic", "Freeform"], "exp-872": ["Christian", "Religious"], "exp-884": ["Adult Contemporary", "Pop"], "exp-896": ["Christian", "Religious"], "exp-902": ["Hits & Charts", "Pop"], "exp-933": ["Chillout", "Electronic"], "exp-934": ["Classic Rock", "Rock"], "exp-1005": ["Alternative Rock", "Rock"], "exp-1041": ["Pop Rock", "Rock"], "exp-1054": ["Punk", "Rock"], "exp-1148": ["Smooth Jazz", "Jazz"], "exp-1200": ["Christian", "Religious"], "exp-1207": ["Alternative Rock", "Rock"], "exp-1257": ["Hip-Hop", "Rap"], "exp-1292": ["Christian", "Religious"], "exp-1300": ["70s", "Rock"], "exp-1305": ["Funk", "70s"], "exp-1306": ["Hip-Hop", "Rap"], "exp-1325": ["Podcast", "News & Talk"], "exp-1357": ["News & Talk", "Urban"], "exp-1369": ["Christian", "Religious"], "exp-1403": ["Hits & Charts", "Pop"], "exp-1417": ["Adult Contemporary", "Pop"], "exp-1447": ["Christian", "Religious"], "exp-1462": ["Oldies", "Rock"], "exp-1464": ["Hits & Charts", "Pop"], "exp-1467": ["Classic Rock", "Rock"], "exp-1470": ["Christian", "Religious"], "exp-1482": ["2000s", "90s"], "exp-1483": ["Hip-Hop", "Urban"], "exp-1580": ["Hits & Charts", "Pop"], "exp-1587": ["Alternative", "Eclectic"], "exp-1590": ["Dance", "Electronic"], "exp-1591": ["Dance", "Electronic"], "exp-1593": ["Techno", "Electronic"], "exp-1594": ["Dance", "Electronic"], "exp-1595": ["Pop Rock", "Rock"], "exp-1650": ["Hits & Charts", "Pop"], "exp-1679": ["House", "Electronic"], "exp-1682": ["Chillout", "Electronic"], "exp-1724": ["Adult Contemporary", "Pop"], "exp-1726": ["Soul", "Motown"], "exp-1733": ["Hip-Hop", "R&B"], "exp-1737": ["Chillout", "Electronic"], "exp-1738": ["Hip-Hop", "Rap"], "exp-1739": ["Trance", "Electronic"], "exp-1744": ["Oldies", "Pop"], "exp-1745": ["Ambient", "Electronic"], "exp-1746": ["Greek Pop", "Pop"], "exp-1752": ["Dance", "Electronic"], "exp-1768": ["Chillout", "Pop"], "exp-1823": ["Greek Pop", "Pop"], "exp-1827": ["Greek Pop", "Pop"], "exp-1868": ["Alternative", "Eclectic"], "exp-1889": ["Dance", "Electronic"], "exp-1892": ["Dance", "Electronic"], "exp-1904": ["Acoustic", "Rock"], "exp-1906": ["Hard Rock", "Rock"], "exp-1911": ["60s", "Rock"], "exp-1912": ["70s", "Rock"], "exp-1913": ["80s", "Rock"], "exp-1914": ["90s", "Rock"], "exp-1923": ["Christian", "Religious"], "exp-1953": ["Christian", "Religious"], "exp-1956": ["News & Talk", "Hits & Charts"], "exp-1971": ["Christian", "Religious"], "exp-1972": ["Christian", "Religious"], "exp-2018": ["Pop", "Hits & Charts"], "exp-2133": ["Techno", "Electronic"], "exp-2136": ["Salsa", "Latin"], "exp-2275": ["Podcast", "News & Talk"], "exp-2276": ["Podcast", "News & Talk"], "exp-2277": ["Podcast", "News & Talk"], "exp-2278": ["Podcast", "News & Talk"], "exp-2315": ["Christian", "Religious"], "exp-2353": ["Pop", "Synthpop"], "exp-2377": ["Hip-Hop", "Rap"], "exp-2400": ["Schlager", "Volksmusik"], "exp-2408": ["Christian", "Religious"], "exp-2429": ["Funk", "Soul"], "exp-2471": ["Sertanejo", "Latin"], "exp-2514": ["Gospel", "Religious"], "exp-2525": ["Christian", "Religious"], "exp-2550": ["Hits & Charts", "Pop"], "exp-2605": ["Gospel", "Religious"], "exp-2613": ["2000s", "Electronic"], "exp-2617": ["Hits & Charts", "Pop"], "exp-2621": ["Gospel", "Religious"], "exp-2653": ["Cumbia", "Latin"], "exp-2657": ["Christian", "Religious"], "exp-2658": ["Christian", "Religious"], "exp-2659": ["Christian", "Religious"], "exp-2696": ["Christian", "Religious"], "exp-2697": ["Christian", "Religious"], "exp-2699": ["Christian", "Religious"], "exp-2709": ["Christian", "Religious"], "exp-2758": ["Christian", "Religious"], "exp-2783": ["Christian", "Religious"], "exp-2806": ["Christian", "Religious"], "exp-2818": ["Pop", "Hits & Charts"], "exp-2823": ["Alternative", "Eclectic"], "exp-2827": ["Acoustic", "Religious"], "exp-2829": ["Christian", "Religious"], "exp-2830": ["Instrumental", "Religious"], "exp-2831": ["Christian", "Religious"], "exp-2833": ["Gospel", "Religious"], "exp-2917": ["Christian", "Religious"], "exp-2924": ["Alternative", "Eclectic"], "exp-2926": ["Salsa", "Latin"], "exp-2929": ["Latin", "Urban"], "exp-2934": ["Oldies", "Religious"], "exp-2935": ["Christian", "Religious"], "exp-2952": ["Islamic", "Religious"], "exp-2955": ["Pop Rock", "Rock"], "exp-2964": ["Dance", "Electronic"], "exp-2988": ["Trance", "Electronic"], "exp-3047": ["Smooth Jazz", "Jazz"], "exp-3095": ["Alternative Rock", "Rock"], "exp-3120": ["Soul", "R&B"], "exp-3163": ["Christmas", "Classical"], "exp-3165": ["Hits & Charts", "Pop"], "exp-3208": ["Techno", "Electronic"], "exp-3223": ["Deep House", "Electronic"], "exp-3239": ["Instrumental", "News & Talk"], "exp-3275": ["Latin", "Urban"], "exp-3279": ["Christian", "Religious"], "exp-3284": ["Afrobeats", "Reggae"], "exp-3288": ["Hip-Hop", "Rap"], "exp-3290": ["EDM", "Electronic"], "exp-3303": ["Salsa", "Latin"], "exp-3394": ["Christian", "Religious"], "exp-3412": ["Classic Rock", "Rock"], "exp-3413": ["Classical", "Rock"], "exp-3441": ["Classic Rock", "Rock"], "exp-3521": ["Christian", "Religious"], "exp-3522": ["Christian", "Religious"], "exp-3523": ["Christian", "Religious"], "exp-3524": ["Christian", "Religious"], "exp-3525": ["Christian", "Religious"], "exp-3526": ["Christian", "Religious"], "exp-3527": ["Christian", "Religious"], "exp-3529": ["Trance", "Electronic"], "exp-3907": ["Hits & Charts", "Pop"], "exp-3909": ["Smooth Jazz", "Jazz"], "exp-3928": ["Dance", "Electronic"], "exp-4279": ["Christian", "Religious"], "exp-4314": ["Christian", "Religious"], "exp-4316": ["Christian", "Religious"], "exp-4325": ["Dance", "Electronic"], "exp-4330": ["Chillout", "Electronic"], "exp-4340": ["Alternative", "Eclectic"], "exp-4374": ["Hits & Charts", "Pop"], "exp-4494": ["Hip-Hop", "Pop"], "exp-4498": ["Party", "Pop"], "exp-4501": ["Bossa Nova", "Jazz"], "exp-4718": ["Ambient", "Electronic"], "exp-4723": ["Experimental", "News & Talk"], "exp-4724": ["Christian", "Religious"], "exp-4726": ["Islamic", "Religious"], "exp-4736": ["Ambient", "Electronic"], "exp-4744": ["Classical", "Instrumental"], "exp-4746": ["Hits & Charts", "Pop"], "exp-4772": ["Christian", "Religious"], "exp-4773": ["Christian", "Religious"], "exp-4774": ["Christian", "Religious"], "exp-4775": ["Christian", "Religious"], "exp-4794": ["Islamic", "Religious"], "exp-4798": ["Islamic", "Religious"], "exp-4855": ["1940s", "Sports"], "exp-4868": ["Islamic", "Religious"], "exp-4876": ["Dub Techno", "Electronic"], "exp-4910": ["Salsa", "Latin"], "exp-4925": ["Gospel", "Religious"], "exp-4934": ["Christian", "Religious"], "exp-4967": ["Christian", "Religious"], "exp-4977": ["Freeform", "Eclectic"], "exp-5004": ["Jazz", "Lounge"], "exp-5061": ["Christian", "Religious"], "exp-5089": ["80s", "Pop"], "exp-7955": ["70s", "80s", "90s", "Disco", "Disco Polo"], "exp-10565": ["50s", "60s", "70s", "80s", "Oldies"], "exp-9021": ["2000s", "80s", "90s", "Hits & Charts"], "exp-9797": ["80s", "90s", "Hits & Charts", "Oldies"], "exp-6107": ["70s", "80s", "90s", "Oldies"], "exp-6483": ["70s", "80s", "Disco", "Oldies"], "exp-6551": ["60s", "70s", "80s", "Oldies"], "exp-8474": ["60s", "70s", "80s", "90s"], "exp-5467": ["2000s", "80s", "90s", "Oldies"], "exp-6281": ["60s", "70s", "80s", "90s"], "exp-6330": ["2000s", "80s", "90s", "Adult Contemporary"], "exp-8829": ["Electro", "Electronic", "House", "Techno"], "exp-10559": ["50s", "60s", "Christmas", "Oldies"], "exp-10606": ["60s", "70s", "80s", "Oldies"], "exp-10930": ["70s", "80s", "Oldies", "Schlager"], "exp-6601": ["70s", "80s", "90s"], "exp-8968": ["2000s", "80s", "90s"], "exp-6470": ["80s", "Disco", "Synthpop"], "exp-5735": ["Darkwave", "EBM", "Synthpop"], "exp-6605": ["2000s", "90s", "Adult Contemporary"], "exp-7454": ["60s", "70s", "80s"], "exp-7803": ["Chillout", "Instrumental", "Lo-Fi"], "exp-7686": ["60s", "70s", "Oldies"], "exp-5721": ["1940s", "50s", "Comedy"], "exp-5898": ["70s", "80s", "Oldies"], "exp-5966": ["Oldies", "Schlager", "Volksmusik"], "exp-5968": ["Oldies", "Schlager", "Volksmusik"], "exp-5969": ["Oldies", "Schlager", "Volksmusik"], "exp-7451": ["2000s", "80s", "90s"], "exp-10451": ["50s", "60s", "Rock & Roll"], "exp-10535": ["Chillout", "Lo-Fi", "Lounge"], "exp-10558": ["60s", "70s", "Oldies"], "exp-10570": ["60s", "70s", "80s"], "exp-10574": ["70s", "80s", "Christmas"], "exp-10608": ["1930s", "1940s", "Christmas"], "exp-5594": ["Chillout", "Drum & Bass"], "exp-5688": ["80s", "90s"], "exp-5714": ["Chillout", "Hits & Charts"], "exp-9721": ["80s", "90s"], "exp-9228": ["Adult Contemporary", "Oldies"], "exp-5528": ["80s", "90s"], "exp-5933": ["70s", "80s"], "exp-7250": ["Oldies", "Schlager"], "exp-7958": ["Adult Contemporary", "Hits & Charts"], "exp-8132": ["80s", "Oldies"], "exp-5424": ["Ballads", "Hits & Charts"], "exp-5716": ["1940s", "60s"], "exp-5768": ["80s", "90s"], "exp-5845": ["80s", "90s"], "exp-5967": ["Oldies", "Volksmusik"], "exp-5996": ["80s", "Oldies"], "exp-6251": ["80s", "Oldies"], "exp-6417": ["Adult Contemporary", "Oldies"], "exp-6433": ["80s", "90s"], "exp-6554": ["Adult Contemporary", "Oldies"], "exp-6614": ["Afrobeats", "Amapiano"], "exp-7068": ["2010s", "Adult Contemporary"], "exp-7069": ["Adult Contemporary", "Love Songs"], "exp-7744": ["Drum & Bass", "Jungle"], "exp-7809": ["Afrobeats", "Amapiano"], "exp-8294": ["80s", "90s"], "exp-8398": ["80s", "90s"], "exp-8841": ["60s", "Oldies"], "exp-9006": ["80s", "Disco"], "exp-10544": ["80s", "Oldies"], "exp-10567": ["80s", "Oldies"], "exp-10569": ["Classical", "Comedy"], "exp-10573": ["80s", "90s"], "exp-10575": ["Classical", "Comedy"], "exp-10580": ["Classical", "Comedy"], "exp-10583": ["70s", "80s"], "exp-10586": ["1930s", "Oldies"], "exp-10588": ["Christmas", "Oldies"], "exp-10590": ["Classical", "Comedy"], "exp-10591": ["1930s", "1940s"], "exp-10592": ["1930s", "1940s"], "exp-10593": ["Classical", "Comedy"], "exp-10598": ["80s", "90s"], "exp-10601": ["60s", "70s"], "exp-10607": ["Classical", "Comedy"], "exp-2884": ["2000s", "70s", "80s", "90s", "Oldies", "Pop"], "exp-1455": ["House", "Dance", "Electronic"], "exp-1959": ["Classic Rock", "Hard Rock", "Rock"], "exp-2712": ["Christian", "Gospel", "Religious"], "exp-2932": ["90s", "Dance", "Electronic"], "exp-880": ["Christian", "Religious"], "exp-2928": ["Christian", "Religious"], "exp-2673": ["Pop", "Hits & Charts"], "exp-209": ["Gospel", "Religious"], "exp-512": ["Soft Rock", "Rock"], "exp-877": ["Christian", "Religious"], "exp-878": ["Christian", "Religious"], "exp-879": ["Christian", "Religious"], "exp-913": ["Dance", "Electronic"], "exp-1052": ["Love Songs", "Pop"], "exp-1310": ["Chillout", "Electronic"], "exp-1469": ["Classical", "Pop"], "exp-1816": ["Greek Pop", "Pop"], "exp-2530": ["Dance", "Electronic"], "exp-3452": ["Classic Rock", "Rock"], "exp-4796": ["Christian", "Religious"], "exp-8548": ["2000s", "60s", "70s", "80s", "90s"], "exp-5842": ["2000s", "80s", "90s"], "exp-6986": ["New Wave", "Synthwave"], "exp-1343": ["60s", "70s", "80s", "Alternative Rock", "Blues", "Classic Rock", "Hits & Charts", "Pop Rock", "Rock", "Soft Rock"], "exp-2467": ["80s", "Adult Contemporary", "Disco", "Funk", "New Wave", "Oldies", "Pop", "Rock", "Soundtracks", "Eclectic"], "exp-316": ["Funk", "70s", "80s", "Disco", "Motown", "Oldies", "P-Funk", "R&B", "Rare Groove", "Soul"], "exp-2620": ["80s", "Dance", "Disco", "Funk", "Lounge", "Pop", "Rock", "Soul", "Eclectic"], "exp-3404": ["Country", "Electronic", "Funk", "Hip-Hop", "House", "Jazz", "R&B", "Rock", "Eclectic"], "exp-3173": ["Classic Rock", "Electronic", "Hip-Hop", "Indie", "Jazz", "R&B", "Rock", "Soul", "Eclectic"], "exp-2287": ["Dance", "Drum & Bass", "Eclectic", "Electronic", "Hip-Hop", "House", "Rap", "Techno"], "exp-1011": ["House", "Chillout", "Deep House", "Disco", "Funk", "Progressive", "Soul", "Electronic"], "exp-2363": ["Alternative", "Dub", "Electronic", "Rap", "Reggae", "Rock", "Trip-Hop", "Eclectic"], "exp-2608": ["70s", "80s", "90s", "Dance", "House", "News & Talk", "Hits & Charts", "Pop"], "exp-2906": ["Disco", "Funk", "Jazz", "Latin", "Reggae", "Soul", "World", "Eclectic"], "exp-903": ["80s", "90s", "Adult Contemporary", "Pop", "Pop Rock", "Rock", "Hits & Charts"], "exp-922": ["Ambient", "Chillhop", "Electronic", "Instrumental", "Jazz", "Lo-Fi", "Synthwave"], "exp-2660": ["Ambient", "Downtempo", "Electronic", "Hip-Hop", "Latin", "Pop", "Eclectic"], "exp-3846": ["2000s", "80s", "90s", "Hits & Charts", "Pop", "Rock", "Spanish Pop"], "exp-188": ["Blues", "Country", "Folk", "Metal", "News & Talk", "Rock", "Eclectic"], "exp-1955": ["Country", "Dance", "Electro", "House", "Rock", "Trance", "Electronic"], "exp-2801": ["Bossa Nova", "Chillout", "Dance", "Deep House", "Lo-Fi", "Pop", "Eclectic"], "exp-3153": ["House", "Dance", "EDM", "Hip-Hop", "R&B", "Hits & Charts", "Electronic"], "exp-3145": ["70s", "80s", "90s", "2000s", "Country", "Hits & Charts", "News & Talk"], "exp-1700": ["Dance", "Electronic", "Experimental", "House", "Techno", "World"], "exp-2302": ["Alternative Rock", "2000s", "Alternative", "Grunge", "Indie Rock", "Rock"], "exp-5078": ["Deep House", "Electronic", "Funk", "Hip-Hop", "Indie", "Jazz"], "exp-1419": ["Alternative Rock", "Alternative", "Indie", "Indie Pop", "Indie Rock", "Rock"], "exp-3458": ["Chillout", "Chillhop", "Electronic", "Funk", "Hip-Hop", "Reggae"], "exp-4364": ["Americana", "Blues", "Eclectic", "Folk", "Indie", "Rock"], "exp-231": ["Adult Contemporary", "Ballads", "Love Songs", "Oldies", "Pop", "Soul"], "exp-2670": ["2000s", "90s", "Hits & Charts", "News & Talk", "Pop", "Rock"], "exp-3434": ["Alternative", "Indie", "Jazz", "Pop", "Rock", "News & Talk"], "exp-139": ["Alternative Rock", "Alternative", "Indie", "Indie Pop", "Indie Rock", "Rock"], "exp-826": ["Afrobeats", "Highlife", "News & Talk", "Reggae", "Smooth Jazz", "Sports"], "exp-1779": ["Afrobeats", "Jazz", "Reggae", "Soul", "World", "Eclectic"], "exp-2358": ["Disco", "Folk", "Jazz", "Pop", "Rock", "Eclectic"], "exp-2814": ["60s", "70s", "80s", "90s", "Pop", "Rock"], "exp-3941": ["Comedy", "Electronic", "Hip-Hop", "Indie", "News & Talk", "Eclectic"], "exp-5079": ["Electro", "Funk", "Hip-Hop", "House", "World", "Electronic"], "exp-2986": ["House", "Dance", "EDM", "Techno", "Trance", "Electronic"], "exp-4792": ["Classic Rock", "60s", "Pop", "Pop Rock", "Psychedelic", "Rock"], "exp-992": ["Classic Rock", "60s", "70s", "80s", "90s", "Rock"], "exp-1922": ["Alternative", "Ballads", "Chillout", "Hip-Hop", "Love Songs", "Eclectic"], "exp-5006": ["Gospel", "Christian", "Pop", "Rock", "Worship", "Religious"], "exp-2647": ["Dance", "Folk", "Oldies", "Pop", "Eclectic"], "exp-681": ["Blues", "Eclectic", "Folk", "Rock", "World"], "exp-4878": ["Classic Rock", "80s", "Pop", "Pop Rock", "Rock"], "exp-2460": ["House", "Chillout", "Electronic", "Jazz", "World"], "exp-2618": ["Dance", "Electro", "Electronic", "Pop", "Hits & Charts"], "exp-2619": ["Dance", "EDM", "Electro", "Electronic", "Hits & Charts"], "exp-2868": ["Blues", "Classic Rock", "Metal", "Punk", "Rock"], "exp-3209": ["Disco", "Funk", "House", "Techno", "Electronic"], "exp-3256": ["Chillout", "Classical", "Instrumental", "Jazz", "Smooth Jazz"], "exp-3267": ["House", "Dance", "Funk", "Soul", "Electronic"], "exp-4797": ["Alternative Rock", "Alternative", "Indie", "Indie Rock", "Rock"], "exp-357": ["Hits & Charts", "News & Talk", "Pop", "Rock", "Urban"], "exp-567": ["Classical", "Folk", "Jazz", "Oldies", "Eclectic"], "exp-1654": ["80s", "90s", "Pop", "Soft Pop", "News & Talk"], "exp-1951": ["Dance", "Drum & Bass", "Electronic", "Hip-Hop", "House"], "exp-1958": ["Hip-Hop", "Indie", "R&B", "Rap", "Urban"], "exp-2674": ["House", "Dance", "Pop", "Hits & Charts", "Electronic"], "exp-3406": ["Drum & Bass", "Dub", "Dub Techno", "Electronic", "Techno"], "exp-3564": ["Swing", "Jazz", "News & Talk", "R&B", "Soul"], "exp-3565": ["Jazz", "News & Talk", "R&B", "Soul", "Swing"], "exp-3566": ["Swing", "Jazz", "News & Talk", "R&B", "Soul"], "exp-3567": ["Swing", "Jazz", "News & Talk", "R&B", "Soul"], "exp-3568": ["Jazz", "News & Talk", "R&B", "Soul", "Swing"], "exp-4850": ["Alternative", "Christmas", "Metal", "Punk", "Rock"], "exp-4949": ["80s", "90s", "Pop", "Rock", "Hits & Charts"], "exp-5091": ["Electronic", "Hip-Hop", "Pop", "Hits & Charts", "Eclectic"], "exp-2656": ["House", "Deep House", "Electronic", "Techno", "Trance"], "exp-3019": ["Christian", "Rock", "News & Talk", "Worship", "Religious"], "exp-136": ["Adult Contemporary", "Classical", "Pop", "Soft Rock", "Hits & Charts"], "exp-2164": ["80s", "90s", "Adult Contemporary", "Hits & Charts", "Pop"], "exp-2904": ["Country", "Oldies", "Pop", "Rock", "Eclectic"], "exp-3464": ["Hip-Hop", "Pop", "Rock", "Eclectic"], "exp-5065": ["Ambient", "Electronic", "Instrumental", "World"], "exp-646": ["Christian", "Gospel", "News & Talk", "Religious"], "exp-1421": ["Alternative", "Electronic", "Hip-Hop", "Eclectic"], "exp-1878": ["Dance", "Electro", "Pop", "Hits & Charts"], "exp-2282": ["Dance", "Electro", "Pop", "Rock"], "exp-3206": ["Country", "Grunge", "Pop", "Eclectic"], "exp-3219": ["80s", "Pop", "Rock", "Hits & Charts"], "exp-243": ["Cumbia", "Latin", "Salsa", "Tropical"], "exp-244": ["House", "Deep House", "Soulful House", "Electronic"], "exp-591": ["Funk", "Hip-Hop", "Rap", "Soul"], "exp-987": ["Trance", "EDM", "Pop", "Electronic"], "exp-1677": ["Chillout", "Dance", "World", "Eclectic"], "exp-2311": ["Indie", "Pop", "Rock", "Eclectic"], "exp-2347": ["Funk", "Hip-Hop", "R&B", "Soul"], "exp-2528": ["Dance", "Hits & Charts", "Party", "Pop"], "exp-2644": ["Hits & Charts", "News & Talk", "Pop", "Rock"], "exp-2912": ["Blues", "Jazz", "News & Talk", "Eclectic"], "exp-2919": ["Pop", "Reggae", "Rock", "News & Talk"], "exp-3005": ["R&B", "Reggae", "Smooth Jazz", "Jazz"], "exp-3072": ["Disco", "Funk", "R&B", "Soul"], "exp-3075": ["Hip-Hop", "R&B", "Rap", "Soul"], "exp-3249": ["Ambient", "Chillout", "Classical", "Lounge"], "exp-3253": ["Ambient", "Classical", "Jazz", "Oldies"], "exp-3447": ["Classical", "Funk", "Jazz", "Soul"], "exp-4490": ["Disco", "Funk", "Jazz", "Soul"], "exp-4800": ["Alternative Rock", "Hip-Hop", "R&B", "Eclectic"], "exp-1059": ["Pop", "Rock", "Sports", "Eclectic"], "exp-227": ["Adult Contemporary", "Chillout", "Pop", "Singer-Songwriter"], "exp-572": ["Ambient", "Experimental", "Punk", "Rock"], "exp-663": ["Folk", "Pop", "Rock", "News & Talk"], "exp-674": ["90s", "Hits & Charts", "Pop", "Rock"], "exp-901": ["Dance", "Hits & Charts", "Pop", "Electronic"], "exp-908": ["Eclectic", "Funk", "Indie", "News & Talk"], "exp-1048": ["Christian", "News & Talk", "World", "Religious"], "exp-1074": ["Dance", "Electronic", "Pop", "Hits & Charts"], "exp-1294": ["Blues", "Gospel", "R&B", "Soul"], "exp-1344": ["Gospel", "Christian", "Religious", "News & Talk"], "exp-1386": ["Gospel", "Christian", "Religious", "News & Talk"], "exp-1472": ["Blues", "Classical", "Jazz", "Eclectic"], "exp-1488": ["Hits & Charts", "Pop", "Rap", "Urban"], "exp-1579": ["90s", "Dance", "Pop", "Rock"], "exp-1703": ["Dance", "Electro", "Electronic", "Pop"], "exp-1970": ["Adult Contemporary", "Jazz", "Rock", "Eclectic"], "exp-2243": ["Pop", "Pop Rock", "Hits & Charts", "Latin"], "exp-2355": ["Alternative", "Grunge", "Metal", "Rock"], "exp-2359": ["Dance", "House", "Rock", "Electronic"], "exp-2409": ["Dance", "News & Talk", "Pop", "Rock"], "exp-2602": ["Dance", "Funk", "R&B", "Soul"], "exp-2625": ["Gospel", "Christian", "News & Talk", "Religious"], "exp-2654": ["Alternative", "Freeform", "Indie", "Eclectic"], "exp-2800": ["80s", "90s", "House", "Pop"], "exp-2939": ["Alternative Rock", "Electronic", "Hip-Hop", "Rock"], "exp-3204": ["Dance", "Hits & Charts", "Pop", "Rock"], "exp-3385": ["News & Talk", "Pop", "Pop Rock", "Rock"], "exp-3398": ["Dance", "Disco", "Disco Polo", "Pop"], "exp-3615": ["Blues", "Pop", "Rock", "Eclectic"], "exp-3931": ["Ambient", "Chillout", "Spoken Word", "News & Talk"], "exp-4733": ["Dance", "Pop", "Rock", "Hits & Charts"], "exp-5080": ["Gospel", "Christian", "News & Talk", "Religious"], "exp-4905": ["Pop", "Pop Rock", "Rock", "Latin"], "exp-1479": ["Dance", "Pop", "Pop Rock", "R&B"], "exp-693": ["Dance", "Hits & Charts", "Party", "Pop"], "exp-1712": ["House", "Chillout", "Lounge", "Electronic"], "exp-2109": ["Disco", "Oldies", "Pop", "Rock"], "exp-2132": ["90s", "Dance", "Hits & Charts", "Electronic"], "exp-3020": ["Christian", "News & Talk", "Worship", "Religious"], "exp-3156": ["Classic Rock", "Folk", "Indie Rock", "Rock"], "exp-5092": ["Dance", "Hip-Hop", "Pop", "Eclectic"], "exp-1113": ["Blues", "Classic Rock", "Jazz", "Eclectic"], "exp-1567": ["Chillout", "Deep House", "Lounge", "Electronic"], "exp-2214": ["Adult Contemporary", "Hits & Charts", "Pop", "Pop Rock"], "exp-3046": ["Bossa Nova", "Eclectic", "Lounge", "Trip-Hop"], "exp-1026": ["Pop", "Rock", "News & Talk"], "exp-1807": ["Dub", "Electronic", "Post-Punk"], "exp-2310": ["Ambient", "Experimental", "Eclectic"], "exp-2632": ["90s", "Dance", "Electronic"], "exp-2633": ["90s", "Dance", "Electronic"], "exp-2913": ["Funk", "Jazz", "Soul"], "exp-3079": ["Indie Rock", "Instrumental", "Eclectic"], "exp-3391": ["Hip-Hop", "Oldies", "Soul"], "exp-3414": ["Dance", "Hits & Charts", "Pop"], "exp-4302": ["Electronic", "Hits & Charts", "Pop"], "exp-4737": ["Alternative", "Indie", "Rock"], "exp-539": ["News & Talk", "Pop", "Hits & Charts"], "exp-4336": ["News & Talk", "Pop", "Rock"], "exp-241": ["Reggae", "Rock", "Eclectic"], "exp-253": ["Pop", "Rock", "Eclectic"], "exp-623": ["Alternative", "News & Talk", "Spoken Word"], "exp-883": ["Blues", "Folk", "Rock"], "exp-988": ["Gospel", "News & Talk", "Religious"], "exp-1406": ["Dance", "Folk", "Pop"], "exp-1811": ["Pop", "Rock", "News & Talk"], "exp-2074": ["Pop", "Pop Rock", "Hits & Charts"], "exp-2077": ["Pop", "Pop Rock", "Hits & Charts"], "exp-2082": ["Pop", "Pop Rock", "Hits & Charts"], "exp-2343": ["Americana", "Country", "Folk"], "exp-2370": ["Dance", "Disco", "Pop"], "exp-2457": ["Dance", "Latin", "Salsa"], "exp-2811": ["Pop", "Sertanejo", "Eclectic"], "exp-2863": ["Alternative", "Indie", "Rock"], "exp-2881": ["Hits & Charts", "Pop", "News & Talk"], "exp-2938": ["Gospel", "Christian", "Religious"], "exp-2969": ["Americana", "Folk", "News & Talk"], "exp-2970": ["Christian", "Instrumental", "Religious"], "exp-3093": ["Chillout", "Eclectic", "Hip-Hop"], "exp-3245": ["Ambient", "Chillout", "Classical"], "exp-3251": ["Ambient", "Chillout", "Classical"], "exp-3254": ["Ambient", "Chillout", "Classical"], "exp-3257": ["Chillout", "Classical", "Jazz"], "exp-3258": ["Ambient", "Chillout", "Classical"], "exp-3259": ["Ambient", "Classical", "Instrumental"], "exp-3281": ["Folk", "Pop", "World"], "exp-3429": ["News & Talk", "Podcast", "Pop"], "exp-3439": ["Christian", "Hip-Hop", "Rap"], "exp-3551": ["R&B", "Soul", "Urban"], "exp-4333": ["Jazz", "World", "Eclectic"], "exp-5031": ["Christian", "Religious", "News & Talk"], "exp-5070": ["Folk", "Pop", "Hits & Charts"], "exp-1408": ["Dance", "Pop", "Hits & Charts"], "exp-1696": ["Dance", "Hits & Charts", "Pop"], "exp-185": ["Dance", "Pop", "Hits & Charts"], "exp-534": ["Dance", "Electronic", "Pop"], "exp-617": ["Christian", "News & Talk", "Religious"], "exp-645": ["Dance", "Pop", "Hits & Charts"], "exp-658": ["Electronic", "Pop", "Rock"], "exp-856": ["Dance", "Hits & Charts", "Pop"], "exp-863": ["Dance", "Hits & Charts", "Pop"], "exp-898": ["Alternative", "Indie", "Rock"], "exp-1066": ["Oldies", "Pop", "Pop Rock"], "exp-1072": ["Oldies", "Pop", "Pop Rock"], "exp-1358": ["Classic Rock", "Smooth Jazz", "Eclectic"], "exp-1466": ["Hits & Charts", "Pop", "Rock"], "exp-1693": ["Dance", "Hits & Charts", "Pop"], "exp-1708": ["Electronic", "Pop", "Hits & Charts"], "exp-1750": ["EDM", "Pop", "Electronic"], "exp-1899": ["New Wave", "Punk", "Rock"], "exp-2016": ["Hits & Charts", "Pop", "Pop Rock"], "exp-2058": ["Blues", "Jazz", "Eclectic"], "exp-2078": ["Pop", "Pop Rock", "Hits & Charts"], "exp-2125": ["Freeform", "News & Talk", "Eclectic"], "exp-2211": ["Pop", "Pop Rock", "Latin"], "exp-2217": ["Pop", "Pop Rock", "Hits & Charts"], "exp-2233": ["Hits & Charts", "Pop", "Pop Rock"], "exp-2337": ["Podcast", "Sports", "News & Talk"], "exp-2339": ["House", "Dance", "Electronic"], "exp-2351": ["Big Band", "Swing", "Rock"], "exp-2493": ["Dance", "Hits & Charts", "Pop"], "exp-2508": ["Pop", "Rock", "Hits & Charts"], "exp-2576": ["Alternative", "Indie", "Rock"], "exp-2614": ["Dance", "Hits & Charts", "Pop"], "exp-2650": ["Alternative", "Pop", "Hits & Charts"], "exp-2677": ["Dance", "Party", "Electronic"], "exp-2835": ["Pop Rock", "Rock", "Techno"], "exp-2959": ["Blues", "EDM", "Eclectic"], "exp-2983": ["Alternative Rock", "Heavy Metal", "Rock"], "exp-3028": ["Alternative", "Indie", "Rock"], "exp-3082": ["Hits & Charts", "Pop", "News & Talk"], "exp-3086": ["Hits & Charts", "Pop", "News & Talk"], "exp-3098": ["Disco", "R&B", "Soul"], "exp-3151": ["Dance", "Hits & Charts", "Pop"], "exp-3171": ["Americana", "Country", "Singer-Songwriter"], "exp-3238": ["Downtempo", "Instrumental", "Electronic"], "exp-3242": ["Indie", "Indie Pop", "Pop"], "exp-3815": ["Christian", "Country", "Religious"], "exp-3919": ["Classic Rock", "Christian", "Rock"], "exp-3930": ["Ambient", "Chillout", "Spoken Word"], "exp-3938": ["Eclectic", "Rock", "News & Talk"], "exp-4867": ["Ambient", "Classical", "Instrumental"], "exp-4974": ["Dance", "Pop", "Pop Rock"], "exp-5029": ["Blues", "Folk", "Jazz"], "exp-5071": ["Christian", "News & Talk", "Religious"], "exp-3125": ["70s", "80s", "Pop"], "exp-1783": ["Downtempo", "Chillout", "Electronic"], "exp-297": ["Christian", "Gospel", "Religious"], "exp-132": ["Classic Rock", "Hits & Charts", "Rock"], "exp-152": ["Dance", "Pop", "Rock"], "exp-191": ["Dance", "Pop", "Hits & Charts"], "exp-193": ["90s", "Oldies", "Pop"], "exp-688": ["Ambient", "Chillout", "Electronic"], "exp-689": ["House", "Dance", "Electronic"], "exp-886": ["Heavy Metal", "Metal", "Rock"], "exp-887": ["Electro", "Hip-Hop", "Rap"], "exp-996": ["Heavy Metal", "Black Metal", "Rock"], "exp-1287": ["Pop", "Pop Rock", "Hits & Charts"], "exp-1704": ["Heavy Metal", "Metal", "Rock"], "exp-1706": ["Heavy Metal", "80s", "Rock"], "exp-2020": ["Hip-Hop", "R&B", "Urban"], "exp-2046": ["Christian", "Worship", "Religious"], "exp-2084": ["Dance", "Electronic", "News & Talk"], "exp-2088": ["Cumbia", "Pop", "Latin"], "exp-2098": ["Salsa", "Vallenato", "Latin"], "exp-2131": ["90s", "Dance", "Electronic"], "exp-2206": ["Hits & Charts", "Pop", "Pop Rock"], "exp-2306": ["Electronic", "Folk", "Eclectic"], "exp-2506": ["Chillout", "Rock", "Soft Rock"], "exp-3141": ["Dance", "Hits & Charts", "Pop"], "exp-3857": ["House", "Pop", "Electronic"], "exp-4767": ["House", "Dance", "Electronic"], "exp-4790": ["Indie Rock", "Indie", "Rock"], "exp-4959": ["Dance", "Pop", "Rock"], "exp-3018": ["Christian", "News & Talk", "Religious"], "exp-1572": ["Jazz", "Pop", "Hits & Charts"], "exp-1720": ["Hits & Charts", "Pop", "Pop Rock"], "exp-3087": ["Christian", "Religious", "News & Talk"], "exp-184": ["Dance", "Hits & Charts", "Pop"], "exp-400": ["Pop", "Urban", "Latin"], "exp-559": ["Pop", "Pop Rock", "Latin"], "exp-827": ["African Music", "Pop", "News & Talk"], "exp-949": ["90s", "Hip-Hop", "Rap"], "exp-1070": ["Gospel", "Urban", "Religious"], "exp-1073": ["Oldies", "Pop", "Pop Rock"], "exp-1103": ["Classic Rock", "Classical", "Rock"], "exp-1690": ["Christian", "Worship", "Religious"], "exp-2073": ["Pop", "Pop Rock", "Hits & Charts"], "exp-2097": ["Cumbia", "Vallenato", "Latin"], "exp-2103": ["Alternative Rock", "Pop", "Rock"], "exp-2231": ["Hits & Charts", "Pop", "Pop Rock"], "exp-2238": ["Hits & Charts", "Pop", "Pop Rock"], "exp-2257": ["Pop", "Pop Rock", "Hits & Charts"], "exp-3044": ["House", "EDM", "Electronic"], "exp-3071": ["Alternative Rock", "Classic Rock", "Rock"], "exp-3450": ["Adult Contemporary", "Eclectic", "Religious"], "exp-226": ["Dub", "Reggae"], "exp-242": ["Folk", "Pop"], "exp-549": ["News & Talk", "Pop"], "exp-1030": ["Alternative", "Rock"], "exp-1459": ["Eclectic", "News & Talk"], "exp-2301": ["Americana", "Country"], "exp-2815": ["Pop", "Rock"], "exp-2972": ["Pop", "Rock"], "exp-3199": ["News & Talk", "Pop"], "exp-3200": ["News & Talk", "Pop"], "exp-3409": ["News & Talk", "Pop"], "exp-3814": ["News & Talk", "Rock"], "exp-1609": ["Pop", "News & Talk"], "exp-1948": ["Pop", "Rock"], "exp-2001": ["Sports", "News & Talk"], "exp-2485": ["Eclectic", "Rock"], "exp-3229": ["News & Talk", "Pop"], "exp-4865": ["Pop", "Rock"], "exp-5101": ["Synthwave", "Electronic"], "exp-230": ["Hip-Hop", "R&B"], "exp-238": ["Dub", "Reggae"], "exp-655": ["News & Talk", "Sports"], "exp-1003": ["Latin", "Pop"], "exp-1029": ["Dance", "Pop"], "exp-1480": ["Dance", "Pop"], "exp-1602": ["Folk", "Pop"], "exp-1775": ["Jazz", "News & Talk"], "exp-1834": ["News & Talk", "Sports"], "exp-1874": ["Pop", "News & Talk"], "exp-2023": ["Pop", "Sports"], "exp-2027": ["Classical", "Jazz"], "exp-2079": ["Pop", "Pop Rock"], "exp-2325": ["Pop", "News & Talk"], "exp-2326": ["Pop", "News & Talk"], "exp-2327": ["Pop", "News & Talk"], "exp-2328": ["Pop", "News & Talk"], "exp-2346": ["Blues", "Jazz"], "exp-2362": ["Americana", "Electronic"], "exp-2365": ["Eclectic", "Spoken Word"], "exp-2510": ["News & Talk", "Pop"], "exp-2591": ["Country", "Folk"], "exp-2594": ["Electronic", "Pop"], "exp-2645": ["News & Talk", "Pop"], "exp-2922": ["Pop", "News & Talk"], "exp-2950": ["Trip-Hop", "Eclectic"], "exp-2951": ["Jazz", "News & Talk"], "exp-2980": ["Pop", "News & Talk"], "exp-3014": ["New Wave", "Eclectic"], "exp-3100": ["Christian", "Country"], "exp-3172": ["Folk", "Pop"], "exp-3218": ["Rock", "Country"], "exp-3244": ["Christian", "Classical"], "exp-3247": ["Ambient", "Classical"], "exp-3248": ["Ambient", "Classical"], "exp-3250": ["Classical", "Love Songs"], "exp-3255": ["Chillout", "Classical"], "exp-3260": ["Classical", "Jazz"], "exp-3443": ["Sports", "News & Talk"], "exp-3455": ["Jazz", "News & Talk"], "exp-3461": ["News & Talk", "Sports"], "exp-3470": ["Pop", "News & Talk"], "exp-3471": ["Pop", "News & Talk"], "exp-3472": ["Rock", "News & Talk"], "exp-3473": ["Pop", "News & Talk"], "exp-3475": ["Pop", "News & Talk"], "exp-3531": ["Pop", "Rock"], "exp-3533": ["News & Talk", "Pop"], "exp-3555": ["News & Talk", "Pop"], "exp-3851": ["Pop", "Rock"], "exp-3918": ["Country", "Rock"], "exp-4493": ["Hip-Hop", "Pop"], "exp-4764": ["Pop", "Pop Rock"], "exp-4801": ["Country", "Jazz"], "exp-4873": ["Americana", "Country"], "exp-596": ["Indie", "News & Talk"], "exp-3517": ["Christian", "Religious"], "exp-4285": ["Religious", "News & Talk"], "exp-4926": ["News & Talk", "Sports"], "exp-1865": ["Classical", "News & Talk"], "exp-130": ["Christian", "Religious"], "exp-186": ["Folk", "Pop"], "exp-229": ["Folk", "News & Talk"], "exp-361": ["Alternative Rock", "Rock"], "exp-362": ["Classic Rock", "Rock"], "exp-643": ["News & Talk", "Pop"], "exp-801": ["Pop", "Reggae"], "exp-1318": ["News & Talk", "Sports"], "exp-1319": ["Pop", "Rock"], "exp-1341": ["Pop", "Latin"], "exp-1345": ["Pop", "Rock"], "exp-1364": ["Pop", "News & Talk"], "exp-1445": ["Electronic", "News & Talk"], "exp-1578": ["News & Talk", "Pop"], "exp-1586": ["Classical", "News & Talk"], "exp-1601": ["News & Talk", "Pop"], "exp-1657": ["Hits & Charts", "Pop"], "exp-1689": ["Eclectic", "Indie"], "exp-1719": ["Country", "News & Talk"], "exp-1729": ["Adult Contemporary", "Pop"], "exp-1751": ["Dance", "Pop"], "exp-2004": ["News & Talk", "Sports"], "exp-2005": ["News & Talk", "Sports"], "exp-2080": ["Pop", "Pop Rock"], "exp-2110": ["News & Talk", "Sports"], "exp-2111": ["News & Talk", "Sports"], "exp-2230": ["Oldies", "News & Talk"], "exp-2284": ["Pop", "Pop Rock"], "exp-2304": ["Sertanejo", "Country"], "exp-2350": ["Blues", "Soul"], "exp-2428": ["News & Talk", "Pop"], "exp-2439": ["Pop", "News & Talk"], "exp-2496": ["News & Talk", "Sports"], "exp-2615": ["Latin", "Pop"], "exp-2878": ["News & Talk", "Sports"], "exp-2887": ["News & Talk", "Pop"], "exp-2890": ["Dance", "R&B"], "exp-2920": ["News & Talk", "Sports"], "exp-3096": ["Alternative", "Electronic"], "exp-3127": ["Dance", "Electronic"], "exp-3222": ["Dance", "Pop"], "exp-3390": ["R&B", "Soul"], "exp-3850": ["Adult Contemporary", "Pop"], "exp-3859": ["Dance", "Pop"], "exp-4323": ["News & Talk", "Pop"], "exp-4355": ["Hits & Charts", "Latin"], "exp-4745": ["Pop", "Rock"], "exp-4856": ["1940s", "News & Talk"], "exp-4975": ["Pop", "Pop Rock"], "exp-1721": ["Salsa", "Latin"], "exp-5045": ["Classical", "News & Talk"], "exp-5046": ["Folk", "Rock"], "exp-88": ["Adult Contemporary", "Country"], "exp-94": ["Christmas", "Classical"], "exp-148": ["Pop", "Hits & Charts"], "exp-155": ["Hip-Hop", "R&B"], "exp-189": ["Dance", "Pop"], "exp-275": ["Classic Rock", "Eclectic"], "exp-280": ["Christian", "Religious"], "exp-289": ["Alternative", "Eclectic"], "exp-577": ["Oldies", "Pop"], "exp-580": ["Classic Rock", "Rock"], "exp-641": ["Sertanejo", "Latin"], "exp-690": ["EDM", "Electronic"], "exp-691": ["Deep House", "Electronic"], "exp-692": ["House", "Electronic"], "exp-694": ["Dance", "Pop"], "exp-696": ["House", "Electronic"], "exp-698": ["Trance", "Electronic"], "exp-699": ["Trance", "Electronic"], "exp-888": ["Islamic", "Religious"], "exp-889": ["Hip-Hop", "Rap"], "exp-1298": ["Pop", "Rock"], "exp-1825": ["Christian", "Religious"], "exp-1863": ["Christian", "Religious"], "exp-2006": ["Christmas", "Classical"], "exp-2017": ["Pop", "Hits & Charts"], "exp-2019": ["Hits & Charts", "Pop"], "exp-2021": ["Chillout", "Pop"], "exp-2033": ["Americana", "Rock"], "exp-2034": ["Spanish Pop", "Pop"], "exp-2070": ["Pop", "Rock"], "exp-2095": ["Salsa", "Latin"], "exp-2096": ["Salsa", "Latin"], "exp-2128": ["Adult Contemporary", "Pop"], "exp-2161": ["Americana", "Folk"], "exp-2215": ["Hits & Charts", "Pop"], "exp-2271": ["Hits & Charts", "Pop"], "exp-2560": ["Gospel", "Religious"], "exp-2803": ["News & Talk", "Pop"], "exp-2865": ["Christian", "Religious"], "exp-2893": ["Christian", "Religious"], "exp-2987": ["Oldies", "Pop"], "exp-3408": ["Folk", "News & Talk"], "exp-3641": ["Smooth Jazz", "Jazz"], "exp-4362": ["Christian", "Religious"], "exp-4766": ["Hip-Hop", "Rap"], "exp-5009": ["News & Talk", "Sports"], "exp-5011": ["Sports", "News & Talk"], "exp-5035": ["Alternative", "Eclectic"], "exp-5090": ["70s", "Pop"], "exp-5093": ["Salsa", "Latin"], "exp-3021": ["Christian", "Religious"], "exp-1943": ["Pop", "Hits & Charts"], "exp-67": ["Rap", "Pop"], "exp-84": ["Smooth Jazz", "Jazz"], "exp-135": ["Classic Rock", "Eclectic"], "exp-150": ["Dance", "Electronic"], "exp-182": ["Americana", "Jazz"], "exp-183": ["Smooth Jazz", "Jazz"], "exp-208": ["News & Talk", "Sports"], "exp-210": ["Gospel", "Religious"], "exp-268": ["Christian", "Religious"], "exp-269": ["Christian", "Religious"], "exp-327": ["Christian", "Religious"], "exp-328": ["Christian", "Religious"], "exp-363": ["Christian", "Religious"], "exp-366": ["Gospel", "Religious"], "exp-368": ["Christian", "Religious"], "exp-947": ["Gospel", "Religious"], "exp-982": ["Jazz", "R&B"], "exp-1108": ["Christian", "Religious"], "exp-1112": ["Classic Rock", "Rock"], "exp-1119": ["Adult Contemporary", "Rock"], "exp-1147": ["Hits & Charts", "Pop"], "exp-1153": ["Pop", "Pop Rock"], "exp-1205": ["Funk", "P-Funk"], "exp-1206": ["Adult Contemporary", "News & Talk"], "exp-1208": ["Classic Rock", "Rock"], "exp-1212": ["Christian", "Religious"], "exp-1229": ["Classic Rock", "Rock"], "exp-1334": ["Smooth Jazz", "Jazz"], "exp-1374": ["Alternative", "Rock"], "exp-1477": ["Trance", "Electronic"], "exp-1573": ["House", "Electronic"], "exp-1649": ["Oldies", "Pop"], "exp-1653": ["Pop", "Hits & Charts"], "exp-1655": ["Hits & Charts", "Pop"], "exp-1683": ["Christian", "Religious"], "exp-1879": ["Adult Contemporary", "Eclectic"], "exp-1990": ["News & Talk", "Sports"], "exp-1992": ["News & Talk", "Sports"], "exp-2050": ["Classic Rock", "Rock"], "exp-2051": ["Pop", "Hits & Charts"], "exp-2054": ["Classic Rock", "Rock"], "exp-2066": ["Pop", "Hits & Charts"], "exp-2071": ["News & Talk", "Sports"], "exp-2085": ["Salsa", "Latin"], "exp-2094": ["Hip-Hop", "Urban"], "exp-2101": ["Alternative", "Rock"], "exp-2104": ["Classic Rock", "Rock"], "exp-2105": ["Adult Contemporary", "Jazz"], "exp-2106": ["Dance", "Pop"], "exp-2113": ["News & Talk", "Pop"], "exp-2127": ["Hits & Charts", "Pop"], "exp-2135": ["Classic Rock", "News & Talk"], "exp-2195": ["Pop", "Pop Rock"], "exp-2197": ["Pop", "Pop Rock"], "exp-2208": ["Pop", "Pop Rock"], "exp-2280": ["Pop", "Hits & Charts"], "exp-2281": ["Christian", "Religious"], "exp-2291": ["Soft Rock", "Rock"], "exp-2292": ["Pop", "Rock"], "exp-2293": ["Alternative", "Eclectic"], "exp-2446": ["Islamic", "Religious"], "exp-2447": ["Islamic", "Religious"], "exp-2948": ["Salsa", "Latin"], "exp-2999": ["Dance", "Electronic"], "exp-3009": ["Christian", "Religious"], "exp-3045": ["Hits & Charts", "Pop"], "exp-3066": ["Hits & Charts", "News & Talk"], "exp-3132": ["Pop", "Rock"], "exp-3140": ["Pop", "Hits & Charts"], "exp-3217": ["Pop", "Hits & Charts"], "exp-4313": ["Christian", "Religious"], "exp-4363": ["Hip-Hop", "Reggae"], "exp-4816": ["Christian", "Religious"], "exp-4817": ["Christian", "Religious"], "exp-4819": ["Christian", "Religious"], "exp-4820": ["Christian", "Religious"], "exp-4821": ["Christian", "Religious"], "exp-4866": ["Christian", "Religious"], "exp-4762": ["News & Talk"], "exp-1267": ["Rock"], "exp-2993": ["Pop"], "exp-221": ["News & Talk"], "exp-548": ["News & Talk"], "exp-551": ["Pop"], "exp-639": ["Country"], "exp-1018": ["Folk & World"], "exp-1019": ["Folk"], "exp-1020": ["Pop"], "exp-1027": ["Pop"], "exp-1322": ["Folk & World"], "exp-1366": ["World"], "exp-1385": ["Electronic"], "exp-1471": ["Pop"], "exp-1694": ["Religious"], "exp-1747": ["Classical"], "exp-1773": ["Classical"], "exp-1819": ["Electronic"], "exp-1826": ["Sports"], "exp-1875": ["Eclectic"], "exp-1888": ["Pop"], "exp-2152": ["News & Talk"], "exp-2305": ["Electronic"], "exp-2417": ["Electronic"], "exp-2676": ["Eclectic"], "exp-2931": ["Pop"], "exp-3012": ["Pop"], "exp-3053": ["Eclectic"], "exp-3375": ["Folk"], "exp-3376": ["Religious"], "exp-3440": ["Sports"], "exp-3448": ["News & Talk"], "exp-3557": ["Jazz"], "exp-3558": ["Classical"], "exp-3559": ["Pop"], "exp-3560": ["Pop"], "exp-4294": ["Eclectic"], "exp-4295": ["Pop"], "exp-4297": ["Reggae"], "exp-4303": ["Rock"], "exp-4322": ["Country"], "exp-4359": ["Religious"], "exp-4740": ["Folk"], "exp-4741": ["Pop"], "exp-4758": ["Eclectic"], "exp-4839": ["News & Talk"], "exp-4877": ["Rock"], "exp-4914": ["Religious"], "exp-4968": ["Rock"], "exp-5052": ["Eclectic"], "exp-5068": ["Eclectic"], "exp-5014": ["Classical"], "exp-504": ["Jazz"], "exp-536": ["Pop"], "exp-627": ["Classical"], "exp-679": ["News & Talk"], "exp-680": ["Classical"], "exp-895": ["Pop"], "exp-943": ["Eclectic"], "exp-1413": ["Electronic"], "exp-1667": ["Classical"], "exp-1717": ["Classical"], "exp-1718": ["Classical"], "exp-2065": ["Classical"], "exp-2331": ["Eclectic"], "exp-2431": ["Electronic"], "exp-2472": ["Rock"], "exp-2499": ["Pop"], "exp-2503": ["Electronic"], "exp-2509": ["Electronic"], "exp-2796": ["Sports"], "exp-2797": ["Classical"], "exp-2798": ["Jazz"], "exp-3013": ["Pop"], "exp-3144": ["Classical"], "exp-3155": ["Pop"], "exp-3302": ["Classical"], "exp-3393": ["Electronic"], "exp-3520": ["News & Talk"], "exp-3528": ["Pop"], "exp-3532": ["Pop"], "exp-3856": ["Pop"], "exp-4282": ["Classical"], "exp-4368": ["Classical"], "exp-4370": ["News & Talk"], "exp-4786": ["News & Talk"], "exp-4787": ["News & Talk"], "exp-4894": ["Pop"], "exp-4367": ["Jazz"], "exp-141": ["Country"], "exp-219": ["Blues"], "exp-220": ["News & Talk"], "exp-223": ["Rock"], "exp-225": ["Country"], "exp-319": ["Country"], "exp-367": ["Jazz"], "exp-389": ["News & Talk"], "exp-398": ["Reggae"], "exp-588": ["News & Talk"], "exp-893": ["Jazz"], "exp-1028": ["Folk"], "exp-1076": ["Pop"], "exp-1265": ["Country"], "exp-1266": ["Country"], "exp-1320": ["Soul, Funk & Blues"], "exp-1346": ["Pop"], "exp-1352": ["Classical"], "exp-1427": ["Rock"], "exp-1449": ["Country"], "exp-1486": ["Hip-Hop & R&B"], "exp-1565": ["Eclectic"], "exp-1684": ["Religious"], "exp-1772": ["News & Talk"], "exp-1774": ["News & Talk"], "exp-1776": ["Oldies"], "exp-1822": ["News & Talk"], "exp-1835": ["News & Talk"], "exp-1857": ["News & Talk"], "exp-1945": ["News & Talk"], "exp-1966": ["News & Talk"], "exp-2076": ["Pop"], "exp-2091": ["Pop"], "exp-2129": ["Sports"], "exp-2307": ["Eclectic"], "exp-2319": ["Eclectic"], "exp-2342": ["Hip-Hop"], "exp-2378": ["Eclectic"], "exp-2398": ["Pop"], "exp-2421": ["Folk & World"], "exp-2430": ["Folk"], "exp-2454": ["Classical"], "exp-2487": ["Religious"], "exp-2491": ["Electronic"], "exp-2492": ["Electronic"], "exp-2500": ["Electronic"], "exp-2516": ["Electronic"], "exp-2520": ["Blues"], "exp-2529": ["News & Talk"], "exp-2535": ["News & Talk"], "exp-2546": ["Hits & Charts"], "exp-2562": ["News & Talk"], "exp-2588": ["Electronic"], "exp-2596": ["Latin"], "exp-2598": ["Pop"], "exp-2599": ["Soul"], "exp-2601": ["World"], "exp-2626": ["Religious"], "exp-2675": ["Rock"], "exp-2808": ["Pop"], "exp-2910": ["News & Talk"], "exp-2911": ["News & Talk"], "exp-2954": ["Folk & World"], "exp-2957": ["Country"], "exp-2961": ["Religious"], "exp-2973": ["Electronic"], "exp-2978": ["Eclectic"], "exp-2991": ["News & Talk"], "exp-3043": ["News & Talk"], "exp-3057": ["Pop"], "exp-3065": ["Electronic"], "exp-3069": ["Latin"], "exp-3070": ["Rock"], "exp-3073": ["Country"], "exp-3074": ["Pop"], "exp-3076": ["Latin"], "exp-3078": ["Rock"], "exp-3080": ["Pop"], "exp-3089": ["Pop"], "exp-3147": ["News & Talk"], "exp-3150": ["News & Talk"], "exp-3159": ["Country"], "exp-3207": ["News & Talk"], "exp-3214": ["Classical"], "exp-3230": ["Rock"], "exp-3246": ["Classical"], "exp-3252": ["Classical"], "exp-3274": ["Pop"], "exp-3286": ["Jazz"], "exp-3387": ["Country"], "exp-3407": ["Eclectic"], "exp-3430": ["Rock"], "exp-3431": ["Folk"], "exp-3437": ["News & Talk"], "exp-3451": ["Pop"], "exp-3453": ["Jazz"], "exp-3454": ["News & Talk"], "exp-3459": ["Folk"], "exp-3519": ["Pop"], "exp-3569": ["Electronic"], "exp-4284": ["Religious"], "exp-4293": ["News & Talk"], "exp-4296": ["Classical"], "exp-4299": ["Eclectic"], "exp-4304": ["News & Talk"], "exp-4311": ["Rock"], "exp-4318": ["Rock"], "exp-4320": ["News & Talk"], "exp-4344": ["Folk"], "exp-4349": ["Pop"], "exp-4350": ["Electronic"], "exp-4371": ["Pop"], "exp-4500": ["Jazz"], "exp-4765": ["News & Talk"], "exp-4793": ["Rock"], "exp-4795": ["News & Talk"], "exp-4802": ["Jazz"], "exp-4870": ["News & Talk"], "exp-4871": ["Eclectic"], "exp-4965": ["Latin"], "exp-5062": ["Eclectic"], "exp-5066": ["Sports"], "exp-4939": ["Country"], "exp-4948": ["Country"], "exp-705": ["Classical"], "exp-706": ["Electronic"], "exp-707": ["Jazz"], "exp-709": ["Rock"], "exp-711": ["Eclectic"], "exp-2624": ["Eclectic"], "exp-3272": ["Pop"], "exp-3432": ["Country"], "exp-3906": ["Pop"], "exp-4268": ["News & Talk"], "exp-4317": ["Pop"], "exp-4319": ["News & Talk"], "exp-4950": ["Country"], "exp-5056": ["Pop"], "exp-4943": ["Rock"], "exp-1695": ["Pop"], "exp-1866": ["News & Talk"], "exp-5015": ["Classical"], "exp-5016": ["Classical"], "exp-1832": ["Sports"], "exp-154": ["News & Talk"], "exp-174": ["Classical"], "exp-187": ["News & Talk"], "exp-190": ["News & Talk"], "exp-204": ["Pop"], "exp-224": ["Country"], "exp-237": ["News & Talk"], "exp-277": ["Hip-Hop"], "exp-282": ["Country"], "exp-296": ["Country"], "exp-299": ["Country"], "exp-303": ["Sports"], "exp-308": ["Classical"], "exp-314": ["News & Talk"], "exp-318": ["Country"], "exp-338": ["Pop"], "exp-349": ["Country"], "exp-358": ["News & Talk"], "exp-379": ["News & Talk"], "exp-380": ["News & Talk"], "exp-503": ["Country"], "exp-505": ["Classical"], "exp-527": ["Country"], "exp-531": ["News & Talk"], "exp-542": ["Soul"], "exp-564": ["Hip-Hop & R&B"], "exp-568": ["Latin"], "exp-575": ["Country"], "exp-579": ["News & Talk"], "exp-581": ["Blues"], "exp-584": ["Soul"], "exp-586": ["Jazz"], "exp-595": ["Country"], "exp-604": ["News & Talk"], "exp-621": ["Pop"], "exp-647": ["Folk"], "exp-661": ["News & Talk"], "exp-677": ["Country"], "exp-685": ["News & Talk"], "exp-725": ["News & Talk"], "exp-726": ["News & Talk"], "exp-727": ["News & Talk"], "exp-728": ["News & Talk"], "exp-729": ["News & Talk"], "exp-730": ["Pop"], "exp-731": ["Pop"], "exp-732": ["Pop"], "exp-733": ["Pop"], "exp-734": ["News & Talk"], "exp-764": ["Folk & World"], "exp-765": ["Folk & World"], "exp-766": ["World"], "exp-770": ["Country"], "exp-771": ["Classical"], "exp-773": ["Jazz"], "exp-774": ["Jazz"], "exp-775": ["Jazz"], "exp-776": ["Jazz"], "exp-777": ["Jazz"], "exp-778": ["Jazz"], "exp-779": ["Jazz"], "exp-780": ["Jazz"], "exp-781": ["Jazz"], "exp-782": ["Jazz"], "exp-783": ["Jazz"], "exp-784": ["Jazz"], "exp-785": ["Pop"], "exp-786": ["Pop"], "exp-787": ["Pop"], "exp-788": ["Pop"], "exp-789": ["Pop"], "exp-790": ["Pop"], "exp-791": ["Pop"], "exp-792": ["Pop"], "exp-793": ["Pop"], "exp-794": ["Pop"], "exp-795": ["Pop"], "exp-796": ["Pop"], "exp-797": ["Pop"], "exp-798": ["Pop"], "exp-799": ["Pop"], "exp-800": ["Pop"], "exp-802": ["Pop"], "exp-803": ["Pop"], "exp-804": ["Pop"], "exp-805": ["Pop"], "exp-806": ["Pop"], "exp-814": ["Blues"], "exp-815": ["Country"], "exp-817": ["Jazz"], "exp-818": ["Soul, Funk & Blues"], "exp-819": ["Reggae"], "exp-820": ["Hip-Hop & R&B"], "exp-821": ["Rock"], "exp-823": ["Soul"], "exp-825": ["World"], "exp-832": ["Religious"], "exp-833": ["Religious"], "exp-834": ["News & Talk"], "exp-835": ["News & Talk"], "exp-860": ["Pop"], "exp-861": ["Pop"], "exp-929": ["Folk & World"], "exp-935": ["Rock"], "exp-1007": ["News & Talk"], "exp-1016": ["Urban"], "exp-1017": ["News & Talk"], "exp-1032": ["News & Talk"], "exp-1033": ["News & Talk"], "exp-1034": ["News & Talk"], "exp-1035": ["News & Talk"], "exp-1036": ["News & Talk"], "exp-1037": ["News & Talk"], "exp-1038": ["Soul, Funk & Blues"], "exp-1039": ["Jazz"], "exp-1042": ["Rap"], "exp-1043": ["Reggae"], "exp-1053": ["Pop"], "exp-1063": ["Hip-Hop & R&B"], "exp-1064": ["Pop"], "exp-1067": ["Pop"], "exp-1075": ["Jazz"], "exp-1081": ["Rock"], "exp-1117": ["Pop"], "exp-1159": ["News & Talk"], "exp-1204": ["News & Talk"], "exp-1239": ["Pop"], "exp-1256": ["Pop"], "exp-1269": ["News & Talk"], "exp-1290": ["Pop"], "exp-1291": ["World"], "exp-1293": ["Pop"], "exp-1295": ["News & Talk"], "exp-1299": ["Pop"], "exp-1301": ["Rock"], "exp-1303": ["R&B"], "exp-1307": ["Pop"], "exp-1311": ["Rock"], "exp-1317": ["Electronic"], "exp-1328": ["Country"], "exp-1332": ["Funk"], "exp-1333": ["Soul"], "exp-1335": ["Blues"], "exp-1355": ["News & Talk"], "exp-1360": ["Folk & World"], "exp-1362": ["Religious"], "exp-1370": ["Classical"], "exp-1371": ["Rock"], "exp-1372": ["News & Talk"], "exp-1376": ["Classical"], "exp-1377": ["Eclectic"], "exp-1380": ["News & Talk"], "exp-1383": ["News & Talk"], "exp-1384": ["Jazz"], "exp-1389": ["Latin"], "exp-1390": ["Latin"], "exp-1391": ["Latin"], "exp-1405": ["Pop"], "exp-1416": ["Pop"], "exp-1451": ["Country"], "exp-1452": ["Rock"], "exp-1461": ["News & Talk"], "exp-1478": ["News & Talk"], "exp-1485": ["Hip-Hop & R&B"], "exp-1487": ["Hip-Hop & R&B"], "exp-1489": ["Rap"], "exp-1576": ["Pop"], "exp-1589": ["News & Talk"], "exp-1592": ["Funk"], "exp-1596": ["Hip-Hop & R&B"], "exp-1604": ["Classical"], "exp-1605": ["Classical"], "exp-1606": ["Classical"], "exp-1607": ["Classical"], "exp-1608": ["Classical"], "exp-1610": ["Pop"], "exp-1612": ["Folk"], "exp-1616": ["News & Talk"], "exp-1648": ["Electronic"], "exp-1675": ["Jazz"], "exp-1678": ["Pop"], "exp-1698": ["Latin"], "exp-1709": ["News & Talk"], "exp-1740": ["Pop"], "exp-1743": ["News & Talk"], "exp-1755": ["News & Talk"], "exp-1759": ["News & Talk"], "exp-1760": ["News & Talk"], "exp-1761": ["News & Talk"], "exp-1762": ["Pop"], "exp-1763": ["Pop"], "exp-1764": ["Pop"], "exp-1765": ["Pop"], "exp-1766": ["Pop"], "exp-1767": ["Pop"], "exp-1769": ["Classical"], "exp-1777": ["Classical"], "exp-1778": ["Pop"], "exp-1785": ["Electronic"], "exp-1808": ["Rock"], "exp-1809": ["Rock"], "exp-1812": ["News & Talk"], "exp-1818": ["News & Talk"], "exp-1820": ["News & Talk"], "exp-1821": ["News & Talk"], "exp-1833": ["News & Talk"], "exp-1836": ["News & Talk"], "exp-1837": ["News & Talk"], "exp-1860": ["Soul"], "exp-1869": ["Religious"], "exp-1880": ["Eclectic"], "exp-1881": ["World"], "exp-1882": ["World"], "exp-1883": ["World"], "exp-1893": ["Jazz"], "exp-1900": ["News & Talk"], "exp-1903": ["Rock"], "exp-1905": ["Rock"], "exp-1907": ["Reggae"], "exp-1908": ["Rock"], "exp-1909": ["Rock"], "exp-1910": ["Rock"], "exp-1915": ["Rock"], "exp-1916": ["Rock"], "exp-1917": ["Rock"], "exp-1918": ["Rock"], "exp-1924": ["News & Talk"], "exp-1926": ["News & Talk"], "exp-1927": ["Religious"], "exp-1942": ["Pop"], "exp-1946": ["News & Talk"], "exp-1950": ["Eclectic"], "exp-1952": ["Eclectic"], "exp-1957": ["News & Talk"], "exp-1960": ["Pop"], "exp-1967": ["Pop"], "exp-2002": ["News & Talk"], "exp-2012": ["Sports"], "exp-2060": ["News & Talk"], "exp-2092": ["Pop"], "exp-2099": ["Pop"], "exp-2120": ["News & Talk"], "exp-2121": ["News & Talk"], "exp-2122": ["News & Talk"], "exp-2130": ["News & Talk"], "exp-2171": ["Rock"], "exp-2178": ["News & Talk"], "exp-2191": ["Pop"], "exp-2220": ["Pop"], "exp-2229": ["Pop"], "exp-2246": ["Pop"], "exp-2248": ["Pop"], "exp-2279": ["News & Talk"], "exp-2288": ["News & Talk"], "exp-2298": ["Religious"], "exp-2314": ["Sports"], "exp-2320": ["Electronic"], "exp-2338": ["Classical"], "exp-2356": ["Pop"], "exp-2366": ["Eclectic"], "exp-2379": ["Electronic"], "exp-2389": ["Pop"], "exp-2390": ["Rock"], "exp-2394": ["News & Talk"], "exp-2401": ["Pop"], "exp-2403": ["Folk"], "exp-2410": ["News & Talk"], "exp-2411": ["News & Talk"], "exp-2440": ["Pop"], "exp-2461": ["Jazz"], "exp-2466": ["Pop"], "exp-2470": ["Pop"], "exp-2498": ["News & Talk"], "exp-2511": ["News & Talk"], "exp-2554": ["Hip-Hop & R&B"], "exp-2555": ["Hip-Hop & R&B"], "exp-2561": ["Folk"], "exp-2581": ["News & Talk"], "exp-2603": ["Pop"], "exp-2616": ["Rock"], "exp-2794": ["Pop"], "exp-2817": ["News & Talk"], "exp-2819": ["Pop"], "exp-2821": ["News & Talk"], "exp-2826": ["Religious"], "exp-2828": ["Religious"], "exp-2836": ["News & Talk"], "exp-2837": ["News & Talk"], "exp-2838": ["News & Talk"], "exp-2839": ["News & Talk"], "exp-2840": ["News & Talk"], "exp-2841": ["News & Talk"], "exp-2842": ["News & Talk"], "exp-2843": ["News & Talk"], "exp-2844": ["News & Talk"], "exp-2845": ["News & Talk"], "exp-2846": ["News & Talk"], "exp-2847": ["News & Talk"], "exp-2848": ["News & Talk"], "exp-2849": ["News & Talk"], "exp-2850": ["News & Talk"], "exp-2851": ["News & Talk"], "exp-2852": ["Sports"], "exp-2853": ["News & Talk"], "exp-2854": ["News & Talk"], "exp-2855": ["News & Talk"], "exp-2856": ["News & Talk"], "exp-2857": ["News & Talk"], "exp-2858": ["News & Talk"], "exp-2860": ["News & Talk"], "exp-2866": ["Hip-Hop & R&B"], "exp-2872": ["News & Talk"], "exp-2873": ["Classical"], "exp-2874": ["News & Talk"], "exp-2875": ["News & Talk"], "exp-2876": ["News & Talk"], "exp-2877": ["News & Talk"], "exp-2879": ["News & Talk"], "exp-2883": ["Religious"], "exp-2885": ["Rock"], "exp-2886": ["Pop"], "exp-2889": ["Pop"], "exp-2909": ["Pop"], "exp-2915": ["Pop"], "exp-2925": ["Rap"], "exp-2937": ["News & Talk"], "exp-2940": ["Jazz"], "exp-2944": ["Pop"], "exp-2947": ["Folk & World"], "exp-2953": ["Religious"], "exp-2958": ["Rock"], "exp-2960": ["Pop"], "exp-2962": ["Religious"], "exp-2965": ["Eclectic"], "exp-2971": ["News & Talk"], "exp-2982": ["News & Talk"], "exp-2989": ["News & Talk"], "exp-3001": ["Pop"], "exp-3003": ["Pop"], "exp-3017": ["News & Talk"], "exp-3022": ["Religious"], "exp-3023": ["Religious"], "exp-3025": ["World"], "exp-3050": ["Rock"], "exp-3056": ["Folk & World"], "exp-3062": ["Rock"], "exp-3077": ["Sports"], "exp-3097": ["Rock"], "exp-3101": ["Classical"], "exp-3119": ["Religious"], "exp-3121": ["Religious"], "exp-3122": ["News & Talk"], "exp-3129": ["News & Talk"], "exp-3130": ["News & Talk"], "exp-3131": ["News & Talk"], "exp-3133": ["News & Talk"], "exp-3134": ["Pop"], "exp-3139": ["News & Talk"], "exp-3148": ["Pop"], "exp-3152": ["News & Talk"], "exp-3161": ["Pop"], "exp-3164": ["Pop"], "exp-3167": ["Pop"], "exp-3216": ["News & Talk"], "exp-3241": ["Pop"], "exp-3266": ["Religious"], "exp-3270": ["Folk"], "exp-3278": ["Pop"], "exp-3282": ["News & Talk"], "exp-3287": ["Jazz"], "exp-3383": ["Latin"], "exp-3384": ["Latin"], "exp-3397": ["Pop"], "exp-3411": ["Rock"], "exp-3442": ["Electronic"], "exp-3444": ["News & Talk"], "exp-3463": ["Rock"], "exp-3466": ["News & Talk"], "exp-3556": ["Rock"], "exp-3847": ["Electronic"], "exp-3910": ["Soul"], "exp-3922": ["Religious"], "exp-4259": ["Folk"], "exp-4262": ["News & Talk"], "exp-4287": ["Pop"], "exp-4289": ["News & Talk"], "exp-4329": ["Pop"], "exp-4346": ["Latin"], "exp-4352": ["Pop"], "exp-4353": ["Rock"], "exp-4356": ["Folk & World"], "exp-4358": ["Religious"], "exp-4360": ["Electronic"], "exp-4361": ["Folk"], "exp-4366": ["Jazz"], "exp-4491": ["Pop"], "exp-4492": ["Pop"], "exp-4496": ["Pop"], "exp-4497": ["Pop"], "exp-4499": ["Jazz"], "exp-4502": ["Electronic"], "exp-4725": ["News & Talk"], "exp-4728": ["News & Talk"], "exp-4732": ["Funk"], "exp-4734": ["Religious"], "exp-4735": ["News & Talk"], "exp-4742": ["News & Talk"], "exp-4753": ["News & Talk"], "exp-4755": ["Pop"], "exp-4760": ["Country"], "exp-4815": ["News & Talk"], "exp-4842": ["Country"], "exp-4847": ["Electronic"], "exp-4848": ["News & Talk"], "exp-4849": ["Eclectic"], "exp-4858": ["Eclectic"], "exp-4879": ["News & Talk"], "exp-4888": ["Country"], "exp-4889": ["Electronic"], "exp-4892": ["Pop"], "exp-4900": ["News & Talk"], "exp-4911": ["Rock"], "exp-4912": ["Latin"], "exp-4913": ["Pop"], "exp-4916": ["News & Talk"], "exp-4917": ["Country"], "exp-4918": ["Rock"], "exp-4919": ["Country"], "exp-4920": ["Country"], "exp-4921": ["Country"], "exp-4923": ["News & Talk"], "exp-4924": ["News & Talk"], "exp-4927": ["Country"], "exp-4928": ["Country"], "exp-4929": ["Rock"], "exp-4930": ["Country"], "exp-4931": ["News & Talk"], "exp-4932": ["Country"], "exp-4933": ["News & Talk"], "exp-4935": ["Country"], "exp-4936": ["Religious"], "exp-4937": ["Country"], "exp-4938": ["Country"], "exp-4941": ["Country"], "exp-4942": ["Rock"], "exp-4944": ["Pop"], "exp-4945": ["News & Talk"], "exp-4946": ["Country"], "exp-4947": ["Rock"], "exp-4951": ["Country"], "exp-4952": ["Country"], "exp-4953": ["Country"], "exp-4954": ["Country"], "exp-4955": ["Rock"], "exp-4956": ["Country"], "exp-4958": ["Funk"], "exp-4969": ["Folk & World"], "exp-4978": ["Jazz"], "exp-5040": ["Country"], "exp-5042": ["Soul"], "exp-5043": ["News & Talk"], "exp-5048": ["News & Talk"], "exp-5053": ["Folk & World"], "exp-5054": ["2000s"], "exp-5055": ["90s"], "exp-5076": ["News & Talk"], "exp-5084": ["Jazz"], "exp-5104": ["Rock"], "exp-4369": ["News & Talk"], "exp-1722": ["Pop"], "exp-1611": ["Folk"], "exp-2147": ["Rock"], "exp-2166": ["News & Talk"], "exp-2967": ["News & Talk"], "exp-68": ["Pop"], "exp-71": ["Classical"], "exp-87": ["Country"], "exp-89": ["Classical"], "exp-133": ["Pop"], "exp-156": ["Rap"], "exp-163": ["Country"], "exp-173": ["Sports"], "exp-276": ["Rock"], "exp-281": ["Country"], "exp-294": ["News & Talk"], "exp-295": ["Country"], "exp-298": ["Rock"], "exp-300": ["Rock"], "exp-301": ["Country"], "exp-302": ["Country"], "exp-304": ["Country"], "exp-305": ["News & Talk"], "exp-306": ["Country"], "exp-321": ["Country"], "exp-330": ["Country"], "exp-331": ["Country"], "exp-332": ["Country"], "exp-370": ["News & Talk"], "exp-519": ["Religious"], "exp-628": ["Rock"], "exp-682": ["Country"], "exp-695": ["Electronic"], "exp-697": ["Electronic"], "exp-914": ["Rock"], "exp-915": ["Pop"], "exp-1321": ["News & Talk"], "exp-1365": ["Rock"], "exp-1711": ["Blues"], "exp-1713": ["Funk"], "exp-1714": ["Jazz"], "exp-1715": ["Electronic"], "exp-1810": ["News & Talk"], "exp-1864": ["Religious"], "exp-1867": ["News & Talk"], "exp-1969": ["News & Talk"], "exp-2007": ["Classical"], "exp-2008": ["Classical"], "exp-2009": ["Classical"], "exp-2025": ["News & Talk"], "exp-2026": ["News & Talk"], "exp-2039": ["Eclectic"], "exp-2063": ["News & Talk"], "exp-2086": ["Pop"], "exp-2115": ["News & Talk"], "exp-2116": ["News & Talk"], "exp-2117": ["News & Talk"], "exp-2118": ["News & Talk"], "exp-2123": ["News & Talk"], "exp-2139": ["News & Talk"], "exp-2148": ["News & Talk"], "exp-2158": ["News & Talk"], "exp-2168": ["Eclectic"], "exp-2170": ["News & Talk"], "exp-2172": ["News & Talk"], "exp-2200": ["News & Talk"], "exp-2313": ["Pop"], "exp-2425": ["Religious"], "exp-2524": ["News & Talk"], "exp-2531": ["Religious"], "exp-2532": ["Religious"], "exp-2559": ["Religious"], "exp-2604": ["Eclectic"], "exp-2638": ["Religious"], "exp-2671": ["Religious"], "exp-2864": ["News & Talk"], "exp-2908": ["Pop"], "exp-2963": ["Sports"], "exp-4348": ["Eclectic"], "exp-4757": ["Religious"], "exp-4791": ["News & Talk"], "exp-5008": ["News & Talk"], "exp-5010": ["News & Talk"], "exp-5039": ["Pop"], "exp-5041": ["Electronic"], "exp-5099": ["News & Talk"], "exp-374": ["Pop"], "exp-74": ["News & Talk"], "exp-1588": ["Pop"], "exp-4752": ["News & Talk"], "exp-2990": ["News & Talk"], "exp-293": ["Sports"], "exp-1354": ["Classical"], "exp-65": ["News & Talk"], "exp-70": ["News & Talk"], "exp-75": ["News & Talk"], "exp-86": ["News & Talk"], "exp-131": ["Rock"], "exp-137": ["News & Talk"], "exp-138": ["News & Talk"], "exp-153": ["Rock"], "exp-164": ["Folk"], "exp-205": ["Rock"], "exp-325": ["Rock"], "exp-333": ["Soul"], "exp-359": ["News & Talk"], "exp-364": ["Religious"], "exp-365": ["Religious"], "exp-369": ["News & Talk"], "exp-426": ["Latin"], "exp-532": ["News & Talk"], "exp-589": ["News & Talk"], "exp-597": ["News & Talk"], "exp-649": ["Religious"], "exp-650": ["Sports"], "exp-950": ["Funk"], "exp-1047": ["Rock"], "exp-1069": ["Pop"], "exp-1077": ["Folk"], "exp-1109": ["Religious"], "exp-1111": ["Religious"], "exp-1115": ["Religious"], "exp-1141": ["Religious"], "exp-1143": ["News & Talk"], "exp-1145": ["Religious"], "exp-1155": ["Religious"], "exp-1158": ["Eclectic"], "exp-1181": ["Religious"], "exp-1202": ["Eclectic"], "exp-1209": ["Religious"], "exp-1210": ["Religious"], "exp-1223": ["Reggae"], "exp-1224": ["Sports"], "exp-1235": ["Religious"], "exp-1359": ["News & Talk"], "exp-1425": ["Pop"], "exp-1570": ["Folk & World"], "exp-1584": ["Classical"], "exp-1585": ["Classical"], "exp-1710": ["Country"], "exp-1993": ["Pop"], "exp-1994": ["Pop"], "exp-1995": ["Pop"], "exp-1996": ["Pop"], "exp-1997": ["Pop"], "exp-1998": ["Pop"], "exp-1999": ["Pop"], "exp-2000": ["Pop"], "exp-2032": ["Religious"], "exp-2035": ["Rock"], "exp-2037": ["News & Talk"], "exp-2038": ["Sports"], "exp-2052": ["Classical"], "exp-2055": ["Rock"], "exp-2059": ["Rock"], "exp-2061": ["News & Talk"], "exp-2064": ["Classical"], "exp-2069": ["Rock"], "exp-2087": ["Latin"], "exp-2090": ["Pop"], "exp-2124": ["Folk & World"], "exp-2140": ["News & Talk"], "exp-2141": ["News & Talk"], "exp-2145": ["News & Talk"], "exp-2150": ["News & Talk"], "exp-2153": ["Country"], "exp-2159": ["Sports"], "exp-2160": ["Hip-Hop"], "exp-2165": ["Rock"], "exp-2177": ["News & Talk"], "exp-2212": ["Pop"], "exp-2294": ["Country"], "exp-2414": ["Eclectic"], "exp-2441": ["Religious"], "exp-2442": ["Religious"], "exp-2443": ["Religious"], "exp-2444": ["Religious"], "exp-2448": ["Religious"], "exp-2449": ["Religious"], "exp-2523": ["News & Talk"], "exp-2822": ["News & Talk"], "exp-3088": ["Country"], "exp-3137": ["News & Talk"], "exp-3138": ["News & Talk"], "exp-3146": ["Sports"], "exp-3280": ["Classical"], "exp-3389": ["Pop"], "exp-4283": ["Classical"], "exp-4315": ["Religious"], "exp-4332": ["Rock"], "exp-4861": ["Pop"], "exp-4869": ["News & Talk"], "exp-4895": ["Country"], "exp-4922": ["News & Talk"], "exp-4962": ["Pop"], "exp-4979": ["Classical"], "exp-5044": ["Country"], "exp-5088": ["Religious"], "exp-9273": ["Alternative", "Dance", "Electronic", "Indie", "Jazz", "Lounge", "Metal", "Rock"], "exp-7705": ["Comedy", "Drum & Bass", "Electronic", "Hip-Hop", "House", "News & Talk"], "exp-7341": ["House", "Jazz", "News & Talk", "Reggae", "Rock", "Sports"], "exp-8391": ["Dance", "Disco", "Funk", "Pop", "Soul"], "exp-7635": ["2000s", "90s", "Cumbia", "Pop", "Rock"], "exp-8284": ["Blues", "Country", "Pop", "Rock", "Schlager"], "exp-8638": ["Ambient", "Chillout", "Classical", "Jazz", "Lounge"], "exp-7727": ["Christian", "Gospel", "Hits & Charts", "Pop", "Worship"], "exp-11091": ["80s", "90s", "News & Talk", "Oldies", "Pop"], "exp-6101": ["90s", "Disco Polo", "Jazz", "Pop", "Rock"], "exp-5201": ["Americana", "Blues", "Folk", "Indie", "Soul"], "exp-7340": ["Dance", "Latin", "Pop", "R&B"], "exp-5270": ["Country", "EDM", "Rock", "Trance"], "exp-6399": ["Funk", "Jazz", "Rock", "Soul"], "exp-9711": ["Classical", "Country", "Instrumental", "Jazz"], "exp-10729": ["Latin", "Reggae", "Salsa", "Urban"], "exp-8523": ["2000s", "70s", "80s", "90s"], "exp-7406": ["2000s", "80s", "90s", "Hits & Charts"], "exp-9226": ["Blues", "Classical", "Jazz", "World"], "exp-7151": ["Downtempo", "Electronic", "Indie"], "exp-8828": ["Jazz", "Pop", "Rock"], "exp-8916": ["Ambient", "Jazz", "Pop"], "exp-5309": ["Classical", "Oldies", "Spoken Word"], "exp-6422": ["Jazz", "Pop", "Rock"], "exp-5513": ["Hip-Hop", "Rock", "News & Talk"], "exp-6431": ["Dance", "Pop", "Rock"], "exp-6599": ["Dance", "Pop", "Rock"], "exp-7108": ["Oldies", "Pop", "Rock"], "exp-7963": ["Jazz", "News & Talk", "Pop"], "exp-10708": ["Classical", "Experimental", "News & Talk"], "exp-8397": ["Folk", "Greek Pop", "Rock"], "exp-5493": ["Jazz", "Pop", "Urban"], "exp-7517": ["Sports", "News & Talk", "Progressive"], "exp-5895": ["Christian", "News & Talk", "Religious"], "exp-5287": ["Hip-Hop", "News & Talk"], "exp-7100": ["Pop", "Hits & Charts"], "exp-7831": ["Chillout", "Country"], "exp-5687": ["News & Talk", "Pop"], "exp-5719": ["Folk", "Pop"], "exp-7279": ["News & Talk", "Pop"], "exp-10490": ["Pop", "Rock"], "exp-5863": ["News & Talk", "Pop"], "exp-7660": ["Pop", "Pop Rock"], "exp-7806": ["Funk", "Jazz"], "exp-7993": ["Hip-Hop", "Urban"], "exp-8971": ["Christian", "News & Talk"], "exp-9009": ["Folk", "Pop"], "exp-8913": ["90s", "Hits & Charts"], "exp-10703": ["Adult Contemporary", "Oldies"], "exp-6374": ["80s", "90s"], "exp-8593": ["House", "Rap"], "exp-8659": ["70s", "80s"], "exp-5221": ["80s", "Oldies"], "exp-5765": ["News & Talk", "Pop"], "exp-7048": ["80s", "90s"], "exp-5691": ["Christmas"], "exp-6469": ["Adult Contemporary"], "exp-7207": ["Adult Contemporary"], "exp-7292": ["Experimental"], "exp-7786": ["Dubstep"], "exp-7977": ["Oldies"], "exp-8026": ["Adult Contemporary"], "exp-8316": ["Schlager"], "exp-8317": ["Volksmusik"], "exp-8371": ["Hits & Charts"], "exp-9027": ["Lo-Fi"], "exp-10501": ["Grunge"], "exp-8362": ["Oldies"], "exp-5220": ["Christmas"], "exp-5279": ["Lounge"], "exp-5289": ["Electronic"], "exp-5314": ["Hits & Charts"], "exp-5315": ["Experimental"], "exp-5322": ["Schlager"], "exp-5323": ["80s"], "exp-5597": ["Oldies"], "exp-5776": ["Christmas"], "exp-6094": ["Adult Contemporary"], "exp-6520": ["Love Songs"], "exp-6541": ["Oldies"], "exp-6560": ["Oldies"], "exp-6577": ["K-Pop"], "exp-7127": ["Hits & Charts"], "exp-7129": ["80s"], "exp-7130": ["90s"], "exp-7131": ["Oldies"], "exp-7132": ["Schlager"], "exp-7328": ["Anime"], "exp-7344": ["Chillout"], "exp-7722": ["Rock"], "exp-7736": ["Amapiano"], "exp-7740": ["Disco"], "exp-7742": ["Lounge"], "exp-7768": ["Comedy"], "exp-7826": ["90s"], "exp-8043": ["Instrumental"], "exp-8182": ["80s"], "exp-8401": ["Oldies"], "exp-8436": ["90s"], "exp-8639": ["Classical"], "exp-8808": ["Hits & Charts"], "exp-8813": ["80s"], "exp-8814": ["Lounge"], "exp-8848": ["News & Talk"], "exp-8907": ["Oldies"], "exp-8954": ["Comedy"], "exp-8955": ["Comedy"], "exp-8956": ["Comedy"], "exp-8974": ["Oldies"], "exp-8975": ["Lo-Fi"], "exp-9110": ["90s"], "exp-10410": ["Urban"], "exp-10685": ["Psychedelic"], "exp-10782": ["Oldies"], "exp-10742": ["Oldies"], "exp-8462": ["Spoken Word"], "exp-7104": ["Adult Contemporary"], "exp-5202": ["Oldies"], "exp-5429": ["Christmas"], "exp-5525": ["News & Talk"], "exp-5532": ["Disco"], "exp-5605": ["Comedy"], "exp-5606": ["Oldies"], "exp-5668": ["Oldies"], "exp-5670": ["Lounge"], "exp-5671": ["Chillout"], "exp-5717": ["Comedy"], "exp-5740": ["Oldies"], "exp-5757": ["Christmas"], "exp-5801": ["Oldies"], "exp-5813": ["Oldies"], "exp-5886": ["Hip-Hop"], "exp-5888": ["Lo-Fi"], "exp-5889": ["Hip-Hop"], "exp-5963": ["Adult Contemporary"], "exp-5964": ["Adult Contemporary"], "exp-5965": ["Adult Contemporary"], "exp-5981": ["Instrumental"], "exp-5991": ["1930s"], "exp-5992": ["1940s"], "exp-5994": ["60s"], "exp-5995": ["70s"], "exp-6054": ["Adult Contemporary"], "exp-6127": ["Disco"], "exp-6129": ["Christmas"], "exp-6130": ["Hits & Charts"], "exp-6133": ["Oldies"], "exp-6135": ["80s"], "exp-6136": ["90s"], "exp-6140": ["Oldies"], "exp-6141": ["Hits & Charts"], "exp-6142": ["Hits & Charts"], "exp-6213": ["Oldies"], "exp-6245": ["Lounge"], "exp-6246": ["New Wave"], "exp-6275": ["Oldies"], "exp-6282": ["Oldies"], "exp-6314": ["80s"], "exp-6427": ["Hits & Charts"], "exp-6438": ["80s"], "exp-6454": ["Pop Rock"], "exp-6462": ["80s"], "exp-6474": ["Anime"], "exp-6515": ["Anime"], "exp-6548": ["Oldies"], "exp-6555": ["Christmas"], "exp-6949": ["80s"], "exp-6951": ["Electro"], "exp-6956": ["Disco"], "exp-7025": ["K-Pop"], "exp-7072": ["80s"], "exp-7077": ["Hits & Charts"], "exp-7144": ["Party"], "exp-7232": ["Chillout"], "exp-7293": ["80s"], "exp-7361": ["Hits & Charts"], "exp-7746": ["Spoken Word"], "exp-7749": ["Chillout"], "exp-7767": ["Psychedelic"], "exp-7820": ["Spoken Word"], "exp-7821": ["Spoken Word"], "exp-7860": ["Christmas"], "exp-7896": ["Sertanejo"], "exp-7916": ["Oldies"], "exp-7922": ["K-Pop"], "exp-7991": ["Oldies"], "exp-7992": ["Indie"], "exp-8018": ["Oldies"], "exp-8082": ["Hits & Charts"], "exp-8147": ["Oldies"], "exp-8185": ["90s"], "exp-8186": ["Party"], "exp-8250": ["80s"], "exp-8271": ["Hits & Charts"], "exp-8350": ["Hits & Charts"], "exp-8476": ["Ballads"], "exp-8655": ["Christmas"], "exp-9008": ["Lo-Fi"], "exp-9026": ["Oldies"], "exp-9229": ["Schlager"], "exp-9741": ["Oldies"], "exp-9781": ["Oldies"], "exp-9800": ["Spoken Word"], "exp-10393": ["2000s"], "exp-10394": ["2010s"], "exp-10395": ["60s"], "exp-10396": ["70s"], "exp-10397": ["80s"], "exp-10398": ["90s"], "exp-10441": ["Hits & Charts"], "exp-10557": ["1940s"], "exp-10560": ["1940s"], "exp-10561": ["1940s"], "exp-10562": ["1940s"], "exp-10563": ["1940s"], "exp-10566": ["80s"], "exp-10581": ["1940s"], "exp-10582": ["Christmas"], "exp-10584": ["1940s"], "exp-10589": ["Christmas"], "exp-10594": ["1940s"], "exp-10595": ["1940s"], "exp-10596": ["1940s"], "exp-10597": ["1940s"], "exp-10699": ["Schlager"], "exp-10733": ["Blues"], "exp-10756": ["Oldies"], "exp-10784": ["Adult Contemporary"], "exp-10823": ["60s"], "exp-10827": ["Hits & Charts"], "exp-10881": ["Urban"], "exp-10932": ["Christmas"], "exp-10940": ["2000s"], "exp-10941": ["African Music"], "exp-10942": ["African Music"], "exp-10943": ["African Music"], "exp-10944": ["African Music"], "exp-10945": ["African Music"], "exp-10946": ["African Music"], "exp-10947": ["African Music"], "exp-11009": ["Oldies"], "exp-11010": ["Podcast"], "exp-11076": ["Hits & Charts"], "exp-11097": ["Hits & Charts"], "exp-10728": ["Vallenato"], "exp-5150": ["Adult Contemporary"], "exp-5152": ["Adult Contemporary"], "exp-5153": ["Adult Contemporary"], "exp-5328": ["African Music"], "exp-5437": ["Comedy"], "exp-5478": ["Spoken Word"], "exp-5614": ["Psychedelic"], "exp-5615": ["Psychedelic"], "exp-5884": ["Oldies"], "exp-6357": ["Classic Rock"], "exp-7387": ["Adult Contemporary"], "exp-7575": ["Chillout"], "exp-10736": ["Adult Contemporary"], "exp-10737": ["Adult Contemporary"], "exp-5203": ["80s"], "exp-5893": ["Hits & Charts"], "exp-5374": ["Country"], "exp-6123": ["Hits & Charts"], "exp-6307": ["Adult Contemporary"], "exp-6308": ["Oldies"], "exp-6340": ["Adult Contemporary"], "exp-6356": ["Oldies"], "exp-6364": ["Adult Contemporary"], "exp-6989": ["Dangdut"], "exp-7136": ["Oldies"], "exp-7263": ["Oldies"], "exp-7306": ["Hits & Charts"], "exp-7448": ["Pop Rock"], "exp-7464": ["Classical"], "exp-7468": ["Vallenato"], "exp-7576": ["Adult Contemporary"], "exp-7679": ["80s"], "exp-7680": ["70s"], "exp-7681": ["Hits & Charts"], "exp-7872": ["Rare Groove"], "exp-8295": ["Schlager"], "exp-8539": ["Hits & Charts"], "exp-8550": ["Hits & Charts"], "exp-8551": ["Hits & Charts"], "exp-10634": ["Oldies"], "exp-10919": ["Disco Polo"], "exp-1813": ["Ambient", "Disco", "Electro", "Electronic", "Hip-Hop", "House", "Reggae", "Techno"], "exp-1758": ["Ambient", "Electro", "Electronic", "Experimental", "Hip-Hop", "Jazz", "World"], "exp-946": ["70s", "80s", "Disco", "Funk", "Jazz", "Rare Groove", "Soul"], "exp-3006": ["60s", "70s", "80s", "Motown", "Oldies", "R&B", "Soul"], "exp-574": ["Techno", "EDM", "Electronic", "Latin", "Trance"], "exp-2651": ["Blues", "Pop", "Pop Rock", "Rock", "Soul"], "exp-2114": ["Classic Rock", "80s", "Oldies", "Pop", "Rock"], "exp-2285": ["Christian", "Gospel", "News & Talk", "Religious"], "exp-1351": ["Dance", "Latin", "Pop", "Hits & Charts"], "exp-1569": ["Jazz", "Pop", "Rock", "Eclectic"], "exp-2998": ["Pop", "Pop Rock", "Rock", "Soft Rock"], "exp-1286": ["Pop", "Pop Rock", "Hits & Charts"], "exp-3084": ["Dance", "Pop", "Hits & Charts"], "exp-4957": ["Christian", "News & Talk", "Religious"], "exp-5085": ["Blues", "Folk", "Rock"], "exp-3007": ["Chillout", "News & Talk", "Pop"], "exp-2894": ["Christian", "Gospel", "Religious"], "exp-1571": ["Alternative", "Podcast", "Rock"], "exp-1031": ["Folk", "Pop"], "exp-2813": ["Dance", "Pop"], "exp-1651": ["Folk", "News & Talk"], "exp-1735": ["Folk", "Pop"], "exp-2880": ["Alternative", "Rock"], "exp-4375": ["Sports", "News & Talk"], "exp-4915": ["Folk", "Pop"], "exp-4908": ["Pop", "Latin"], "exp-279": ["Christian", "Religious"], "exp-1021": ["Christian", "Religious"], "exp-1577": ["Dangdut", "Pop"], "exp-3923": ["News & Talk", "Sports"], "exp-2804": ["Pop"], "exp-3905": ["News & Talk"], "exp-3925": ["Classical"], "exp-3926": ["Classical"], "exp-4960": ["Eclectic"], "exp-5049": ["News & Talk"], "exp-1474": ["Pop"], "exp-1872": ["Rock"], "exp-2974": ["Eclectic"], "exp-353": ["News & Talk"], "exp-511": ["Country"], "exp-570": ["Folk & World"], "exp-1309": ["Rock"], "exp-1367": ["Pop"], "exp-1475": ["Pop"], "exp-1817": ["News & Talk"], "exp-1884": ["Pop"], "exp-2024": ["Eclectic"], "exp-2185": ["Sports"], "exp-2916": ["News & Talk"], "exp-2927": ["News & Talk"], "exp-3011": ["Country"], "exp-3220": ["Rock"], "exp-3468": ["Electronic"], "exp-4292": ["Pop"], "exp-4300": ["News & Talk"], "exp-4351": ["Sports"], "exp-4748": ["Country"], "exp-4749": ["Pop"], "exp-4750": ["Classical"], "exp-317": ["Jazz"], "exp-4335": ["News & Talk"], "exp-66": ["Classical"], "exp-140": ["Soul"], "exp-5034": ["Classical"], "exp-5013": ["News & Talk"], "exp-340": ["News & Talk"], "exp-715": ["Sports"], "exp-716": ["Sports"], "exp-1450": ["Religious"], "exp-1581": ["Folk & World"], "exp-2062": ["News & Talk"], "exp-2157": ["News & Talk"], "exp-4264": ["News & Talk"], "exp-5036": ["News & Talk"], "exp-5037": ["News & Talk"], "exp-9805": ["80s", "90s", "News & Talk", "Pop"], "exp-7956": ["Pop", "Rock", "News & Talk"], "exp-8307": ["Schlager"], "exp-8034": ["Experimental"], "exp-10948": ["Schlager"], "exp-6376": ["Hits & Charts"], "exp-6442": ["60s"], "exp-6445": ["90s"], "exp-6446": ["70s"], "exp-6448": ["Lounge"], "exp-6538": ["Oldies"], "exp-7415": ["Hits & Charts"], "exp-7465": ["Oldies"], "exp-7949": ["Spoken Word"], "exp-10442": ["Love Songs"], "exp-10754": ["Blues"], "exp-11006": ["90s"]})
