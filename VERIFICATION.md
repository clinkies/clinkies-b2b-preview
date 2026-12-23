# Verification — editorial redesign, 22 December 2026

Build and all three validation scripts pass for25 pages. Static checks cover unique metadata, oneH1, en-AU, noindex, canonical/OG/JSON-LD, product comparisons, image files, internal destinations/fragments, central external destinations, no local forms and preserved CNAME. Preview sitemap contains no URLs.

Browser: all25 pages at1440,1280,768,390 and375px (125 checks) had no horizontal document overflow, oneH1 and loaded hero images. All pages were scrolled through; every image loaded. No console warnings/errors were observed. Mobile menu, Escape, native FAQ keyboard controls and desktop dropdowns were checked. Shared product, wedding and manufacturing layouts were visually reviewed on desktop/mobile.

Independent review against57049d4 found no Critical or Important issues. Original src/wholesale.html, styles.css and CNAME remain unchanged. New CSS overlays the approved editorial palette; all previous paths remain.

All25 external HTTP destinations returned200; mailto syntax only was checked. Public deployment and exact HTML equality are verified separately after pushing.

Local PerformanceObserver probes sampled homepage, product and manufacturing pages at1440/390px without resource caching or CPU/network throttling. These are local lab observations, not field CWV or an INP assessment. A single mobile homepage CLS outlier0.249 was not reproduced in five same-width cold reloads (all0) or four viewport transition checks. Production field testing remains necessary; no Core Web Vitals pass is claimed.

Product close-ups/confirmed dimensions, additional authorised client cases, before/after design assets and brand history remain material gaps. See MATERIALS-NEEDED.md. No new prices, ratings, fake cases or unsupported factory facts were added.

## Contrast correction follow-up

The earlier checks missed actual text contrast on preserved wholesale sections. A browser computed-style regression scan reproduced ivory text on ivory cards and charcoal text on a charcoal quality panel. Explicit light/dark foreground palettes now correct those sections, secondary labels and notes. Card padding and dark CTA hierarchy were repaired. Homepage decorative marks were darkened; guide product cards no longer inherit the homepage last-card mobile span.

A read-only DOM contrast probe is stored in scripts/contrast-probe.js for browser-driven regression checks. It composites solid background colours through ancestors and checks ordinary text at4.5:1, large text at3:1. Image/gradient backgrounds and general accessibility conformance require visual review. All25 pages at five widths passed this text scan and document-overflow checks. The three supplied problem regions were also visually checked. This is not an exhaustive WCAG certification.

Local CSS caching was observed during verification. Generated stylesheet/script URLs now use content fingerprints; check_site.py verifies that each fingerprint matches its file. This prevents a fresh page from silently using an old style version after deployment.

## Indexing release — explicit owner instruction

On 22 December 2026 the owner replaced the prior preview-only instruction and requested all25 existing pages open for crawling and indexing. All25 current approvals are true, preview is false, generated robots meta tags are index,follow, the XML sitemap contains all25 verified self-canonical pages, and robots.txt allows public crawling. Canonical URLs, page paths, CNAME and DNS remain unchanged. The footer preview label was removed.

Four indexing-policy tests cover approved live pages, preview overrides, unapproved/unverified exclusions and cross-domain canonical exclusion from the sitemap. Existing HTML/metadata/link checks now validate the configured robots state instead of requiring preview noindex. Search engine submission and actual indexing are separate from this release; neither is claimed.

## Button refinement — 23 December 2026

Removed decorative external-link and text-link arrows from shared generated components. Functional menu disclosure indicators remain. Primary CTAs now use warm orange (#B94C18) with ivory text (contrast approximately4.82:1),6px corners, stronger type, consistent padding and subtle hover states; secondary CTAs retain a neutral outline. Header, footer and preserved wholesale CTAs use the shared system.

All25 pages across1440/1280/768/390/375px passed browser text-contrast and document/button-overflow checks (125 combinations). No decorative arrows remain in link text; no console warnings/errors observed. Canonicals, all25 index,follow decisions, transaction destinations and CNAME remain unchanged.
