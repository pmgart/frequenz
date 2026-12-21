import json
import sqlite3

import pytest

from frequenzradio.category_review import ReviewCatalog, import_pilot, revised_format


def test_generic_news_bulletins_are_not_enough():
    assert revised_format('news', 'directory_hint', 'local news,pop music', ('pop',))[0] == 'mixed'
    assert revised_format('news', 'directory_hint', 'local news', ())[0] == 'unknown'
    assert revised_format('news', 'directory_hint', 'news,talkback', ())[0] == 'talk'
    assert revised_format('news', 'directory_hint', 'all news', ())[0] == 'news'
    assert revised_format('news', 'first_party_stored', 'local news', ())[0] == 'news'


def fixture_pilot(tmp_path):
    pilot = tmp_path / 'pilot.sqlite'
    with sqlite3.connect(pilot) as db:
        db.executescript('''CREATE TABLE pilot (sequence, source, source_id, name, country_code, language,
            format_proposed, format_evidence, tags_raw, stream_url);
            CREATE TABLE facet (source, source_id, facet, value);''')
        db.executemany('INSERT INTO pilot VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)', [
            (1, 'source', '1', 'Écho Jazz', 'SE', 'sv', 'news', 'directory_hint', 'local news,jazz', 'https://never.invalid/1'),
            (2, 'source', '2', 'News Brief', 'GB', 'en', 'news', 'directory_hint', 'news', 'https://never.invalid/2'),
            (3, 'source', '3', 'Só Música', 'BR', 'pt', 'music', 'directory_hint', 'jazz', 'https://never.invalid/3'),
        ])
        db.executemany('INSERT INTO facet VALUES (?, ?, ?, ?)', [
            ('source', '1', 'music_genres', 'jazz'), ('source', '3', 'music_genres', 'jazz'),
            ('source', '1', 'topics', 'local-news'), ('source', '1', 'programming_styles', 'eclectic'),
        ])
    return pilot


def test_metadata_import_is_searchable_and_never_contains_stream_urls(tmp_path):
    pilot = fixture_pilot(tmp_path)
    target = tmp_path / 'review.sqlite'
    import_pilot(pilot, target, expected=3)
    assert b'https://never.invalid' not in target.read_bytes()
    with ReviewCatalog(target) as db:
        assert db.search()[0] == 3
        assert [r['name'] for r in db.search('echo', format_='mixed', genre='jazz', topic='local-news', style='eclectic')[1]] == ['Écho Jazz']
        assert db.search(format_='music', genre='jazz')[0] == 1
        assert db.search(limit=1, offset=1)[0] == 3
        assert db.search('none')[0] == 0
        assert db.search('news')[1][0]['format'] == 'unknown'


def test_failed_import_leaves_no_database(tmp_path):
    pilot = fixture_pilot(tmp_path)
    target = tmp_path / 'review.sqlite'
    with pytest.raises(ValueError, match='count'):
        import_pilot(pilot, target, expected=500)
    assert not target.exists()


def test_qa_patch_is_bound_to_source_identity_and_applied_with_provenance(tmp_path):
    pilot = fixture_pilot(tmp_path)
    target = tmp_path / 'review.sqlite'
    qa = tmp_path / 'qa.json'
    qa.write_text(json.dumps([{'sequence': 2, 'source': 'source', 'source_id': '2', 'format': 'talk',
        'evidence_url': 'https://publisher.example/listen', 'note': 'Published spoken programming'}]))
    import_pilot(pilot, target, expected=3, qa=qa)
    with ReviewCatalog(target) as db:
        row, = db.search(format_='talk')[1]
        assert row['original_format'] == 'news' and row['evidence'] == 'publisher-spot-check'
        assert row['evidence_url'] == 'https://publisher.example/listen'
    qa.write_text(qa.read_text().replace('"source_id": "2"', '"source_id": "3"'))
    with pytest.raises(ValueError, match='identity'):
        import_pilot(pilot, tmp_path / 'other.sqlite', expected=3, qa=qa)
