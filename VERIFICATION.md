# Verification — editorial redesign, 22 December 2026

Build and all three validation scripts pass for25 pages. Static checks cover unique metadata, oneH1, en-AU, noindex, canonical/OG/JSON-LD, product comparisons, image files, internal destinations/fragments, central external destinations, no local forms and preserved CNAME. Preview sitemap contains no URLs.

Browser: all25 pages at1440,1280,768,390 and375px (125 checks) had no horizontal document overflow, oneH1 and loaded hero images. All pages were scrolled through; every image loaded. No console warnings/errors were observed. Mobile menu, Escape, native FAQ keyboard controls and desktop dropdowns were checked. Shared product, wedding and manufacturing layouts were visually reviewed on desktop/mobile.

Independent review against57049d4 found no Critical or Important issues. Original src/wholesale.html, styles.css and CNAME remain unchanged. New CSS overlays the approved editorial palette; all previous paths remain.

All25 external HTTP destinations returned200; mailto syntax only was checked. Public deployment and exact HTML equality are verified separately after pushing.

Local PerformanceObserver probes sampled homepage, product and manufacturing pages at1440/390px without resource caching or CPU/network throttling. These are local lab observations, not field CWV or an INP assessment. A single mobile homepage CLS outlier0.249 was not reproduced in five same-width cold reloads (all0) or four viewport transition checks. Production field testing remains necessary; no Core Web Vitals pass is claimed.

Product close-ups/confirmed dimensions, additional authorised client cases, before/after design assets and brand history remain material gaps. See MATERIALS-NEEDED.md. No new prices, ratings, fake cases or unsupported factory facts were added.
