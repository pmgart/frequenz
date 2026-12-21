import os
import sqlite3
import subprocess
import sys

import pytest
from test_category_review import fixture_pilot

from frequenzradio.category_review import import_pilot


def test_native_preview_filters_and_recovers_without_a_player(tmp_path):
    if not os.environ.get('DISPLAY'):
        pytest.skip('needs a GTK display')
    path = tmp_path / 'review.sqlite'
    pilot = fixture_pilot(tmp_path)
    with sqlite3.connect(pilot) as db:
        db.execute("UPDATE pilot SET name='Écho & Jazz' WHERE sequence=1")
        db.execute("INSERT INTO facet VALUES ('source','1','music_genres','hip-hop-rnb')")
    import_pilot(pilot, path, expected=3)
    code = '''
from gi.repository import Gio, GLib
from frequenzradio.app import FrequenzApp
app = FrequenzApp()
app.set_flags(Gio.ApplicationFlags.NON_UNIQUE)
assert app.get_application_id() == 'se.laps.Frequenz.Beta.CategoryReview'
assert app.register(None)
app.activate()
w = app.window
assert w.get_title() == 'FREQUENZ BETA · CATALOG REVIEW'
assert not hasattr(w, 'player')
assert w.total == 3
w.controls['format_'].set_selected(w.options['format_'].index('mixed'))
w.controls['genre'].set_selected(w.options['genre'].index('jazz'))
assert [r['name'] for r in w.visible_rows] == ['Écho & Jazz']
w.search.set_text('no matches')
assert w.total == 0 and w.stack.get_visible_child_name() == 'empty'
w.reset.emit('clicked')
assert w.total == 3 and not w.search.get_text()
w.close()
app.quit()
'''
    env = {**os.environ, 'FREQUENZ_CATEGORY_REVIEW': str(path), 'XDG_DATA_HOME': str(tmp_path / 'data')}
    result = subprocess.run([sys.executable, '-W', 'ignore', '-c', code],env=env,capture_output=True,text=True,timeout=25)
    assert result.returncode == 0, result.stderr
    assert 'error parsing markup' not in result.stderr
    assert not (tmp_path / 'data' / 'frequenz-beta' / 'station-directory.sqlite').exists()
