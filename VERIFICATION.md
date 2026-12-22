# Verification — multi-page build, 22 December 2026

## Automated checks

`python3 scripts/build.py` generates 25 HTML pages. `python3 scripts/check_site.py` passes for all 25: unique titles/descriptions, one H1, en-AU, noindex, shared header/footer, no local forms, local image existence and intrinsic dimensions, every internal destination and fragment, configured external links and no UTM parameters. CNAME remains clinkies.com.au.

## Browser checks

All 25 routes loaded in the Codex browser at 1440 × 1000 and 390 × 844. No horizontal document overflow on any route. One H1 on each route. No broken loaded images or console warnings/errors observed. Image file paths are also checked statically, including lazy images.

Mobile navigation and nested product disclosure were opened and inspected. Shared FAQ disclosures use native details/summary. Homepage desktop/mobile and the preserved manufacturing page were visually inspected. Independent code review found three shared CSS collisions/contrast issues; outline buttons and new factory-gallery rules were scoped, and footer utility link colours corrected.

## Sources and limitations

Official product, collection and ordering destinations were fetched during development and returned HTTP 200; asset provenance is in ASSET-SOURCES.md. Exact dimensions are deliberately left for confirmation because official descriptions contain inconsistencies. No production lead time, physical sample entitlement, factory location/size/certification/OEM or customer counts were invented. The original wholesale main copy remains preserved.

All 25 pages remain noindex, nofollow. This is prototype verification, not a claim of exhaustive accessibility certification or search readiness. Live deployment is recorded separately after upload; local checks do not establish that production has updated.
