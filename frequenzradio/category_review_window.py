"""Native, offline preview for reviewing the Frequenz catalog's taxonomy."""
from pathlib import Path

from gi.repository import Adw, Gtk

from .category_review import ReviewCatalog

REVIEW_TITLE = 'FREQUENZ BETA · CATALOG REVIEW'
PAGE_SIZE = 50
LABELS = {'hip-hop-rnb':'Hip-hop / R&B','soul-funk-blues':'Soul / Funk / Blues', 'folk-world':'Folk / World',
          'unknown':'Unknown', 'local-news':'Local news'}


def display(key):
    return LABELS.get(key, key.replace('-', ' ').capitalize())


class CategoryReviewWindow(Adw.ApplicationWindow):
    def __init__(self, app, path: Path):
        super().__init__(application=app, title=REVIEW_TITLE, default_width=780, default_height=760)
        self.catalog = ReviewCatalog(path)
        self.connect('close-request', self._close)
        self.offset = 0
        self._resetting = False
        self._build()
        self._refresh()

    def _build(self):
        toolbar = Adw.ToolbarView()
        toolbar.add_top_bar(Adw.HeaderBar(title_widget=Adw.WindowTitle(title='Catalog Review', subtitle='Frequenz Beta')))
        self.set_content(toolbar)
        body = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=12,
                       margin_top=16, margin_bottom=14, margin_start=16, margin_end=16)
        toolbar.set_content(body)
        note = Gtk.Label(label='Private metadata test · Playback unavailable', xalign=0, wrap=True, css_classes=['dim-label'])
        body.append(note)
        self.search = Gtk.SearchEntry(hexpand=True, placeholder_text='Search by station, country code, or language')
        self.search.connect('notify::text', self._changed)
        body.append(self.search)
        self.options = {'format_': ('', *self.catalog.formats),
                        **{k:('', *self.catalog.facets[f]) for k,f in [('genre','music_genres'),('topic','topics'),('style','programming_styles')]}}
        filters = Gtk.Grid(column_spacing=12, row_spacing=6, column_homogeneous=True, hexpand=True)
        self.controls = {}
        for i,(key,name) in enumerate((('format_','Format'),('genre','Music genre'),('topic','Topic'),('style','Programming style'))):
            col, row = i%2, (i//2)*2
            dropdown = Gtk.DropDown.new_from_strings(['All', *map(display,self.options[key][1:])])
            dropdown.set_hexpand(True)
            label = Gtk.Label(label=name, xalign=0, css_classes=['caption'])
            label.set_mnemonic_widget(dropdown)
            filters.attach(label,col,row,1,1)
            filters.attach(dropdown,col,row+1,1,1)
            dropdown.connect('notify::selected',self._changed)
            self.controls[key] = dropdown
        body.append(filters)
        status = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
        self.count = Gtk.Label(xalign=0, wrap=True, hexpand=True, css_classes=['heading'])
        status.append(self.count)
        self.reset = Gtk.Button(label='Clear filters', css_classes=['flat'])
        self.reset.connect('clicked', self._reset)
        status.append(self.reset)
        body.append(status)

        self.stack = Gtk.Stack(vexpand=True)
        self.result = Gtk.ListBox(selection_mode=Gtk.SelectionMode.NONE, css_classes=['boxed-list'])
        self.scroll = Gtk.ScrolledWindow(hscrollbar_policy=Gtk.PolicyType.NEVER, vscrollbar_policy=Gtk.PolicyType.ALWAYS,
                                         child=self.result, vexpand=True)
        self.stack.add_named(self.scroll,'matches')
        self.stack.add_named(Adw.StatusPage(title='No matching stations', description='Try a shorter search or clear the filters.'),'empty')
        body.append(self.stack)

        pages = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6, halign=Gtk.Align.END)
        self.prev = Gtk.Button(label='Previous')
        self.next = Gtk.Button(label='Next')
        self.prev.connect('clicked',self._page,-PAGE_SIZE)
        self.next.connect('clicked',self._page,PAGE_SIZE)
        pages.append(self.prev)
        pages.append(self.next)
        body.append(pages)
        self.set_focus(self.search)

    def _changed(self,*_):
        if not self._resetting:
            self.offset = 0
            self._refresh()

    def _reset(self,*_):
        self._resetting = True
        self.search.set_text('')
        for control in self.controls.values():
            control.set_selected(0)
        self._resetting = False
        self._changed()
        self.search.grab_focus()

    def _page(self,_button,delta):
        self.offset = max(0,self.offset+delta)
        self._refresh()

    def _refresh(self):
        selected = {k:self.options[k][w.get_selected()] for k,w in self.controls.items()}
        self.total,self.visible_rows = self.catalog.search(self.search.get_text(),**selected,limit=PAGE_SIZE,offset=self.offset)
        self.count.set_text(f'{self.offset+1}–{self.offset+len(self.visible_rows)} of {self.total} stations' if self.total else '0 stations')
        self.prev.set_sensitive(self.offset>0)
        self.next.set_sensitive(self.offset+PAGE_SIZE<self.total)
        self.stack.set_visible_child_name('matches' if self.total else 'empty')
        child = self.result.get_first_child()
        while child is not None:
            nxt = child.get_next_sibling()
            self.result.remove(child)
            child = nxt
        for row in self.visible_rows:
            labels = [tag.split(':',1) for tag in (row['tags'] or '').split('|') if ':' in tag]
            genres = ', '.join(display(v) for f,v in labels if f=='music_genres')
            description = ' · '.join(v for v in (display(row['format']), genres, row['country'],row['language']) if v)
            item = Adw.ExpanderRow(use_markup=False)
            item.set_title(row['name'])
            item.set_subtitle(description)
            for f,name in (('topics','Topics'),('programming_styles','Style')):
                value = ', '.join(display(v) for k,v in labels if f==k)
                if value:
                    facet = Adw.ActionRow(use_markup=False)
                    facet.set_title(name)
                    facet.set_subtitle(value)
                    item.add_row(facet)
            evidence = {'directory_hint':'Directory hint','first_party_stored':'Stored broadcaster identity',
                        'publisher-spot-check':'Publisher spot-check','unknown':'Needs evidence'}
            reason = row['reason']
            if row['format'] != row['original_format']:
                reason += f" · Was {display(row['original_format'])}"
            detail = Adw.ActionRow(use_markup=False)
            detail.set_title(evidence.get(row['evidence'],'Review evidence'))
            detail.set_subtitle(reason)
            if row['evidence_url']:
                detail.set_tooltip_text(row['evidence_url'])
            item.add_row(detail)
            self.result.append(item)
        self.scroll.get_vadjustment().set_value(0)

    def _close(self,*_):
        self.catalog.db.close()
        return False
