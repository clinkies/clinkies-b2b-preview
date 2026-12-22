"""Shared page-level indexing policy for generation, auditing and validation."""
def page_robots(config,slug):
 if not config.get('preview',True) and config['indexing'][slug].get('approved'):
  return 'index, follow'
 return 'noindex, follow'

def sitemap_urls(config,pages):
 urls=[]
 for page in pages:
  slug=page['slug'];decision=config['indexing'][slug]
  canonical=config['domain'].rstrip('/')+'/'+(slug+'/' if slug else '')
  if page_robots(config,slug)=='index, follow' and decision.get('verified_200') and decision['canonical']==canonical:
   urls.append(canonical)
 return urls
