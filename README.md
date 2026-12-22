# Clinkies brand website

A 25-page static Australian English brand and manufacturing website. It uses HTML5, CSS and a small navigation script. There are no forms, accounts, carts, payments or databases. Ordering, quotes and product configuration link to the official clinkies.com service.

## Edit and build

Python 3 standard library only; no npm dependencies or framework.

```sh
python3 scripts/build.py
python3 scripts/check_site.py
python3 scripts/check_home_redesign.py
python3 scripts/check_editorial_site.py
python3 -m http.server 8765
```

- `src/content.json`: editable, original page copy, FAQs, recommendations and page metadata.
- `src/site-config.json`: **single source of truth for every external link**, domain, language and preview robots setting. Change a link here, then rebuild. Generated HTML contains working links without JavaScript.
- `src/wholesale.html`: preserved original manufacturing-page main content. External links use `{{external:key}}` placeholders resolved by the builder.
- `scripts/build.py`: shared header, navigation, breadcrumbs and footer.
- `scripts/editorial_home.py`, `scripts/editorial_pages.py`: shared homepage/page components, style comparisons, FAQs and JSON-LD/OG/canonical metadata.
- `editorial.css`, `editorial-pages.css`: approved warm ivory, beige and charcoal design system and responsive layouts.
- `src/editorial-assets.json`: official photo provenance, responsive variants and dimensions.
- `assets/fonts/`: self-hosted Cormorant Garamond and Inter with OFL licences.
- `styles.css`: original manufacturing design, retained.
- `brand.css`: shared multi-page additions, with scoped classes to preserve the original design.
- `src/asset-dimensions.json`: intrinsic dimensions for local WebP assets.
- `PAGE-MANIFEST.json`, `URLS.md`: generated inventory of all 25 pages.
- `LINK-MAP.json`: generated internal and external link map.

Do not edit generated page HTML directly: a rebuild replaces it. Preserve `CNAME` (`clinkies.com.au`). GitHub Pages serves committed HTML from main/root; Python is only an authoring tool, never needed on the visitor's device or server.

## Preview and publishing

Every page is `noindex, nofollow`. `preview: true` and individual `indexing[slug].approved: false` in the central config keep previews closed. Self-canonicals are provisional. `sitemap.xml` is empty during preview; future entries require preview off, page approval, verified 200 and a self-canonical. This change does not approve any page for indexing. Do not remove this across the site without a page-by-page content, intent and search-value review. Weddings and corporate events reuse the main wedding and business pages, avoiding duplicate scenario pages.

GitHub is the code repository and prototype environment. Before commercial launch, deploy the generated static files to a commercial static host (for example Cloudflare Pages or Netlify), verify all URLs and TLS, then change DNS. Keep CNAME/DNS changes separate from this content update. No DNS changes are part of this build.

For WordPress migration: recreate shared header/footer in the theme, move the 25 page bodies into pages/templates with the same slugs, enqueue shared CSS and navigation JS, import the original WebP images, and preserve every external transaction URL. Use a shared options field for external links. Confirm redirects for any changed paths and retain noindex until the indexing review is signed off. Do not add WooCommerce or a second checkout merely to host this brand site.

## Content and assets

Official Clinkies product and process images only. No competitor imagery or generated factory pictures. Some official collection images are product mockups; they do not establish a customer relationship. Existing manufacturing copy is retained, with no new claims about Australian manufacture, factory size, certification, OEM capability or customer counts.

See `ASSET-SOURCES.md`, `MATERIALS-NEEDED.md` and `VERIFICATION.md` for provenance, gaps and verification scope. Exact product dimensions need confirmation because several official descriptions conflict with displayed construction/fit information; the pages identify known material, thickness and construction and direct buyers to confirm fit.

## One-command publishing

The local checkout tracks `origin/main`. After the one-time GitHub CLI authorisation, run `./scripts/publish.sh "Update description"` to build, check, commit and push. See [PUBLISHING.md](PUBLISHING.md). Repository credentials are configured locally and are never included in project files.
