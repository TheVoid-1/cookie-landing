# Notes

## Checked (local production build, headless Chromium)
- Screenshots of the main scroll positions at 3840x2160, 390x844 and 1440x900: no console errors, no horizontal overflow.
- The travelling cookie stays within its 2325 px source (1 px of rounding) at 3840x2160, 1920x1080@2, 5120x2880, 1280x720@3 and 390x844@3.
- Cut-out edge at 100%: no halo seen on butter or chocolate; the mask is smoothed in scripts/images.py to remove stair steps.
- Form: empty, invalid and valid submissions; no request on submit.
- Keyboard tab order with visible focus; reduced motion shows static cookies.

- Scroll positions between sections at 390 and 3840: no readable text under the cookie in the frames sampled.

- Pickup calendar at 320, 390, 1440 and 3840: keyboard keys, Escape, past days disabled, not clipped; checked with the accessibility tree, not a real screen reader.
- Autofill styling checked by forcing Chrome's :-webkit-autofill state, not with a saved profile. A 35-character email fits at all four widths.

## Known weaknesses
- The macro handover is a circle that opens over the cookie. Halfway through it looks like a pasted disc.
- The macro and flavour photos are different cookies from the hero cookie.
- On phones, the scroll between hero and first section has a mostly empty butter area.
- On first load the desktop fetches two sizes of the cookie (900 and 1800).
- Photographers of three of the four Pexels photos are not confirmed.
- Not tested on real devices, Safari or Firefox.
- Text fades out while the travelling cookie passes it, so for part of a scroll some text is hidden.
