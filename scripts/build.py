"""Build static HTML from shared components and original, editable page content."""
import json,html,re,struct
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
CFG=json.loads((ROOT/'src/site-config.json').read_text()); PAGES=json.loads((ROOT/'src/content.json').read_text()); BY={p['slug']:p for p in PAGES}
PRODUCTS=dict(zip(['foldable','stitched','slim','standard','overlocked'],[p for p in PAGES if p.get('kind')=='product']))
e=html.escape
PATH=lambda slug:slug+'/' if slug else ''
def build(p):
 depth=len(p['slug'].split('/')) if p['slug'] else 0; prefix='../'*depth
 def link(slug):return prefix+PATH(slug) or './'
 def external(key,label,cls='button button-primary'):return f'<a class="{cls}" data-external="{key}" href="{e(CFG["external_links"][key])}">{e(label)}<span aria-hidden="true"> ↗</span></a>'
 def internal(slug,label=None,cls=''):return f'<a class="{cls}" href="{link(slug)}">{e(label or BY[slug]["name"])}</a>'
 def image(key,alt,hero=False):
  dimensions=json.loads((ROOT/'src/asset-dimensions.json').read_text())[key]
  w,h=dimensions['width'],dimensions['height']
  return f'<img src="{prefix}assets/{key}.webp" alt="{e(alt)}" width="{w}" height="{h}" '+('fetchpriority="high"' if hero else 'loading="lazy"')+' decoding="async">'
 def group(title,slugs):return f'<details class="nav-group"><summary>{title}</summary><div class="nav-dropdown">'+''.join(internal(s) for s in slugs)+'</div></details>'
 scenarios=['wedding-stubby-holders','business-stubby-holders']+[x['slug'] for x in PAGES if x.get('kind')=='occasion']
 header=f'''<a class="skip-link" href="#main">Skip to content</a><header class="brand-header"><div class="container brand-bar"><a class="brand" aria-label="Clinkies home" href="{link('')}">{image('logo','Clinkies',True)}</a><button class="brand-menu-toggle" aria-expanded="false" aria-controls="brand-nav">Menu <span aria-hidden="true">☰</span></button><nav id="brand-nav" class="brand-nav" aria-label="Main navigation">{group('Products',['products']+[x['slug'] for x in PRODUCTS.values()])}{group('Occasions',scenarios)}{group('Manufacturing',['wholesale-manufacturing','our-factory','manufacturing-process','quality-control'])}{group('Explore',['design-customisation','pricing','about','faq','contact'])}{external('quote','Request a Quote')}</nav></div></header>'''
 footer='<footer class="brand-footer"><div class="container"><div class="footer-heading">'+internal('','CLINKIES','footer-wordmark')+'<p>Your design. Our factory.<br>Custom neoprene stubby holders for Australia.</p>'+external('shop','Visit the Official Shop','button button-light')+'</div><div class="footer-sitemap">'
 for name,slugs in [('Discover',['','about','design-customisation','pricing','faq','contact']),('Manufacturing',['wholesale-manufacturing','our-factory','manufacturing-process','quality-control']),('Products',['products']+[x['slug'] for x in PRODUCTS.values()]),('Occasions',scenarios)]:
  footer+='<div><h2>'+name+'</h2>'+''.join(internal(s) for s in slugs)+'</div>'
 footer+='</div><div class="footer-bottom"><p>© Clinkies · Brand & manufacturing website · Preview</p><div>'+external('official','Official Website','text-link')+external('reviews','Reviews','text-link')+external('email','info@clinkies.com','text-link')+'</div></div></div></footer>'
 def faq(items):return '<section class="brand-faq container narrow"><div class="section-heading"><p class="eyebrow">A few useful answers</p><h2>Frequently asked questions</h2></div><div class="faq-list">'+''.join('<details><summary>'+e(q)+'</summary><p>'+e(a)+'</p></details>' for q,a in items)+'</div></section>' if items else ''
 def cards(keys):
  out='<div class="brand-products">'
  for key in keys:
   x=PRODUCTS[key];out+='<article class="product-card"><a class="product-image" href="'+link(x['slug'])+'">'+image(key,x['name'])+'</a><div class="product-copy"><p class="eyebrow">Custom neoprene</p><h3>'+internal(x['slug'])+'</h3><p>'+e(x['intro'].split('. ')[0])+'.</p>'+internal(x['slug'],'Explore this style','text-link')+'</div></article>'
  return out+'</div>'
 crumbs='<nav class="breadcrumbs container" aria-label="Breadcrumb">'+internal('','Home')
 if '/' in p['slug']:crumbs+=' <span>/</span> '+internal('products' if p['slug'].startswith('products/') else '', 'Products' if p['slug'].startswith('products/') else 'Occasions')
 if p['slug'].startswith('occasions/'):crumbs=crumbs.replace('href="'+link('')+'">Occasions','href="'+link('')+'#occasions">Occasions')
 crumbs+=' <span>/</span> <span aria-current="page">'+e(p['name'])+'</span></nav>' if p['slug'] else '</nav>'
 if p.get('kind')=='preserved':
  main=(ROOT/'src/wholesale.html').read_text().replace('src="assets/','src="'+prefix+'assets/')
  for key,url in CFG['external_links'].items():main=main.replace('{{external:'+key+'}}',e(url))
 else:
  key=p.get('cta','quote'); label=p.get('cta_label','Request a Quote')
  main='<main id="main"><section class="brand-hero container"><div class="brand-hero-copy"><p class="eyebrow">Clinkies / '+e(p['name'] if p['slug'] else 'Made personal')+'</p><h1>'+e(p['h1'])+'</h1><p class="brand-intro">'+e(p['intro'])+'</p><div class="hero-actions">'+external(key,label)+internal('products','Explore Our Products','button button-secondary')+'</div><p class="hero-note">Personalise and order through our official Clinkies shop.</p></div><figure class="brand-hero-image">'+image(p['image'],p['name']+' — Clinkies custom stubby holders',True)+'<figcaption>Clinkies / '+('Our production process' if p['image'] in ['printing','sewing','heat-press','print-sheet'] else 'Custom neoprene collection')+'</figcaption></figure></section>'
  if p.get('specs'):main+='<section class="spec-section container"><p class="eyebrow">At a glance</p><h2>Style specifications</h2><dl class="spec-grid">'+''.join('<div><dt>'+e(k)+'</dt><dd>'+e(v)+'</dd></div>' for k,v in p['specs'].items())+'</dl></section>'
  main+='<section class="brand-editorial container">'+''.join('<article><span class="section-number">0'+str(i+1)+'</span><div><h2>'+e(s['title'])+'</h2>'+''.join('<p>'+e(t)+'</p>' for t in s['paragraphs'])+('<ul>'+''.join('<li>'+e(t)+'</li>' for t in s.get('bullets',[]))+'</ul>' if s.get('bullets') else '')+'</div></article>' for i,s in enumerate(p['sections']))+'</section>'
  if p.get('gallery'):main+='<section class="container brand-factory-gallery" aria-label="Factory process photographs">'+''.join('<figure>'+image(k,{'printing':'Clinkies printing equipment','heat-press':'Clinkies heat transfer production equipment'}.get(k,k))+'<figcaption>'+e(k.replace('-',' ').title())+' / Clinkies factory</figcaption></figure>' for k in p['gallery'])+'</section>'
  if p.get('process'):
   steps=['Artwork Preparation','Digital Proof Approval','Print Testing','Printing & Sewing','Quality Inspection','Packaging & Delivery']
   main+='<section class="process-strip container"><p class="eyebrow">From brief to finished holder</p><h2>The six production stages</h2><ol>'+''.join('<li><span>0'+str(i+1)+'</span><h3>'+s+'</h3></li>' for i,s in enumerate(steps))+'</ol></section>'
  if p.get('products'):main+='<section class="container brand-range"><div class="section-heading"><p class="eyebrow">Find your fit</p><h2>'+('Explore the range' if p.get('kind')=='home' else 'Styles to consider')+'</h2><p>Compare construction and finish, then confirm fit and current options in the official shop.</p></div>'+cards(p['products'])+'</section>'
  if p.get('kind')=='home':main+='<section id="occasions" class="container occasion-section"><div class="section-heading"><p class="eyebrow">Made for your moment</p><h2>Who are you creating for?</h2></div><div class="occasion-grid">'+''.join('<a class="occasion-card" href="'+link(s)+'">'+image(BY[s]['image'],BY[s]['name'])+'<h3>'+e(BY[s]['name'])+' <span aria-hidden="true">↗</span></h3></a>' for s in scenarios)+'</div></section>'
  main+=faq(p.get('faqs',[]))
  if p.get('related'):main+='<section class="container related-section"><p class="eyebrow">Keep exploring</p><h2>More from Clinkies</h2><div class="related-grid">'+''.join('<article><h3>'+internal(s)+'</h3><p>'+e(BY[s]['intro'].split('. ')[0])+'.</p>'+internal(s,'Read the guide →','text-link')+'</article>' for s in p['related'])+'</div></section>'
  main+='<section class="brand-final"><div class="container"><p class="eyebrow">Make it yours</p><h2>Ready to bring your idea to life?</h2><p>Choose your next step on the official Clinkies website.</p><div class="hero-actions">'+external(key,label,'button button-light')+(external(p['collection'],'Shop the Collection','button button-outline') if p.get('collection') else external('contact','Talk to Clinkies','button button-outline'))+'</div></div></section></main>'
 description=p['description']; description=description if len(description)<180 else description[:156].rsplit(' ',1)[0]+'.'
 doc=f'''<!doctype html><html lang="en-AU"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="{CFG['robots']}"><title>{e(p['title'])}</title><meta name="description" content="{e(description)}"><meta name="theme-color" content="#183633"><link rel="icon" href="{prefix}assets/logo.webp"><link rel="stylesheet" href="{prefix}styles.css"><link rel="stylesheet" href="{prefix}brand.css"><script src="{prefix}script.js" defer></script></head><body>{header}{crumbs}{main}{footer}</body></html>'''
 target=ROOT/p['slug'];target.mkdir(parents=True,exist_ok=True);(target/'index.html').write_text(doc)
for p in PAGES:build(p)
manifest=[{'name':p['name'],'path':'/'+PATH(p['slug']),'url':CFG['domain']+'/'+PATH(p['slug']),'kind':p.get('kind','guide')} for p in PAGES]
(ROOT/'PAGE-MANIFEST.json').write_text(json.dumps(manifest,indent=2)+'\n')
(ROOT/'LINK-MAP.json').write_text(json.dumps({'internal':manifest,'external':CFG['external_links']},indent=2)+'\n')
(ROOT/'URLS.md').write_text('# Clinkies page URLs\n\nAll 25 pages remain `noindex, nofollow` during preview.\n\n'+''.join('- ['+p['name']+']('+p['url']+')\n' for p in manifest))
print('Built',len(PAGES),'static pages')
