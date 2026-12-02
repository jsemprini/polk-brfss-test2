"""Retrieve a new NCI snapshot separately, preserving the audited frozen snapshot.
Usage: python fetch_sources.py --out /tmp/nci_live
URLs and transformations are driven by the archived manifest. This does not refit NCI's model.
"""
from pathlib import Path
import argparse,hashlib,json,urllib.request
from datetime import datetime,timezone
from lxml import html
HERE=Path(__file__).resolve().parent

def main():
 p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True)
 assert a.out.resolve()!=(HERE/'sources/nci').resolve(),'Keep frozen audit evidence unchanged'
 rows=[]
 for item in json.loads((HERE/'sources/manifest.json').read_text())['files']:
  if not item['path'].startswith('sources/nci/'):continue
  response=urllib.request.urlopen(item['url']);data=response.read();name=Path(item['path']).name
  if name.endswith('.txt'):
   root=html.fromstring(data)
   for n in root.xpath('//script|//style|//svg'):n.getparent().remove(n)
   data=' '.join(' '.join(root.xpath('//text()')).split()).encode()
  (a.out/name).write_bytes(data)
  rows.append(dict(name=name,url=item['url'],final_url=response.url,sha256=hashlib.sha256(data).hexdigest(),retrieved_utc=datetime.now(timezone.utc).isoformat()))
 (a.out/'manifest.json').write_text(json.dumps(rows,indent=2));print('New snapshot saved separately:',a.out)
if __name__=='__main__':main()
