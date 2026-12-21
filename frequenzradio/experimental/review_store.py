"""Local-only review persistence and direct public HTTPS transport."""
from datetime import datetime, timezone
import http.client, ipaddress, re, socket, sqlite3, ssl, unicodedata
from contextlib import contextmanager
from urllib.parse import urlsplit

REASONS=('Won’t play','Cuts out','Wrong station','Duplicate','Other')
AUDIO={'audio/mpeg':'mp3','audio/aac':'aac','audio/aacp':'aac','audio/x-aac':'aac'}

def endpoint(url):
 u=urlsplit(url); host=u.hostname or ''
 if not (u.scheme=='https' and u.netloc==host and re.fullmatch(r'(?=.{1,253}$)(?:[a-z0-9-]+\.)+[a-z0-9-]*[a-z][a-z0-9-]*',host) and re.fullmatch(r'/[A-Za-z0-9./_+~-]*',u.path) and '..' not in u.path and '//' not in u.path and url=='https://'+host+u.path):
  raise ValueError('Not a direct public HTTPS URL')
 return host,u.path

def station_key(name,country):
 s=''.join(c for c in unicodedata.normalize('NFKD',name.casefold()) if not unicodedata.combining(c))
 s=re.sub(r'\b\d{2,3}\s*k(?:b(?:ps)?|bit(?:/s)?)?\b|\b(mp3|aacp?|opus|hq|lq)\b','',s)
 return (''.join(c for c in s if c.isalnum()),country.strip().upper())

def now():return datetime.now(timezone.utc).isoformat()

@contextmanager
def request(url, seconds=4):
 host,path=endpoint(url)
 ips=list(dict.fromkeys(i[4][0] for i in socket.getaddrinfo(host,443,type=socket.SOCK_STREAM)))
 if not ips or any(not ipaddress.ip_address(i).is_global or ipaddress.ip_address(i).is_multicast for i in ips):raise ValueError('Non-public destination')
 conn=http.client.HTTPSConnection(host,443,timeout=seconds,context=ssl.create_default_context())
 def connect(_addr,*args,**kwargs):
  # Prefer IPv4 where installed; pin the resolved, vetted address for TLS.
  ip=next((i for i in ips if ':' not in i),ips[0]);return socket.create_connection((ip,443),seconds)
 conn._create_connection=connect
 try:
  conn.request('GET',path,headers={'User-Agent':'FrequenzResearch/1.0','Accept-Encoding':'identity','Connection':'close','Icy-MetaData':'0'})
  yield conn.getresponse()
 finally:conn.close()

class Reports:
 def __init__(self,path):
  self.db=sqlite3.connect(path);self.db.row_factory=sqlite3.Row
  with self.db:
   self.db.executescript('CREATE TABLE IF NOT EXISTS reports(id INTEGER PRIMARY KEY,station TEXT NOT NULL,reason TEXT NOT NULL,note TEXT NOT NULL,reported_at TEXT NOT NULL,hidden INTEGER NOT NULL);\nCREATE TABLE IF NOT EXISTS impressions(station TEXT PRIMARY KEY,disposition TEXT NOT NULL);\nCREATE INDEX IF NOT EXISTS report_station ON reports(station);')
 def report(self,station,reason,note,hide):
  if reason not in REASONS or not station: raise ValueError('Choose a reason')
  with self.db:
   return self.db.execute('INSERT INTO reports(station,reason,note,reported_at,hidden) VALUES(?,?,?,?,?)',(station,reason,note.strip()[:500],now(),int(hide))).lastrowid
 def undo(self,report):
  with self.db:self.db.execute('UPDATE reports SET hidden=0 WHERE id=?',(report,))
 def hidden(self,station):
  return self.db.execute('SELECT 1 FROM reports WHERE station=? AND hidden=1 LIMIT 1',(station,)).fetchone() is not None
 def entries(self):return self.db.execute('SELECT * FROM reports ORDER BY id DESC').fetchall()
 def mark(self,id,disposition):
  if disposition not in ('kept','skipped'):raise ValueError('Bad review state')
  with self.db:self.db.execute('INSERT OR REPLACE INTO impressions VALUES(?,?)',(id,disposition))
 def marks(self):return dict(self.db.execute('SELECT station,disposition FROM impressions'))
