"""Metadata-only SQLite importer and filters for the private beta taxonomy review.

This never uses the playable catalog schema and never copies a stream endpoint.
"""
from __future__ import annotations

import argparse
from collections import defaultdict
from contextlib import closing
from hashlib import file_digest
import json
from pathlib import Path
import re
import sqlite3
from tempfile import TemporaryDirectory
from urllib.parse import urlsplit

from .catalog import fts_query
from .text import clean_text

FORMATS = ('music','news','talk','sports','religious','culture','mixed','unknown')
FACETS = {
    'music_genres': ('classical','country','electronic','folk-world','gospel','hip-hop-rnb','jazz','latin','pop','reggae','rock','soul-funk-blues'),
    'topics': ('news','local-news','community','interviews','politics','education','sports','religion','culture'),
    'programming_styles': ('eclectic','variety','freeform'),
}
NEWS_TAGS = {'all news','all-news','24 hour news','24/7 news','news radio','noticias 24 horas','continuous news'}
TALK_TAGS = {'talk','talkback','talk radio','spoken word','radio hablada','interviews','interview','conversation'}
MUSIC_TAGS = {'music','various music','christian music','pop music','classic hits','brazilian music','mpb','música','musica','música popular brasileira'}
SCHEMA = '''
CREATE TABLE manifest (key TEXT PRIMARY KEY, value TEXT NOT NULL);
CREATE TABLE entries (
    id INTEGER PRIMARY KEY, source TEXT NOT NULL, source_id TEXT NOT NULL, name TEXT NOT NULL, country TEXT NOT NULL,
    language TEXT NOT NULL, format TEXT NOT NULL, original_format TEXT NOT NULL, evidence TEXT NOT NULL,
    reason TEXT NOT NULL, evidence_url TEXT NOT NULL, UNIQUE(source,source_id)
);
CREATE TABLE labels (
    entry_id INTEGER NOT NULL REFERENCES entries(id), facet TEXT NOT NULL, label TEXT NOT NULL,
    PRIMARY KEY (entry_id,facet,label)
);
CREATE INDEX entries_by_format ON entries(format,id);
CREATE INDEX labels_lookup ON labels(facet,label,entry_id);
CREATE VIRTUAL TABLE review_fts USING fts5(name,country,language, tokenize='unicode61 remove_diacritics 2');
'''


def revised_format(original: str, evidence: str, tags: str, genres: tuple[str, ...]) -> tuple[str,str,str]:
    """Treat a general news tag as a topic, not proof of a news-first station."""
    if evidence == 'first_party_stored':
        return original, evidence, 'Stored broadcaster identity'
    if original != 'news':
        return original, evidence, 'Existing pilot label'
    raw_tags = {t.strip().casefold() for t in (tags or '').split(',')}
    if genres or raw_tags & MUSIC_TAGS:
        return 'mixed', 'directory_hint', 'Music and news signals; review programming mix'
    if raw_tags & NEWS_TAGS:
        return 'news', 'directory_hint', 'Explicit news-first source tag'
    if raw_tags & TALK_TAGS:
        return 'talk', 'directory_hint', 'Spoken programming tags; news retained as a topic'
    return 'unknown', 'unknown', 'News tag alone does not establish a primary format'


def _read_only(path: Path) -> sqlite3.Connection:
    db = sqlite3.connect(path.resolve(strict=True).as_uri()+'?mode=ro', uri=True)
    db.row_factory = sqlite3.Row
    db.execute('PRAGMA trusted_schema=OFF')
    db.execute('PRAGMA query_only=ON')
    return db


def import_pilot(pilot: Path, target: Path, *, expected: int = 500, qa: Path | None = None) -> None:
    """Write a new review DB atomically; refuse to overwrite a database."""
    if target.exists() or pilot.resolve() == target.resolve():
        raise ValueError('Refusing to overwrite an existing database')
    with pilot.open('rb') as f:
        input_hash = file_digest(f, 'sha256').hexdigest()
    overrides = {}
    if qa:
        for r in json.loads(qa.read_bytes()):
            seq = r['sequence']
            url = urlsplit(r['evidence_url'])
            if seq in overrides or r['format'] not in FORMATS or url.scheme != 'https' or not url.hostname or url.username or url.password:
                raise ValueError('Invalid publisher review record')
            overrides[seq] = r
    with TemporaryDirectory(prefix='.category-import-', dir=target.parent) as tmp:
        staging = Path(tmp)/'staged.sqlite'
        with closing(_read_only(pilot)) as source, closing(sqlite3.connect(staging)) as dest, dest:
            source.execute('BEGIN')
            rows = source.execute('SELECT sequence,source,source_id,name,country_code,language,format_proposed,format_evidence,tags_raw FROM pilot ORDER BY sequence').fetchall()
            if len(rows) != expected or [r['sequence'] for r in rows] != list(range(1,expected+1)):
                raise ValueError('Unexpected pilot row count or sequence')
            ids = {(r['source'],r['source_id']):r['sequence'] for r in rows}
            if len(ids) != expected or not all(all(k) for k in ids):
                raise ValueError('Missing or duplicate source identity')
            labels = defaultdict(list)
            for f in source.execute('SELECT source,source_id,facet,value FROM facet ORDER BY source,source_id,facet,value'):
                entry_id = ids.get((f['source'],f['source_id']))
                if entry_id is None or f['value'] not in FACETS.get(f['facet'],()):
                    raise ValueError('Invalid pilot facet')
                labels[entry_id].append((f['facet'],f['value']))
            if not set(overrides) <= set(ids.values()):
                raise ValueError('Publisher review identity not in pilot')
            dest.execute('PRAGMA foreign_keys=ON')
            dest.executescript(SCHEMA)
            for r in rows:
                seq = r['sequence']
                name = clean_text(r['name'])
                language = clean_text(r['language'] or '')
                country = r['country_code']
                if not name or not re.fullmatch('[A-Z]{2}',country) or r['format_proposed'] not in FORMATS:
                    raise ValueError('Invalid station metadata')
                fmt,evidence,reason = revised_format(r['format_proposed'],r['format_evidence'],r['tags_raw'],tuple(v for k,v in labels[seq] if k=='music_genres'))
                url = ''
                if seq in overrides:
                    review = overrides[seq]
                    if (review['source'],review['source_id']) != (r['source'],r['source_id']):
                        raise ValueError('Publisher review identity mismatch')
                    fmt,evidence,reason,url = review['format'],'publisher-spot-check',review['note'],review['evidence_url']
                dest.execute('INSERT INTO entries (id,source,source_id,name,country,language,format,original_format,evidence,reason,evidence_url) VALUES (?,?,?,?,?,?,?,?,?,?,?)',
                             (seq,r['source'],r['source_id'],name,country,language,fmt,r['format_proposed'],evidence,reason,url))
                dest.executemany('INSERT INTO labels (entry_id,facet,label) VALUES (?,?,?)',((seq,k,v) for k,v in labels[seq]))
                dest.execute('INSERT INTO review_fts (rowid,name,country,language) VALUES (?,?,?,?)',(seq,name,country,language))
            dest.executemany('INSERT INTO manifest (key,value) VALUES (?,?)', [('schema','1'),('scope','metadata-only'),('input_sha256',input_hash),('count',str(expected))])
            if dest.execute('PRAGMA integrity_check').fetchall() != [('ok',)] or dest.execute('PRAGMA foreign_key_check').fetchall():
                raise ValueError('SQLite validation failed')
            if dest.execute('SELECT count(*) FROM entries JOIN review_fts ON entries.id=review_fts.rowid').fetchone() != (expected,):
                raise ValueError('Missing search index entries')
        with pilot.open('rb') as f:
            if file_digest(f,'sha256').hexdigest() != input_hash:
                raise ValueError('Pilot changed during import')
        target.hardlink_to(staging)  # Atomic, fails if the destination raced into existence.


class ReviewCatalog:
    def __init__(self, path: Path):
        self.db = _read_only(path)
        try:
            manifest = dict(self.db.execute('SELECT key,value FROM manifest'))
            if manifest.get('schema') != '1' or manifest.get('scope') != 'metadata-only':
                raise ValueError('Not a Frequenz metadata review database')
            # Select known fields only; the UI has no station playback dependency.
            self.formats = tuple(r[0] for r in self.db.execute('SELECT DISTINCT format FROM entries ORDER BY 1'))
            self.facets = {k:tuple(r[0] for r in self.db.execute('SELECT DISTINCT label FROM labels WHERE facet=? ORDER BY 1',(k,))) for k in FACETS}
        except Exception:
            self.db.close()
            raise

    def __enter__(self):
        return self

    def __exit__(self, *_):
        self.db.close()

    def search(self, text: str = '', *, format_: str = '', genre: str = '', topic: str = '', style: str = '', limit: int = 50, offset: int = 0):
        params = []
        clauses = []
        if query := fts_query(text[:200]):
            clauses.append('e.id IN (SELECT rowid FROM review_fts WHERE review_fts MATCH ?)')
            params.append(query)
        if format_:
            clauses.append('e.format=?')
            params.append(format_)
        for kind, label in zip(FACETS,(genre,topic,style)):
            if label:
                clauses.append('EXISTS (SELECT 1 FROM labels l WHERE l.entry_id=e.id AND l.facet=? AND l.label=?)')
                params.extend((kind,label))
        where = ' WHERE '+' AND '.join(clauses) if clauses else ''
        count = self.db.execute('SELECT count(*) FROM entries e'+where,params).fetchone()[0]
        rows = self.db.execute('''SELECT e.id,e.name,e.country,e.language,e.format,e.original_format,e.evidence,e.reason,e.evidence_url,
          (SELECT group_concat(facet || ':' || label, '|') FROM labels WHERE entry_id=e.id) AS tags
          FROM entries e'''+where+' ORDER BY e.name COLLATE NOCASE,e.id LIMIT ? OFFSET ?',
          (*params,max(1,min(100,limit)),max(0,offset))).fetchall()
        return count, rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('pilot',type=Path)
    parser.add_argument('target',type=Path)
    parser.add_argument('--qa',type=Path)
    args = parser.parse_args()
    import_pilot(args.pilot,args.target,qa=args.qa)
    with ReviewCatalog(args.target) as catalog:
        print(f'Imported {catalog.search()[0]} metadata-only review entries into {args.target}')


if __name__ == '__main__':
    main()
