"""Regression checks for shared editorial pages and safe preview SEO."""
import json,re
from pathlib import Path
from xml.etree import ElementTree as ET
ROOT=Path(__file__).resolve().parents[1]
pages=json.loads((ROOT/'src/content.json').read_text())
errors=[]
for p in pages:
 t=(ROOT/p['slug']/'index.html').read_text();label=p['slug'] or '/'
 for ok,msg in [( 'class="editorial' in t,'shared editorial theme'),('rel="canonical"' in t,'canonical'),('og:image' in t,'Open Graph'),('application/ld+json' in t,'structured data'),('section-number' not in t,'no decorative numbers')]:
  if not ok:errors.append(label+': '+msg)
 if p.get('kind')=='product' and 'style-comparison' not in t:errors.append(label+': product comparison')
 for raw in re.findall(r'<script type="application/ld\+json">(.*?)</script>',t,re.S):
  data=json.loads(raw);assert 'aggregateRating' not in raw and '"offers"' not in raw
cfg=json.loads((ROOT/'src/site-config.json').read_text())
if len(cfg.get('indexing',{}))!=len(pages):errors.append('page-level indexing decisions missing')
if not (ROOT/'sitemap.xml').exists():errors.append('sitemap missing')
else:
 tree=ET.parse(ROOT/'sitemap.xml');assert not list(tree.getroot()),'preview sitemap must contain no noindex pages'
if errors:raise SystemExit('\n'.join(errors))
print('PASS: 25 editorial pages; canonical, OG, JSON-LD, comparisons and preview indexing controls.')
