"""Read the local, pinned audit status. Never infer a pass from metadata."""
import json
from pathlib import Path
PIN = '4390a1ea1e30f14c227956f66660bb483adf866752fc28e0df2779fc277ada67'
from ..bundle import prefer_private
PATH = prefer_private(Path.home()/'.local/state/frequenz-catalog/metadata-2485/results/status.json', 'audit-status.json')
def results():
 try:
  obj=json.loads(PATH.read_bytes())
  if obj['pin']==PIN and isinstance(obj['rows'],dict):return obj['rows']
 except (OSError,ValueError,TypeError,KeyError):pass
 return {}

def can_listen(row,states):
 return row.get('batch')!='metadata-2485' or states.get(row['id'])=='pass'
