"""Shared, server-rendered editorial components for the existing page routes."""
import html,json
from pathlib import Path
from editorial_home import PRODUCT_DETAILS
ROOT=Path(__file__).resolve().parents[1]
e=html.escape
STEPS=[('Artwork Preparation','Prepare the layout for the chosen holder, including safe areas around seams and edges.'),('Digital Proof Approval','Check names, spelling, image crop and placement. Production follows artwork approval.'),('Print Testing Where Appropriate','Discuss an order-specific test when a photograph, logo or larger run needs closer review.'),('Printing','Print transfer artwork and apply it to the printable fabric using heat-press equipment.'),('Sewing & Finishing','Construct the holder and finish the seams, base and edges for the selected style.'),('Quality Inspection','Review printing, stitching, base attachment and finished appearance.'),('Packaging & Dispatch','Pack the completed order and prepare it for the agreed delivery destination.')]
ALTS={'sewing':'Sewing printed neoprene stubby holders in the Clinkies factory','printing':'Clinkies sublimation printing equipment','heat-press':'Clinkies heat press used in custom stubby holder production','print-sheet':'Printed transfer artwork during Clinkies stubby holder manufacturing','customer-wedding':'Customer wedding holder with Mrs and Mrs Watkins lettering and botanical artwork','customer-overlocked':'Customer photo of two personalised 5mm overlocked holders','wedding-display':'Personalised wedding stubby holders displayed outdoors with flowers'}
def render_page(p,config,pages,products,link,external,internal):
 assets=json.loads((ROOT/'src/editorial-assets.json').read_text());depth=len(p['slug'].split('/'));prefix='../'*depth
 def img(key,alt='',hero=False,sizes='(max-width: 767px) 100vw, 45vw'):
  a=assets.get(key)
  if not a:
   d=json.loads((ROOT/'src/asset-dimensions.json').read_text())[key]
   return f'<img src="{prefix}assets/{key}.webp" width="{d["width"]}" height="{d["height"]}" alt="{e(alt or key)}" decoding="async" '+('fetchpriority="high"' if hero else 'loading="lazy"')+'>'
  return f'<img src="{prefix}assets/{a["file"]}" srcset="{prefix}assets/{a["small"]} {a["small_width"]}w, {prefix}assets/{a["file"]} {a["width"]}w" sizes="{sizes}" width="{a["width"]}" height="{a["height"]}" alt="{e(alt or ALTS.get(key,"Clinkies "+key.replace("-"," ")+" custom neoprene stubby holder"))}" decoding="async" '+('fetchpriority="high"' if hero else 'loading="lazy"')+'>'
 def heading(kicker,title,text=''):
  return '<div class="e-section-head"><div><p class="e-kicker">'+e(kicker)+'</p><h2>'+e(title)+'</h2>'+('<p>'+e(text)+'</p>' if text else '')+'</div></div>'
 def cards(keys):
  out='<div class="e-products p-products">'
  for key in keys:
   name,sell,thickness=PRODUCT_DETAILS[key];x=products[key]
   out+='<article class="e-product"><a class="e-product-image" href="'+link(x['slug'])+'">'+img(key,'Custom '+name.lower()+' neoprene stubby holder by Clinkies',sizes='(max-width: 767px) 45vw, 25vw')+'</a><div class="e-product-copy"><p class="e-material">'+thickness+'</p><h3>'+internal(x['slug'],name)+'</h3><p>'+e(sell)+'</p>'+internal(x['slug'],'Explore This Style','e-text-link')+'</div></article>'
  return out+'</div>'
 def comparison():
  s='<section id="style-comparison" class="e-section e-container">'+heading('Construction, compared','Find the right finish.','Choose the construction around your drink, print layout and the way you will use the holder.')+'<div class="p-table-wrap"><table><caption>Clinkies neoprene style comparison</caption><thead><tr><th scope="col">Style</th><th scope="col">Material</th><th scope="col">Construction</th><th scope="col">Design consideration</th></tr></thead><tbody>'
  notes={'foldable':'Two printed sides; useful for flat-packed event gifts.','stitched':'Wraparound artwork and an optional printed base.','slim':'Narrower layout; check the exact can or bottle first.','standard':'Wraparound artwork on a structured body.','overlocked':'Allow clear space near the overlocked top edge.'}
  for k,x in products.items():s+='<tr'+(' class="p-selected"' if x['slug']==p['slug'] else '')+'><th scope="row">'+internal(x['slug'],PRODUCT_DETAILS[k][0])+'</th><td>'+e(x['specs']['Thickness'])+' neoprene</td><td>'+e(x['specs']['Construction'])+'</td><td>'+notes[k]+'</td></tr>'
  return s+'</tbody></table></div><p class="p-note">Drink containers vary. Confirm current fit and dimensions for your chosen product before placing an order.</p></section>'
 key=p.get('cta','quote');label=p.get('cta_label','Get a Bulk Quote');product=p.get('kind')=='product';hero_key='wedding-display' if p['slug']=='wedding-stubby-holders' else p['image']
 s='<main id="main"><section class="e-container p-hero'+(' p-product-hero' if product else '')+'"><div><p class="e-kicker">Clinkies / '+e(p['name'])+'</p><h1>'+e(p['h1'])+'</h1><p class="e-lead">'+e(p['intro'])+'</p><div class="e-actions">'+external(key,label,'e-button')+(internal('products','Compare Styles','e-button e-button-secondary') if p['slug']!='products' else external('design','Design Your Own','e-button e-button-secondary'))+(external('email','Email Us','e-button e-button-secondary') if p['slug']=='contact' else '')+'</div></div><figure>'+img(hero_key,p['name']+' by Clinkies' if hero_key not in ALTS else '',True)+'<figcaption>'+e(p.get('photo_caption','Clinkies / '+('Construction & personalisation' if product else 'Made personal. Thoughtfully produced.')))+'</figcaption></figure></section>'
 if p.get('specs'):s+='<section class="p-specs e-container" aria-labelledby="specifications"><h2 id="specifications">Style specifications</h2><dl>'+''.join('<div><dt>'+e(k)+'</dt><dd>'+e(v)+'</dd></div>' for k,v in p['specs'].items())+'</dl></section>'
 if p['slug']=='products':s+='<section class="e-section e-container">'+heading('Five ways to make it yours','Explore the collection.')+cards(list(products))+'</section>'+comparison()
 elif p.get('products') and not product:s+='<section class="e-section p-range"><div class="e-container">'+heading('Recommended constructions','Styles for your plans.')+cards(p['products'])+'</div></section>'
 # Individual content stays in content.json; layout alternates reading, imagery and practical lists.
 s+='<section class="e-section e-container p-editorial">'
 for i,section in enumerate(p['sections']):
  s+='<article class="p-story"><div><p class="e-kicker">'+e(section.get('label',p['name']))+'</p><h2>'+e(section['title'])+'</h2></div><div>'+''.join('<p>'+e(t)+'</p>' for t in section['paragraphs'])+('<ul>'+''.join('<li>'+e(t)+'</li>' for t in section.get('bullets',[]))+'</ul>' if section.get('bullets') else '')+'</div></article>'
 s+='</section>'
 if p.get('design_directions'):
  s+='<section class="e-section p-directions"><div class="e-container">'+heading('A starting point for your artwork',p.get('directions_title','Choose your design direction.'))+'<div class="p-direction-grid">'+''.join('<article><h3>'+e(a)+'</h3><p>'+e(b)+'</p></article>' for a,b in p['design_directions'])+'</div></div></section>'
 if p.get('gallery'):
  s+='<section class="e-section e-container">'+heading('Inside production','Artwork, material & finishing.')+'<div class="p-gallery">'+''.join('<figure>'+img(k)+'<figcaption>'+e(ALTS.get(k,k))+'</figcaption></figure>' for k in p['gallery'])+'</div></section>'
 if p.get('process'):
  s+='<section class="e-section p-directions"><div class="e-container p-process-layout"><div><p class="e-kicker">From artwork to dispatch</p><h2>Seven considered stages.</h2><figure>'+img('heat-press')+'</figure></div><ol class="e-process">'+''.join('<li><h3>'+a+'</h3><p>'+b+'</p></li>' for a,b in STEPS)+'</ol></div></section>'
 if p.get('project'):
  proj=p['project'];s+='<section class="e-section e-container p-project"><figure>'+img(proj['image'])+'</figure><div class="e-story"><p class="e-kicker">A real customer photo</p><h2>'+e(proj['title'])+'</h2><p>'+e(proj['text'])+'</p>'+external('reviews','View Customer Reviews','e-text-link')+'</div></section>'
 if product:
  s+='<section class="e-section p-directions"><div class="e-container p-project"><figure>'+img(p.get('detail_image','sewing'))+'<figcaption>'+e(p.get('detail_caption','Shared production photograph: sewing at the Clinkies factory.'))+'</figcaption></figure><div class="e-story"><p class="e-kicker">Designed for the finish</p><h2>'+e(p.get('detail_title','From artwork to a finished holder.'))+'</h2><p>'+e(p.get('detail_text','Printing and finishing work together. Leave room around seams and important details, then review the complete layout in your digital proof.'))+'</p>'+internal('quality-control','Explore Quality Control','e-text-link')+'</div></div></section>'+comparison()
  s+='<section class="e-section e-container">'+heading('Other constructions','Compare related styles.')+cards([k for k in p.get('products',[]) if products[k]['slug']!=p['slug']])+'</section>'
 if p.get('faqs'):
  s+='<section class="e-section e-container e-faq"><div><p class="e-kicker">Useful answers</p><h2>'+e(p.get('faq_heading','Before you make it yours.'))+'</h2></div><div class="e-faq-items">'+''.join('<details><summary>'+e(q)+'</summary><p>'+e(a)+'</p></details>' for q,a in p['faqs'])+'</div></section>'
 if p.get('related'):
  s+='<section class="e-section p-related"><div class="e-container">'+heading('Keep exploring','A little more detail.')+'<div class="p-related-grid">'+''.join('<article><h3>'+internal(slug)+'</h3><p>'+e(pages[slug]['description'])+'</p>'+internal(slug,'Explore','e-text-link')+'</article>' for slug in p['related'])+'</div></div></section>'
 s+='<section class="e-final"><div class="e-container"><p class="e-kicker">Your next personal touch</p><h2>'+e(p.get('final_heading','Let’s make your idea a reality.'))+'</h2><div class="e-actions">'+external(key,label,'e-button')+external('contact','Talk to Clinkies','e-button e-button-secondary')+'</div></div></section></main>'
 return s

def seo_head(p,config,pages,prefix):
 root=config['domain'].rstrip('/')+'/';url=root+(p['slug']+'/' if p['slug'] else '');decision=config['indexing'][p['slug']];canonical=decision['canonical'];org=root+'#organisation'
 assets=json.loads((ROOT/'src/editorial-assets.json').read_text());key='wedding-display' if p['slug'] in ('','wedding-stubby-holders') else p['image'];photo=root+'assets/'+assets[key]['file'] if key in assets else root+'assets/'+key+'.webp'
 graph=[{'@type':'Organization','@id':org,'name':'Clinkies','url':config['external_links']['official'],'sameAs':[root],'logo':root+'assets/logo.webp','email':'info@clinkies.com','description':'Custom neoprene stubby holder brand with its own production factory, serving the Australian market.','areaServed':{'@type':'Country','name':'Australia'}},{'@type':'WebSite','@id':root+'#website','url':root,'name':'Clinkies Manufacturing & Design','publisher':{'@id':org},'inLanguage':'en-AU'},{'@type':'WebPage','@id':url+'#webpage','url':url,'name':p['title'],'description':p['description'],'isPartOf':{'@id':root+'#website'},'about':{'@id':org},'inLanguage':'en-AU'}]
 crumbs=[{'@type':'ListItem','position':1,'name':'Home','item':root}]
 if p['slug']:
  if p['slug'].startswith('products/'):crumbs.append({'@type':'ListItem','position':2,'name':'Products','item':root+'products/'})
  elif p['slug'].startswith('occasions/'):crumbs.append({'@type':'ListItem','position':2,'name':'Occasions','item':root+'#occasions'})
  crumbs.append({'@type':'ListItem','position':len(crumbs)+1,'name':p['name'],'item':url})
 graph.append({'@type':'BreadcrumbList','@id':url+'#breadcrumb','itemListElement':crumbs})
 if p.get('faqs'):graph.append({'@type':'FAQPage','@id':url+'#faq','mainEntity':[{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':a}} for q,a in p['faqs']]})
 # These are manufacturing guides, not offers for sale: no Product offers, price or rating data.
 return '<link rel="canonical" href="'+e(canonical)+'">'+''.join('<meta property="og:'+k+'" content="'+e(v)+'">' for k,v in {'title':p['title'],'description':p['description'],'image':photo,'url':url,'type':'website','locale':'en_AU','site_name':'Clinkies'}.items())+''.join('<link rel="preload" href="'+prefix+'assets/fonts/'+font+'-latin.woff2" as="font" type="font/woff2" crossorigin>' for font in ['cormorant-garamond','inter'])+'<script type="application/ld+json">'+json.dumps({'@context':'https://schema.org','@graph':graph},ensure_ascii=False).replace('<',chr(92)+'u003c')+'</script>'
