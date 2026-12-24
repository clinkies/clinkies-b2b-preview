"""Build static HTML from shared components and original, editable page content."""
import json,html,re,struct,hashlib
from editorial_home import render_home
from editorial_pages import render_page, seo_head
from indexing import page_robots,sitemap_urls
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
CFG=json.loads((ROOT/'src/site-config.json').read_text()); PAGES=json.loads((ROOT/'src/content.json').read_text()); BY={p['slug']:p for p in PAGES}
PRODUCTS=dict(zip(['foldable','stitched','slim','standard','overlocked'],[p for p in PAGES if p.get('kind')=='product']))
e=html.escape
PATH=lambda slug:slug+'/' if slug else ''
def build(p):
 depth=len(p['slug'].split('/')) if p['slug'] else 0; prefix='../'*depth
 def link(slug):return prefix+PATH(slug) or './'
 def external(key,label,cls='button button-primary'):return f'<a class="{cls}" data-external="{key}" href="{e(CFG["external_links"][key])}">{e(label)}</a>'
 def internal(slug,label=None,cls=''):return f'<a class="{cls}" href="{link(slug)}">{e(label or BY[slug]["name"])}</a>'
 def image(key,alt,hero=False):
  dimensions=json.loads((ROOT/'src/asset-dimensions.json').read_text())[key]
  w,h=dimensions['width'],dimensions['height'];filename=key+'.webp'
  if key in ('stitched','slim'):
   asset=json.loads((ROOT/'src/editorial-assets.json').read_text())[key]
   filename=asset['small'];w=asset['small_width'];h=round(asset['height']*w/asset['width'])
  return f'<img src="{prefix}assets/{filename}" alt="{e(alt)}" width="{w}" height="{h}" '+('fetchpriority="high"' if hero else 'loading="lazy"')+' decoding="async">'
 def group(title,slugs):
  if title=='Products':
   cards=''.join('<a class="nav-product" href="'+link(x['slug'])+'">'+image(key,x['name'])+'<span>'+e(x['name'].replace(' Stubby Holders',''))+'</span></a>' for key,x in PRODUCTS.items())
   return '<details class="nav-group nav-products"><summary>Products</summary><div class="nav-dropdown"><div class="nav-product-heading">'+internal('products','Explore all styles')+'<span>Find the right fit for your design.</span></div><div class="nav-product-grid">'+cards+'</div></div></details>'
  return f'<details class="nav-group"><summary>{title}</summary><div class="nav-dropdown">'+''.join(internal(s) for s in slugs)+'</div></details>'
 scenarios=['wedding-stubby-holders','business-stubby-holders']+[x['slug'] for x in PAGES if x.get('kind')=='occasion']
 header=f'''<a class="skip-link" href="#main">Skip to content</a><header class="brand-header"><div class="container brand-bar"><a class="brand" aria-label="Clinkies home" href="{link('')}">{image('logo','Clinkies',True)}</a><button class="brand-menu-toggle" aria-expanded="false" aria-controls="brand-nav">Menu <span aria-hidden="true">☰</span></button><nav id="brand-nav" class="brand-nav" aria-label="Main navigation">{group('Products',['products']+[x['slug'] for x in PRODUCTS.values()])}{group('Occasions',scenarios)}{group('Manufacturing',['wholesale-manufacturing','our-factory','manufacturing-process','quality-control'])}{group('Explore',['design-customisation','pricing','about','faq','contact'])}{external('quote','Request a Quote')}</nav></div></header>'''
 footer='<footer class="brand-footer"><div class="container"><div class="footer-heading">'+internal('','CLINKIES','footer-wordmark')+'<p>Your design. Our factory.<br>Custom neoprene stubby holders for Australia.</p>'+external('shop','Visit the Official Shop','button button-light')+external('email','Email Us','button button-light')+'</div><div class="footer-sitemap">'
 for name,slugs in [('Discover',['','about','design-customisation','pricing','faq','contact']),('Manufacturing',['wholesale-manufacturing','our-factory','manufacturing-process','quality-control']),('Products',['products']+[x['slug'] for x in PRODUCTS.values()]),('Occasions',scenarios)]:
  footer+='<div><h2>'+name+'</h2>'+''.join(internal(s) for s in slugs)+'</div>'
 footer+='</div><div class="footer-bottom"><p>© Clinkies · Brand & manufacturing website</p><div>'+external('official','Official Website','text-link')+external('reviews','Reviews','text-link')+external('email','info@clinkies.com','text-link')+'</div></div></div></footer>'
 crumbs='<nav class="breadcrumbs container" aria-label="Breadcrumb">'+internal('','Home')
 if '/' in p['slug']:crumbs+=' <span>/</span> '+internal('products' if p['slug'].startswith('products/') else '', 'Products' if p['slug'].startswith('products/') else 'Occasions')
 if p['slug'].startswith('occasions/'):crumbs=crumbs.replace('href="'+link('')+'">Occasions','href="'+link('')+'#occasions">Occasions')
 crumbs+=' <span>/</span> <span aria-current="page">'+e(p['name'])+'</span></nav>' if p['slug'] else '</nav>'
 if p.get('kind')=='home':
  main=render_home(p,CFG,BY,PRODUCTS,link,external,internal)
  header='<div class="e-announcement">No Minimum Order <span>·</span> Free Digital Artwork Proof <span>·</span> Australia-Wide Delivery</div>'+header.replace('Request a Quote','Get a Quote')
  footer=footer.replace('>CLINKIES</a>','>'+image('logo','Clinkies',True)+'</a>')
  crumbs=''
 elif p.get('kind')=='preserved':
  main=(ROOT/'src/wholesale.html').read_text().replace('src="assets/','src="'+prefix+'assets/')
  for key,url in CFG['external_links'].items():main=main.replace('{{external:'+key+'}}',e(url))
  assets=json.loads((ROOT/'src/editorial-assets.json').read_text())
  def responsive_preserved(match):
   tag=match.group(0);key=re.search(r'assets/([^"/]+)\.webp',tag)
   if not key or key[1] not in assets:return tag
   a=assets[key[1]]
   tag=re.sub(r'\bwidth="[^"]+"','width="'+str(a['width'])+'"',tag)
   tag=re.sub(r'\bheight="[^"]+"','height="'+str(a['height'])+'"',tag)
   return tag.replace('src="'+prefix+'assets/'+key[1]+'.webp"','src="'+prefix+'assets/'+a['file']+'" srcset="'+prefix+'assets/'+a['small']+' '+str(a['small_width'])+'w, '+prefix+'assets/'+a['file']+' '+str(a['width'])+'w" sizes="(max-width: 767px) 90vw, 50vw"')
  main=re.sub(r'<img\b[^>]+>',responsive_preserved,main)

 else:
  main=render_page(p,CFG,BY,PRODUCTS,link,external,internal)
 description=p['description']; description=description if len(description)<180 else description[:156].rsplit(' ',1)[0]+'.'
 extra=seo_head(p,CFG,BY,prefix)+'<link rel="stylesheet" href="'+prefix+'editorial.css"><link rel="stylesheet" href="'+prefix+'editorial-pages.css">'
 bodyclass=' class="editorial'+(' wholesale-editorial' if p.get('kind')=='preserved' else '')+'"'
 theme_color='#FDFAF3'
 header=header.replace('Request a Quote','Get a Quote')
 footer=footer.replace('>CLINKIES</a>','>'+image('logo','Clinkies',False)+'</a>')
 robots=page_robots(CFG,p['slug'])
 doc=f'''<!doctype html><html lang="en-AU"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="{robots}"><title>{e(p['title'])}</title><meta name="description" content="{e(description)}"><meta name="theme-color" content="{theme_color}"><link rel="icon" type="image/png" sizes="300x300" href="{prefix}assets/clinkies-c-icon.png"><link rel="apple-touch-icon" href="{prefix}assets/clinkies-c-icon.png"><link rel="stylesheet" href="{prefix}styles.css"><link rel="stylesheet" href="{prefix}brand.css"><script src="{prefix}script.js" defer></script>{extra}</head><body{bodyclass}>{header}{crumbs}{main}{footer}</body></html>'''
 # Content fingerprints prevent previously cached CSS/JS from masking a published fix.
 for asset in ['styles.css','brand.css','editorial.css','editorial-pages.css','script.js']:
  version=hashlib.sha256((ROOT/asset).read_bytes()).hexdigest()[:12]
  doc=doc.replace(prefix+asset+'"',prefix+asset+'?v='+version+'"')
 target=ROOT/p['slug'];target.mkdir(parents=True,exist_ok=True);(target/'index.html').write_text(doc)
for p in PAGES:build(p)
manifest=[{'name':p['name'],'path':'/'+PATH(p['slug']),'url':CFG['domain']+'/'+PATH(p['slug']),'kind':p.get('kind','guide')} for p in PAGES]
(ROOT/'PAGE-MANIFEST.json').write_text(json.dumps(manifest,indent=2)+'\n')
(ROOT/'LINK-MAP.json').write_text(json.dumps({'internal':manifest,'external':CFG['external_links']},indent=2)+'\n')
(ROOT/'URLS.md').write_text('# Clinkies page URLs\n\nAll 25 existing pages are open for crawling and indexing by owner request (22 December 2026).\n\n'+''.join('- ['+p['name']+']('+p['url']+')\n' for p in manifest))
print('Built',len(PAGES),'static pages')

# Only indexable, verified self-canonical pages are listed.
from xml.etree.ElementTree import Element,SubElement,tostring
urlset=Element('urlset',xmlns='http://www.sitemaps.org/schemas/sitemap/0.9')
for url in sitemap_urls(CFG,PAGES):
 item=SubElement(urlset,'url');SubElement(item,'loc').text=url
(ROOT/'sitemap.xml').write_bytes(b'<?xml version="1.0" encoding="UTF-8"?>\n'+tostring(urlset,encoding='utf-8'))
(ROOT/'robots.txt').write_text('User-agent: *\nAllow: /\n\nSitemap: '+CFG['domain'].rstrip('/')+'/sitemap.xml\n')
