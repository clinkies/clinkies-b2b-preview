# Verification record

Checked on 22 December 2026, before publication.

- Semantic structure: one H1, `lang="en-AU"`, all in-page anchors resolve, no duplicate IDs, five product cards, six manufacturing steps and ten FAQs.
- Preview indexing: `noindex, nofollow` in HTML.
- Media: twelve rendered image instances, eleven distinct local WebP assets. All twelve loaded successfully in the browser. Non-hero/header images use lazy loading. Files have intrinsic width and height attributes.
- External links: all eleven distinct HTTPS destinations used by the page returned HTTP 200, including five individual products, the pricing page, contact page and current quote destination.
- Planned permanent quote destination returned HTTP 404, so it is not used by the prototype.
- JavaScript: syntax check passed. All six quote links resolve to the configured fallback URL in the rendered DOM.
- Responsive browser checks: 320, 390, 768 and 1440 pixel viewports have no document horizontal overflow. Product cards, factory gallery and FAQ were inspected at mobile/desktop sizes.
- Interaction: mobile menu expands, closes after anchor selection, and closes on Escape with focus restored to the menu button. Native FAQ opens to reveal the purchase answer. Navigation and enquiry hrefs are present directly in HTML for operation without JavaScript.
- Browser console: no warning or error entries during the inspected local-page session.
- Editorial review: no Australian-made statement, capacity, certifications, employee count, factory area, customer metrics or specific prices. No blanket free physical sample promise. Test printing is conditional on order arrangements.
- Independent source review: no blocking defects reported.

These are browser and source checks, not a formal WCAG conformance audit or an across-all-devices guarantee. Live deployment must be verified separately; this file does not assert publication.
