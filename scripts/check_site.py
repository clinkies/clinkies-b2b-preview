"""Validate every generated page without third-party dependencies."""
import json,re,hashlib
from pathlib import Path
from indexing import page_robots
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote,parse_qs
ROOT=Path(__file__).resolve().parents[1]
class Document(HTMLParser):
 def __init__(self,text):
  super().__init__();self.tags=[];self.feed(text)
 def handle_starttag(self,t,a): self.tags.append((t,dict(a)))
def check():
 pages=json.loads((ROOT/'src/content.json').read_text()); cfg=json.loads((ROOT/'src/site-config.json').read_text()); titles=[]; descriptions=[]; errors=[]
 for p in pages:
  f=ROOT/p['slug']/'index.html'; label=p['slug'] or '/'
  if not f.exists(): errors.append(label+': missing page');continue
  text=f.read_text(); d=Document(text)
  def need(ok,msg):
   if not ok: errors.append(label+': '+msg)
  need(len(re.findall(r'<h1\b',text))==1,'one H1');need('lang="en-AU"' in text,'Australian English');need(any(t=='meta' and a.get('name')=='robots' and a.get('content')==page_robots(cfg,p['slug']) for t,a in d.tags),'configured robots directive')
  titles+=re.findall(r'<title>(.*?)</title>',text)
  descriptions += [a.get('content') for t,a in d.tags if t=='meta' and a.get('name')=='description']
  need('brand-header' in text and 'brand-footer' in text,'shared shell');need(not any(t=='form' for t,a in d.tags),'no local forms')
  for tag,a in d.tags:
   if (tag=='link' and a.get('rel')=='stylesheet') or (tag=='script' and a.get('src')):
    asset_url=urlsplit(a.get('href') or a.get('src'));asset=f.parent/unquote(asset_url.path)
    need(asset.is_file(),'missing stylesheet/script')
    if asset.is_file():need(parse_qs(asset_url.query).get('v')==[hashlib.sha256(asset.read_bytes()).hexdigest()[:12]],'stale stylesheet/script version')
   if tag=='img':
    need(bool(a.get('alt')) and bool(a.get('width')) and bool(a.get('height')),'image attributes')
    need((f.parent/a.get('src','')).is_file(),'missing image '+a.get('src',''))
   if tag!='a' or not a.get('href'):continue
   href=a['href'];url=urlsplit(href)
   need('utm_' not in href,'UTM parameter')
   if url.scheme in ('https','http','mailto'):
    need(href in cfg['external_links'].values(),'unconfigured external link '+href);continue
   if url.scheme: errors.append(label+': unexpected protocol '+href);continue
   target=(f.parent/unquote(url.path)) if url.path else f
   if target.is_dir():target=target/'index.html'
   need(target.is_file(),'broken internal link '+href)
   if target.is_file() and url.fragment:need(('id="'+url.fragment+'"') in target.read_text(),'missing anchor '+href)
 need_global=lambda ok,msg: errors.append(msg) if not ok else None
 need_global(len(titles)==len(pages) and len(set(titles))==len(pages),'unique titles')
 need_global(len(descriptions)==len(pages) and len(set(descriptions))==len(pages),'unique descriptions')
 need_global((ROOT/'CNAME').read_text().strip()=='clinkies.com.au','preserved CNAME')
 if errors:raise SystemExit('\n'.join(errors))
 print(f'PASS: {len(pages)} pages; metadata, images, links, anchors, shared shell and CNAME verified.')
if __name__=='__main__':check()
