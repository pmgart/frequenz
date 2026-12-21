"""One direct user-requested listen; never called by the importer."""
import json, signal, subprocess, sys, time
from pathlib import Path
from .review_store import AUDIO, request

CHAINS={'mp3':('mpegaudioparse','!','mpg123audiodec'),'aac':('aacparse','!','avdec_aac')}

def play(reader,codec,sink,duration,volume):
 argv=['/usr/bin/gst-launch-1.0','-q','fdsrc','fd=0','!',*CHAINS[codec],'!','audioconvert','!','audioresample','!','volume',f'volume={volume:.2f}','!',sink]
 child=subprocess.Popen(argv,stdin=subprocess.PIPE,stdout=subprocess.DEVNULL)
 try:
  stop=time.monotonic()+duration
  while time.monotonic()<stop:
   data=reader(4096)
   if not data:break
   child.stdin.write(data);child.stdin.flush()
  child.stdin.close()
  return child.wait(timeout=6)
 finally:
  if child.poll() is None:child.kill();child.wait(timeout=3)

def cancel(*args):raise KeyboardInterrupt

if __name__=='__main__':
 signal.signal(signal.SIGTERM,cancel)
 try:
  if sys.argv[1:]==['--synthetic-selftest']:
   import io
   import os
   if Path('/dev/snd').exists() or any(v in os.environ for v in ('PULSE_SERVER','DISPLAY','WAYLAND_DISPLAY')):raise ValueError('Run test inside no-audio sandbox')
   for form,codec in [('mp3','mp3'),('adts','aac')]:
    sample=subprocess.run(['/usr/bin/ffmpeg','-nostdin','-v','error','-f','lavfi','-i','sine=frequency=445:duration=1','-f',form,'pipe:1'], check=True,capture_output=True,timeout=8)
    if play(io.BytesIO(sample.stdout).read,codec,'fakesink',5,0.2)!=0:raise ValueError('Decode test failed')
   print('MP3 and AAC playback pipelines passed with fakesink');sys.exit(0)
  if len(sys.argv)!=3:raise ValueError('Invalid playback request')
  from . import load_stations
  from .screen import can_listen,results
  row=next(x for x in load_stations() if x['id']==sys.argv[1]); vol=float(sys.argv[2])
  if not can_listen(row,results()):raise ValueError('Stream has not passed the silent check.')
  if not 0<=vol<=1:raise ValueError('Invalid volume')
  with request(row['url'],seconds=6) as res:
   mime=res.getheader('Content-Type','').split(';',1)[0].strip().lower()
   if res.status!=200 or AUDIO.get(mime)!=row['codec']:raise ValueError(f'Stream did not return expected direct audio (HTTP {res.status}).')
   sys.exit(play(res.read1,row['codec'],'autoaudiosink',35,vol))
 except KeyboardInterrupt:sys.exit(0)
 except Exception as e:print(str(e)[:200],file=sys.stderr);sys.exit(1)
