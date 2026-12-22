"""Export page-level SEO decisions without enabling indexing."""
import csv,json
from pathlib import Path
from html import unescape
from indexing import page_robots
ROOT=Path(__file__).resolve().parents[1]
def export(destination):
 destination.mkdir(parents=True,exist_ok=True)
 ps=json.loads((ROOT/'src/content.json').read_text());cfg=json.loads((ROOT/'src/site-config.json').read_text())
 fields=['url','title','meta_description','h1','keyword_focus','canonical','robots','index_approved','canonical_review']
 with (destination/'SEO-ALL-PAGES.csv').open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=fields);w.writeheader()
  for p in ps:
   d=cfg['indexing'][p['slug']];w.writerow(dict(url=d['canonical'],title=p['title'],meta_description=p['description'],h1=p['h1'],keyword_focus=d['keyword_focus'],canonical=d['canonical'],robots=page_robots(cfg,p['slug']),index_approved=d['approved'],canonical_review=d['review']))
 (destination/'PAGE-INDEXING.json').write_text(json.dumps(cfg['indexing'],indent=2)+'\n')
 print('Exported SEO and indexing decisions for',len(ps),'pages')
if __name__=='__main__':
 import sys
 export(Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/'reports')
