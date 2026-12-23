# Thud: paused 2026-12-23

A concept landing page for a fictional cookie bakery. Vite, GSAP, Lenis.

## State
- Built: split butter/chocolate hero, one cookie that travels and rotates through three sections, comes close, then opens into a macro photo, flavour choice, order form (front-end validation only, sends nothing), footer, reduced-motion fallback.
- First screenshot pass at 3840x2160, 390x844 and 1440x900: no console errors, no horizontal overflow.
- Second-pass fixes are in the code but NOT verified (no build or screenshots since): display font on the chocolate half of the headline, hero sizing so "one big" clears the cookie, opaque iris for the macro handover, two-line section headings, phone order section overlap, prices in pounds.
- Not deployed. No Vercel preview yet.
- Not tested: form submission and errors, keyboard focus, reduced motion, the cut-out re-encode below.

## Photos (Pexels)
31116124 cut-out (about 2,325px of real cookie; JS and CSS cap display at that), 40864564 macro, 11154964 chunk, 13815328 rack.
Originals are not committed. To rebuild: download https://images.pexels.com/photos/ID/pexels-photo-ID.jpeg into a folder and run
`python3 -I scripts/images.py <folder>` (needs Pillow). The cut-out master is scripts/cookie-cutout.webp; scripts/cutout.py shows how it was made.
index.html is generated: edit scripts/markup.py, then `python3 scripts/markup.py`.

## Next steps
1. `npm ci && npm run build && npm run preview`, screenshot every section at 3840x2160 and 390x844, check the second-pass fixes.
2. Check the macro iris mid-scroll, the form, keyboard focus and reduced motion.
3. Deploy a Vercel preview (not production) and send the URL to the coordinator.
