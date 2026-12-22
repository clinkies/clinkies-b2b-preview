"""User-facing homepage requirements; run after building."""
from pathlib import Path
from html.parser import HTMLParser
import json,re
from indexing import page_robots
root=Path(__file__).resolve().parents[1]
class Doc(HTMLParser):
 def __init__(self,text):super().__init__();self.nodes=[];self.feed(text)
 def handle_starttag(self,t,a):self.nodes.append((t,dict(a)))
s=(root/'index.html').read_text();d=Doc(s)
assert 'Custom Stubby Holders, Made Personal.' in re.sub('<[^>]+>','',s),'specific business H1'
for anchor in ['occasions','products','manufacturing','design','quality','reviews','projects','faq']:
 assert f'id="{anchor}"' in s,anchor+' section missing'
assert len([1 for t,a in d.nodes if t=='h1'])==1
assert 'section-number' not in s and 'hero-note' not in s
assert len(re.findall('class="e-product"',s))==5,'five independent product cards'
assert len(re.findall('class="e-review"',s))==3,'three real review excerpts'
cfg=json.loads((root/'src/site-config.json').read_text())
assert 'content="'+page_robots(cfg,'')+'"' in s
assert any(t=='link' and a.get('rel')=='canonical' and a.get('href')=='https://clinkies.com.au/' for t,a in d.nodes)
assert len([1 for t,a in d.nodes if t=='meta' and a.get('property','').startswith('og:')])>=4
schemas=[json.loads(x) for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>',s,re.S)]
assert schemas,'JSON-LD missing'
assert 'AggregateRating' not in s and '"offers"' not in s,'no invented ratings/prices'
assert any(t=='img' and a.get('fetchpriority')=='high' and a.get('srcset') for t,a in d.nodes),'responsive priority hero'
assert (root/'CNAME').read_text().strip()=='clinkies.com.au'
print('PASS: editorial homepage structure, products, real review slots, configured robots, canonical, OG and JSON-LD.')
