"""Indexing controls must fail closed for previews and unapproved pages."""
import unittest
from indexing import page_robots,sitemap_urls
class IndexingTests(unittest.TestCase):
 def config(self):return {'domain':'https://clinkies.com.au','preview':False,'robots':'noindex, follow','indexing':{'':{'approved':True,'verified_200':True,'canonical':'https://clinkies.com.au/'},'draft':{'approved':False,'verified_200':True,'canonical':'https://clinkies.com.au/draft/'}}}
 def test_live_approved_page(self):
  c=self.config();self.assertEqual(page_robots(c,''),'index, follow');self.assertEqual(sitemap_urls(c,[{'slug':''},{'slug':'draft'}]),['https://clinkies.com.au/'])
 def test_preview_overrides_approval(self):
  c=self.config();c['preview']=True;self.assertIn('noindex',page_robots(c,''));self.assertEqual(sitemap_urls(c,[{'slug':''}]),[])
 def test_unapproved_and_unverified_excluded(self):
  c=self.config();self.assertIn('noindex',page_robots(c,'draft'));c['indexing']['']['verified_200']=False;self.assertEqual(sitemap_urls(c,[{'slug':''},{'slug':'draft'}]),[])
 def test_cross_domain_canonical_not_in_sitemap(self):
  c=self.config();c['indexing']['']['canonical']='https://clinkies.com/';self.assertEqual(sitemap_urls(c,[{'slug':''}]),[])
if __name__=='__main__':unittest.main()
