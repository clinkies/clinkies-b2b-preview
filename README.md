# Clinkies — Manufacturing & Wholesale Preview

Buildless, responsive Australian English landing page. **Design prototype and testing only.** The production lead-generation page belongs on the Clinkies website.

## Files

- `index.html`: semantic page content, ten native FAQ disclosures, link fallbacks and `noindex, nofollow`.
- `styles.css`: responsive layouts, accessible focus indicators and reduced-motion support.
- `script.js`: central quote URL, progressively enhanced mobile navigation and footer year.
- `assets/`: locally hosted, optimised WebP images from Clinkies.
- `ASSET-SOURCES.md`: asset provenance and editorial boundaries.

No build, runtime dependencies, database, analytics, cookies, enquiry form, checkout or payment processing. Enquiry buttons navigate to the official website, where any subsequent interaction is governed by that site.

## Preview locally

```sh
python3 -m http.server 8765
```

Open `http://localhost:8765/` from this project directory. A file URL also works for the static page, but HTTP is preferred for testing.

## Change the quote destination

Edit **only `SITE_CONFIG.quoteUrl` in `script.js`** to update all six quote buttons when JavaScript is enabled:

```js
const SITE_CONFIG = Object.freeze({
  quoteUrl: 'https://clinkies.com/quote-custom-business-stubby-holders/'
});
```

Permanent destination once live: `https://clinkies.com/wholesale-custom-stubby-holders/`.

The permanent URL returned HTTP 404 during verification on 22 December 2026. The fallback returned HTTP 200. Keep the fallback until the new page is genuinely live.

HTML contains working fallback `href` values so enquiries still work without JavaScript. When the permanent page launches, also replace the old URL in `index.html` to update the no-JavaScript fallback. Navigation remains visible without JavaScript and FAQ disclosure uses native HTML.

## GitHub Pages

Use an independent public preview repository. Put `index.html`, `styles.css`, `script.js` and `assets/` at the publishing root. In **Settings → Pages**, choose **Deploy from a branch**, then the publishing branch and **/(root)**. Save and wait for the Pages deployment to finish. Relative asset paths support a repository subdirectory URL.

Do not configure a custom production domain for this prototype. Keep the robots meta directive while this remains a preview. `noindex` is a crawler instruction, not access control; the preview and public repository can be accessed by anyone with their URL.

## Content and purchasing details

Factory ownership and additional design/quality capabilities are supplied by the brand owner in the project brief. Manufacturing images are from the brand’s own manufacturing article and official media library; no competitor images or stock factory scenes are used. See the provenance file for exact URLs.

No local Australian manufacturing claim, factory size, employee count, capacity, certification, customer count or specific prices has been added. Product use cases are suggested purchasing scenarios, not claims of actual customer relationships. Testing is by arrangement; no universal free physical sample promise. Delivery estimates must be confirmed for the order. Website material uses differing timing wording, so this prototype deliberately avoids a fixed production/delivery promise.

## Migrate to WordPress

Recommended: a dedicated page template in a **child theme** or a small site-specific plugin, tested first on staging.

1. Create the page at `/wholesale-custom-stubby-holders/` on the Clinkies WordPress staging site.
2. Move the `<main>...</main>` content into a page template or Gutenberg custom HTML/blocks. Use the existing WordPress header and footer, or intentionally select a full-width template; avoid duplicate navigation, metadata and H1 headings.
3. Wrap the page in `.clinkies-b2b` and scope the stylesheet to that wrapper. Replace global selectors for `body`, headings and `.container` to prevent theme conflicts. If retaining this full layout, use a dedicated template that owns its page styles.
4. Upload the WebP files to the WordPress media library and replace local `assets/` URLs with the media URLs. Correct `width`/`height` to each file’s actual dimensions, retain descriptive alt text and below-fold lazy loading.
5. Enqueue CSS and JS through `wp_enqueue_style()` and `wp_enqueue_script()` on this page only. Keep JavaScript deferred. Remove this prototype’s mobile navigation script if the theme already supplies the header.
6. Set the approved permanent quote destination in the central configuration and HTML fallbacks. If the wholesale page itself contains the enquiry form, point CTA links to the form’s section anchor instead of linking back to the page top. Use the existing Clinkies form workflow; this prototype has no form or personal data handling to migrate.
7. Validate product links, mobile layouts, keyboard navigation, FAQs, print-testing wording, image attribution and page speed on staging.
8. Only after final approval, publish on the Clinkies domain, remove `noindex` from the **production** page, configure its self-referencing canonical, title and description using the site’s SEO plugin, and add it to the sitemap. Keep GitHub Pages `noindex` or retire the prototype.

No custom WordPress PHP is shipped here; the steps describe integration work for the existing theme.
