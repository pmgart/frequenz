"""Combined private station browser; verified entries keep the main playback path."""
import sys
import gi
gi.require_version('Gtk','4.0');gi.require_version('Adw','1')
from gi.repository import Adw, Gio, GLib, Gtk
from .review_store import REASONS
from .screen import can_listen, results
from ..genres import GENRES, choices
from ..widgets import label_favorite

# ISO 3166 display names for this installed batch. Keep raw codes searchable.
COUNTRIES = {
    "AL": "Albania",
    "AT": "Austria",
    "AU": "Australia",
    "BE": "Belgium",
    "BG": "Bulgaria",
    "BR": "Brazil",
    "CA": "Canada",
    "CH": "Switzerland",
    "CL": "Chile",
    "CO": "Colombia",
    "CY": "Cyprus",
    "CZ": "Czechia",
    "DE": "Germany",
    "DK": "Denmark",
    "DO": "Dominican Republic",
    "EE": "Estonia",
    "ES": "Spain",
    "FI": "Finland",
    "FR": "France",
    "GB": "United Kingdom",
    "GH": "Ghana",
    "GR": "Greece",
    "HR": "Croatia",
    "HU": "Hungary",
    "ID": "Indonesia",
    "IE": "Ireland",
    "IL": "Israel",
    "IS": "Iceland",
    "IT": "Italy",
    "LB": "Lebanon",
    "LK": "Sri Lanka",
    "LT": "Lithuania",
    "LV": "Latvia",
    "MA": "Morocco",
    "MD": "Moldova",
    "MX": "Mexico",
    "NG": "Nigeria",
    "NL": "Netherlands",
    "NO": "Norway",
    "NZ": "New Zealand",
    "PE": "Peru",
    "PH": "Philippines",
    "PL": "Poland",
    "PT": "Portugal",
    "RO": "Romania",
    "RS": "Serbia",
    "RU": "Russian Federation",
    "SE": "Sweden",
    "SG": "Singapore",
    "SI": "Slovenia",
    "SK": "Slovakia",
    "TH": "Thailand",
    "TR": "Türkiye",
    "UA": "Ukraine",
    "US": "United States",
    "ZA": "South Africa",
    "ZW": "Zimbabwe"
}


COUNTRIES.update({"FR": "France", "IE": "Ireland", "GB": "United Kingdom", "ES": "Spain", "US": "United States", "UA": "Ukraine", "CA": "Canada", "GR": "Greece", "TR": "Türkiye", "MX": "Mexico", "CO": "Colombia", "EE": "Estonia", "NL": "Netherlands", "RU": "Russian Federation", "CY": "Cyprus", "DE": "Germany", "AL": "Albania", "AE": "United Arab Emirates", "CZ": "Czechia", "IT": "Italy", "IN": "India", "MD": "Moldova, Republic of", "PT": "Portugal", "PL": "Poland", "HU": "Hungary", "SE": "Sweden", "CH": "Switzerland", "BR": "Brazil", "AU": "Australia", "ID": "Indonesia", "DK": "Denmark", "BE": "Belgium", "NZ": "New Zealand", "RS": "Serbia", "NO": "Norway", "BA": "Bosnia and Herzegovina", "DZ": "Algeria", "JP": "Japan", "MA": "Morocco", "LB": "Lebanon", "SG": "Singapore", "CM": "Cameroon", "IL": "Israel", "LV": "Latvia", "CL": "Chile", "AR": "Argentina", "FI": "Finland", "IQ": "Iraq", "PE": "Peru", "NG": "Nigeria", "LT": "Lithuania", "KE": "Kenya", "MY": "Malaysia", "RO": "Romania", "GY": "Guyana", "IR": "Iran, Islamic Republic of", "CI": "Côte d'Ivoire", "BG": "Bulgaria", "ZM": "Zambia", "TZ": "Tanzania, United Republic of", "ZA": "South Africa", "TH": "Thailand", "EC": "Ecuador", "CR": "Costa Rica", "HR": "Croatia", "BB": "Barbados", "GT": "Guatemala", "KW": "Kuwait", "MZ": "Mozambique", "SK": "Slovakia", "BD": "Bangladesh", "AT": "Austria", "SI": "Slovenia", "BY": "Belarus", "GH": "Ghana", "YT": "Mayotte", "EG": "Egypt", "SA": "Saudi Arabia", "KR": "Korea, Republic of", "VN": "Viet Nam", "RE": "Réunion", "AO": "Angola", "LR": "Liberia", "BW": "Botswana", "CN": "China", "LK": "Sri Lanka", "JO": "Jordan"})

def location(row):
 country=COUNTRIES.get(row['country'],row['country'])
 city=row['site'] if row.get('verified') else row.get('city','')
 return ('≈ ' if row.get('geo') else '') + ', '.join(dict.fromkeys(x for x in (city,country) if x))


def action(label,call,classes=()):
 b=Gtk.Button(label=label,css_classes=list(classes));b.connect('clicked',call);return b

def label(text='',*classes):
 return Gtk.Label(label=text,wrap=True,xalign=0,css_classes=list(classes))

class ReviewWindow(Adw.ApplicationWindow):
 def __init__(self,app,rows,db,owner=None):
  super().__init__(application=app,title='FREQUENZ Beta · All stations',default_width=850,default_height=690)
  self.add_css_class('fq-directory')
  self.owner=owner
  self.rows=rows; self.by_id={r['id']:r for r in rows};self.db=db;self.current=None;self.playing=None;self.report_dialog=None;self.hidden_report=None;self.visible=[];self.refreshing=False
  self.connect('close-request',self.close_window)
  self.toasts=Adw.ToastOverlay();self.set_content(self.toasts)
  view=Adw.ToolbarView();self.toasts.set_child(view)
  head=Adw.HeaderBar(title_widget=Adw.WindowTitle(title='All stations',subtitle='FREQUENZ BETA  /  PRIVATE CATALOG'));view.add_top_bar(head)
  self.reports_btn=action('Reports',self.show_reports);head.pack_end(self.reports_btn)
  self.undo_btn=action('Undo hide',self.undo);self.undo_btn.set_sensitive(False);head.pack_end(self.undo_btn)
  root=Gtk.Box(orientation=Gtk.Orientation.VERTICAL,spacing=12,margin_top=14,margin_bottom=14,margin_start=18,margin_end=18);view.set_content(root)
  root.append(label('New batch shows the incoming stations. Listen unlocks after a silent check. OK is your own list.','dim-label'))
  bar=Gtk.Box(spacing=10);root.append(bar)
  self.query=Gtk.SearchEntry(placeholder_text='Station, place, language or genre',hexpand=True);bar.append(self.query)
  self.scope=Gtk.DropDown.new_from_strings(['All', 'Verified', 'Experimental', 'OK', 'Skipped', 'New batch', 'Passed check']);bar.append(self.scope)
  self.genre_options=('All genres', *choices(self.by_id))
  self.genre=Gtk.DropDown.new_from_strings(self.genre_options);self.genre.set_enable_search(True)
  self.genre.set_tooltip_text('Filter by genre');bar.append(self.genre)
  self.genre.connect('notify::selected',self.refresh)
  self.pending=Gtk.CheckButton(label='Needs review only');self.pending.set_visible(False);bar.append(self.pending)
  nav=Gtk.Box(spacing=8);root.append(nav);self.page=0;self.pagesize=80;self.states=results()
  self.count=label('','heading');self.count.set_hexpand(True);nav.append(self.count)
  self.prev_btn=action('Previous',lambda *_:self.turn(-1));nav.append(self.prev_btn)
  self.next_btn=action('Next',lambda *_:self.turn(1));nav.append(self.next_btn)
  scroll=Gtk.ScrolledWindow(vexpand=True,hscrollbar_policy=Gtk.PolicyType.NEVER);root.append(scroll)
  self.scroll=scroll
  self.lst=Gtk.ListBox(selection_mode=Gtk.SelectionMode.SINGLE,css_classes=['fq-browser']);scroll.set_child(self.lst);self.lst.connect('row-selected',self.chosen)
  root.append(Gtk.Separator())
  self.title_label=label('','title-3');root.append(self.title_label)
  self.meta=label('','dim-label');root.append(self.meta)
  self.state=label('No audio playing.','dim-label');root.append(self.state)
  buttons=Gtk.Box(spacing=8);root.append(buttons)
  self.listen_btn=action('Listen',self.listen,['suggested-action']);buttons.append(self.listen_btn)
  self.stop_btn=action('Stop',lambda *_:self.stop());buttons.append(self.stop_btn)
  self.keep_btn=action('Keep',lambda *_:self.mark('kept'));buttons.append(self.keep_btn)
  self.skip_btn=action('Skip',lambda *_:self.mark('skipped'));buttons.append(self.skip_btn)
  self.report_btn=action('Report a problem…',self.report);buttons.append(self.report_btn)
  self.volume=Gtk.Scale.new_with_range(Gtk.Orientation.HORIZONTAL,0,1,0.05);self.volume.set_value(.25);self.volume.set_size_request(85,-1);self.volume.set_hexpand(True);self.volume.set_tooltip_text('Review playback volume (next listen)');buttons.append(self.volume)
  self.query.connect('search-changed',self.refresh);self.scope.connect('notify::selected',self.scope_changed)
  self.pending.connect('toggled',self.refresh);self.refresh()

  self.timer=GLib.timeout_add_seconds(8,self.poll_results)

 def poll_results(self):
  current=results()
  if current!=self.states:
   self.states=current
   if self.scope.get_selected()==6 and self.playing is None:self.refresh(preserve=True)
   else:
    for item in self.lst:
     r=self.by_id[item.station_id]
     item.set_subtitle(self.details(r))
    self.chosen(self.lst,self.lst.get_selected_row())
  return True

 def turn(self,step):
  self.page+=step;self.refresh(preserve=True)

 def check_text(self,r):
  if r.get('batch')!='metadata-2485':return ''
  value=self.states.get(r['id'],'pending')
  return {'pass':'Audio passed','pending':'Check pending'}.get(value,'On hold: '+value)

 def details(self,r):
  return '  ·  '.join(x for x in (self.status[r['id']],self.check_text(r),location(r),r.get('language_display') or ('' if r.get('verified') else r['site']),', '.join(GENRES.get(r['id'],())[:2])) if x)

 def scope_changed(self,*_):
  self.refresh()

 def eligible(self):
  marks=self.db.marks()
  hidden={entry['station'] for entry in self.db.entries() if entry['hidden']}
  # Hidden takes precedence over any previous Keep or Skip. Preserve the mark for Undo.
  self.active=[r for r in self.rows if r.get('verified') or r['id'] not in hidden]
  self.status={r['id']:('Verified' if r.get('verified') else
       {'kept':'OK','skipped':'Skipped'}.get(marks.get(r['id']),'Needs review')) for r in self.active}
  scope=self.scope.get_selected()
  self.pending.set_visible(scope==2)
  buckets=[{'Verified','OK','Skipped','Needs review'}, {'Verified'},
           {'Needs review'} if self.pending.get_active() else {'OK','Skipped','Needs review'},
           {'OK'}, {'Skipped'}]
  if scope in (5,6):
   rows=[r for r in self.active if r.get('batch')=='metadata-2485' and (scope==5 or can_listen(r,self.states))]
  else:rows=[r for r in self.active if self.status[r['id']] in buckets[scope]]
  options=('All genres', *choices(r['id'] for r in rows))
  if options!=self.genre_options:
   prior=self.genre_options[self.genre.get_selected()]
   self.genre.handler_block_by_func(self.refresh)
   try:
    self.genre_options=options
    self.genre.set_model(Gtk.StringList.new(options))
    self.genre.set_selected(options.index(prior) if prior in options else 0)
   finally:self.genre.handler_unblock_by_func(self.refresh)
  return rows

 def favorite(self,button,sid,title):
  self.owner._on_row_fav_toggled(button,sid,title)
  self.owner._update_row_heart(sid,button.get_active())

 def refresh(self,*_,preserve=False):
  if not preserve:self.page=0
  last=self.current; self.refreshing=True
  needle=self.query.get_text().strip().casefold(); self.visible=[]
  for row in self.eligible():
   if self.genre.get_selected() and self.genre_options[self.genre.get_selected()] not in GENRES.get(row['id'],()):continue
   if needle in ' '.join((row['name'],row['country'],row['site'],location(row),row.get('language_display',''),row.get('source_name',''),*GENRES.get(row['id'],()))).casefold():self.visible.append(row)
  while (child:=self.lst.get_first_child()) is not None:self.lst.remove(child)
  selected=None
  self.page=max(0,min(self.page,(len(self.visible)-1)//self.pagesize));start=self.page*self.pagesize
  self.prev_btn.set_sensitive(self.page>0);self.next_btn.set_sensitive(start+self.pagesize<len(self.visible))
  self.scroll.get_vadjustment().set_value(0)
  for r in self.visible[start:start+self.pagesize]:
   item=Adw.ActionRow();item.set_use_markup(False);item.set_title(r['name'])
   item.set_subtitle(self.details(r));item.station_id=r['id'];self.lst.append(item)
   if r.get('verified') and self.owner is not None:
    heart=Gtk.ToggleButton(css_classes=['flat','fq-row-fav'],valign=Gtk.Align.CENTER)
    heart.set_active(self.owner.catalog.is_favorite(r['id']))
    label_favorite(heart,r['name'],heart.get_active())
    heart.connect('toggled',self.favorite,r['id'],r['name'])
    item.add_suffix(heart);item.heart=heart
   if last==r['id']:selected=item
  self.refreshing=False
  self.lst.select_row(selected or self.lst.get_row_at_index(0));self.chosen(self.lst,self.lst.get_selected_row())
  total=len(self.active)
  if self.owner is not None:self.owner.directory_total(total)
  parts=[f'{start+1}–{min(start+self.pagesize,len(self.visible))} of {len(self.visible):,}' if self.visible else 'No results',f'{total:,} total']
  for name in ('Verified','OK','Skipped','Needs review'):
   count=sum(status==name for status in self.status.values())
   if count:parts.append(f'{count} {name}')
  self.count.set_text('  ·  '.join(parts))
  self.reports_btn.set_label(f'Reports ({len(self.db.entries())})')

 def chosen(self,_list,item):
  if self.refreshing:return
  sid=item.station_id if item else None
  if self.current!=sid:self.stop()
  self.current=sid;self.title_label.set_text(self.by_id[sid]['name'] if sid else 'No stations match your view')
  if sid:
   row=self.by_id[sid]
   place=location(row)
   if place:self.title_label.set_text(row['name']+'  ·  '+place)
  info=[]
  if sid and row.get('language_display'):
   info=[row['language_display'],', '.join(GENRES.get(sid,())),row['codec'].upper(),f"{row['listed_bitrate']} kbps listed",row['site']]
  if sid and self.check_text(row):info.insert(0,self.check_text(row))
  if sid and row.get('flags'):info.append('Metadata needs review')
  self.meta.set_text('  ·  '.join(info));self.meta.set_visible(bool(info))
  experimental=bool(sid and not self.by_id[sid].get('verified'))
  self.listen_btn.set_sensitive(sid is not None and self.playing is None and can_listen(row,self.states))
  self.listen_btn.set_label('Listen' if experimental or not sid else 'Play')
  for b in (self.keep_btn,self.skip_btn,self.report_btn):b.set_sensitive(experimental)
  self.volume.set_sensitive(experimental)
  self.stop_btn.set_sensitive(self.playing is not None)

 def listen(self,*_):
  if not self.current or self.playing is not None or not can_listen(self.by_id[self.current],self.states):return
  parent=self.get_transient_for()
  if self.by_id[self.current].get('verified'):
   if parent is not None:
    sid=self.current
    self.close()
    parent.play_station(sid,queue=[sid])
   return
  if parent and parent.player.state in ('loading','playing','buffering','reconnecting'):
   self.state.set_text('Stop the main player before listening to an Experimental station.');return
  try:
   cmd=[sys.executable,'-B','-m','frequenzradio.experimental.review_listen',self.current,str(self.volume.get_value())]
   self.playing=Gio.Subprocess.new(cmd,Gio.SubprocessFlags.STDOUT_PIPE|Gio.SubprocessFlags.STDERR_PIPE)
   self.state.set_text('Connecting… Listening for up to 35 seconds.');self.stop_btn.set_sensitive(True);self.listen_btn.set_sensitive(False)
   self.playing.communicate_utf8_async(None,None,self.listen_finished)
  except GLib.Error as exc:self.state.set_text('Could not open stream: '+exc.message)

 def listen_finished(self,proc,result):
  try:
   _,_,error=proc.communicate_utf8_finish(result)
   if self.playing==proc:self.state.set_text('Preview ended. Keep, skip, or report this station.' if proc.get_successful() else 'Couldn’t play: '+(' '.join((error or 'unknown audio error').split())[:190]))
  except GLib.Error:
   if self.playing==proc:self.state.set_text('Playback ended unexpectedly.')
  if self.playing==proc:self.playing=None;self.stop_btn.set_sensitive(False);self.listen_btn.set_sensitive(self.current is not None and can_listen(self.by_id[self.current],self.states))

 def stop(self):
  proc,self.playing=self.playing,None
  if proc:proc.send_signal(15)
  if hasattr(self,'state'):self.state.set_text('No audio playing.');self.stop_btn.set_sensitive(False);self.listen_btn.set_sensitive(self.current is not None and can_listen(self.by_id[self.current],self.states))

 def mark(self,kind):
  if self.current and not self.by_id[self.current].get('verified'):
   self.stop();self.db.mark(self.current,kind);self.refresh(preserve=True)

 def report(self,*_):
  if not self.current or self.by_id[self.current].get('verified'):return
  self.stop();station=self.current
  d=Adw.MessageDialog(transient_for=self,modal=True,heading='Report a problem',body=self.by_id[station]['name']);self.report_dialog=d
  box=Gtk.Box(orientation=Gtk.Orientation.VERTICAL,spacing=8);box.append(label('Reason'));self.reason=Gtk.DropDown.new_from_strings(REASONS);box.append(self.reason)
  self.note=Gtk.Entry(placeholder_text='Optional note or the station to keep',max_length=500);box.append(self.note);d.set_extra_child(box)
  for k,v in (('cancel','Cancel'),('save','Save report'),('hide','Report & hide')):d.add_response(k,v)
  d.set_close_response('cancel');d.set_default_response('save');d.set_response_appearance('hide',Adw.ResponseAppearance.DESTRUCTIVE)
  def responded(dialog,response):
   if response in ('save','hide'):
    rid=self.db.report(station,REASONS[self.reason.get_selected()],self.note.get_text(),response=='hide')
    if response=='hide':self.hidden_report=rid;self.undo_btn.set_sensitive(True)
    self.refresh();self.toasts.add_toast(Adw.Toast(title='Report saved locally' if response=='save' else 'Station hidden · Undo available'))
   self.report_dialog=None
  d.connect('response',responded);d.present()

 def undo(self,*_):
  if self.hidden_report is not None:self.db.undo(self.hidden_report);self.hidden_report=None;self.undo_btn.set_sensitive(False);self.refresh()

 def show_reports(self,*_):
  w=Adw.Window(transient_for=self,modal=True,title='Local station reports',default_width=560,default_height=480)
  t=Adw.ToolbarView();t.add_top_bar(Adw.HeaderBar(title_widget=Adw.WindowTitle(title='Local station reports')));w.set_content(t)
  l=Gtk.ListBox(selection_mode=Gtk.SelectionMode.NONE,css_classes=['boxed-list'],margin_start=14,margin_end=14,margin_top=14,margin_bottom=14);t.set_content(Gtk.ScrolledWindow(child=l,hscrollbar_policy=Gtk.PolicyType.NEVER))
  for e in self.db.entries():
   name=self.by_id.get(e['station'],{}).get('name',e['station']);detail=e['reason']+(' · '+e['note'] if e['note'] else '')
   row=Adw.ActionRow();row.set_use_markup(False);row.set_title(name);row.set_subtitle(detail);l.append(row)
   if e['hidden']:
    rid=e['id'];button=action('Restore',lambda b,rid=rid:(self.db.undo(rid),b.set_sensitive(False),self.refresh()));button.set_valign(Gtk.Align.CENTER);row.add_suffix(button)
  if not self.db.entries():l.append(label('No reports yet.','dim-label'))
  w.present()

 def close_window(self,*_):
  GLib.source_remove(self.timer);self.stop();self.db.db.close();return False