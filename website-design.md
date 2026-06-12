# Website Design Spec — Removals Company

A build prompt for Claude Code. Read this fully, then read `content.md` for all copy and the logo in `/images` for colour guidance, **before** writing any code.

---

## 0. Inputs you must use
- **All copy** comes from `content.md`. Do not invent copy. If a section in this spec has no matching content, omit the section rather than writing filler.
- **Colour** is anchored by the logo in the `/images` folder. The two brand values below are the spine of the palette — sample the logo to confirm and pull any secondary tones if present.
- **Hero and section photography** comes from `/images`. Use the highest-resolution photo available for the hero.

## 1. Subject & job
A modern, clean, professional removals (moving) company. The page's single job: make a stressed person about to move their home or office feel this firm is calm, capable, and worth a quote request. Audience is homeowners and office managers, not logistics nerds — so the voice is reassuring and concrete, never jargon-heavy.

The thesis of the hero is **trust through competence shown, not claimed**: a real, large photograph of the work (a loaded van, a wrapped sofa, movers mid-lift) doing the talking, with copy kept short over it.

## 2. Palette
Derive everything from the logo. Anchor values:

| Token | Hex | Role |
|---|---|---|
| `--green` | `#8ac400` | Primary accent — CTAs, links, active states, the one bright note. Used sparingly. |
| `--olive` | `#1c2804` | Deep brand dark — headings, footer, hero overlay base, primary text on light. |
| `--paper` | `#fbfcf8` | Page background — a barely-warm off-white, *not* cream (#F4F1EA is a banned default). |
| `--ink` | `#222a16` | Body text — softened near-black tinted toward olive, never pure #000. |
| `--mist` | `#eef1e6` | Section tints, card backgrounds, dividers. |
| `--line` | `#d8ddca` | Hairlines and borders. |

Rules: green is an accent, not a flood — if more than ~10% of a viewport is green, pull it back. Large dark fields use `--olive`, not black. Reserve full-saturation green for things that are clickable.

## 3. Typography
Pair deliberately. Avoid the AI-default high-contrast-serif-display look.

- **Display / headings:** a grotesque with character — **Hanken Grotesk** or **Space Grotesk** (Google Fonts). Tight tracking on large sizes, weight 600–700. This carries the "modern, engineered, reliable" feel better than a serif.
- **Body:** **Inter** or **Instrument Sans**, weight 400–500, generous line-height (1.6) for the reassuring/readable register.
- **Utility (small caps labels, eyebrows, stats):** the display face at small size, uppercase, letter-spacing ~0.12em, weight 600.

Type scale (desktop, rem): hero 4.5 / h2 2.75 / h3 1.5 / body 1.0625 / small 0.875. Scale hero down to ~2.5rem on mobile via `clamp()`. Set one clear scale and hold to it.

## 4. Layout
Generous whitespace, confident left-aligned headings, a 12-col grid (max content width ~1200px, comfortable gutters). One-column stack on mobile.

```
DESKTOP
┌─────────────────────────────────────────┐
│ [logo]            nav links     [Get quote]│  sticky, transparent over hero,
├─────────────────────────────────────────┤  gains paper bg + shadow on scroll
│                                           │
│   BIG HERO PHOTO (full-bleed, ~85vh)      │
│   ┌─ olive→transparent gradient overlay ─┐│
│   │ eyebrow                              ││
│   │ Big headline (2 lines)               ││
│   │ subhead                              ││
│   │ [Get a free quote]  [Call us]        ││
│   └──────────────────────────────────────┘│
├─────────────────────────────────────────┤
│  trust strip: reviews / years / insured   │  thin band, --mist bg
├─────────────────────────────────────────┤
│  Services  — cards w/ photo + label       │  2–3 col grid
├─────────────────────────────────────────┤
│  How it works — steps (see §6)            │
├─────────────────────────────────────────┤
│  Why us / proof — photo left, copy right  │  alternating
├─────────────────────────────────────────┤
│  Testimonials                             │
├─────────────────────────────────────────┤
│  Final CTA band (--olive bg, green button)│
├─────────────────────────────────────────┤
│  Footer (--olive)                         │
└─────────────────────────────────────────┘

MOBILE: hamburger nav; hero ~70vh, single CTA primary + tel link;
everything single column; cards full width; sticky bottom "Get a quote" bar optional.
```

## 5. Signature element — the hero photo treatment
This is the one memorable thing; spend the boldness here and keep everything else quiet.

- Full-bleed hero photo, ~85vh desktop / ~70vh mobile, `object-fit: cover`.
- **Subtle slow zoom (Ken Burns):** scale 1.0 → 1.06 over ~20s, `ease-in-out`, alternating direction, infinite. This is the "subtle animation for the photos" — keep it slow enough to be felt, not noticed.
- Olive gradient overlay (`--olive` at ~75% opacity bottom-left → transparent top-right) so white text stays legible without flattening the image.
- On scroll, a gentle parallax: hero photo moves ~15% slower than the page. Keep it mild.
- **Service/proof photos:** reveal on scroll — fade + 24px rise, plus a matching slow micro-zoom on hover (scale 1.04, 600ms ease). Stagger card reveals by ~80ms.

Motion discipline: these are the *only* animations. No bouncing, no sliding text letters, no scattered effects. All of it wrapped in `@media (prefers-reduced-motion: reduce)` → disable transforms, show static.

## 6. "How it works"
Use numbered markers (01 / 02 / 03) **only if `content.md` describes an actual ordered process** (e.g. quote → pack → move → done). If it does, number them — order carries real information here. If the content is just a feature list, drop the numbers and use plain cards. Don't number for decoration.

## 7. Copy rules
Pull verbatim from `content.md`. Where you control microcopy: active voice, sentence case, plain verbs. CTA says exactly what happens — "Get a free quote", not "Submit". The button that says "Get a free quote" leads to a form whose success state says "Quote request sent". Keep the reassuring register; specific beats clever ("Fully insured, family-run since 2009" > "Your trusted moving partner").

## 8. Quality floor (non-negotiable)
- Fully responsive, mobile-first; test 360px, 768px, 1280px.
- Visible keyboard focus states (green outline) on all interactive elements.
- `prefers-reduced-motion` respected everywhere.
- Semantic HTML, alt text on every photo, sufficient contrast (check green-on-white for text — it likely fails AA, so never set body/link text in `--green` on `--paper`; use `--olive` for text and reserve green for fills/borders/large UI).
- Lazy-load below-fold images; preload the hero image.

## 9. Stack
Single responsive site. Use whatever the project already uses; if greenfield, plain HTML/CSS + a touch of JS for scroll reveals and parallax (or a small lib like a 12kb scroll-trigger). Don't pull in a heavy framework for a marketing page unless the repo already has one.

## 10. Build order
1. Sample logo, lock the palette, wire up fonts and the type scale as CSS custom properties.
2. Hero with photo, overlay, Ken Burns, and copy — get this right first; it's the thesis.
3. Header (transparent → solid on scroll) + mobile nav.
4. Remaining sections from `content.md`, top to bottom.
5. Scroll reveals + reduced-motion guard.
6. Responsive pass at the three breakpoints; then a self-critique pass — remove one decorative thing that isn't earning its place.
