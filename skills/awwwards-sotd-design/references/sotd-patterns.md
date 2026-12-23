# SOTD patterns, teardown template and interaction catalogue

Patterns observed across recent Awwwards Sites of the Day (2025–2026), for example
Belgrade Arbor (Square43), DashDigital's "Escape into the thriving wild", Nootturno
Experience (Active Theory), Neutomni, Cominvi (Holographik) and Mia Renard. Use them
to calibrate the bar, not as templates. Always re-check the live list. Trends move.

## Contents
1. What winners have in common
2. Hero families
3. Mid-page set pieces
4. Interaction catalogue
5. Teardown template

---

## 1. What winners have in common

- **One unmistakable device.** You can describe the site in one sentence ("the
  building grows out of the type", "everything is seen through a window").
- **Extreme scale contrast.** Headlines span 60–100% of viewport width, and body copy
  sits next to them at 18px. Nothing is medium.
- **Imagery owns the screen.** Full-bleed photography, film or 3D render in the first
  viewport. When the hero is type-only, the type *is* the image (edge to edge,
  cropped, layered).
- **Minimal chrome.** The nav is a thin line: logo, 3–5 links, one CTA. Often
  white-on-image with blend or difference modes. No boxed nav bars.
- **Restricted palette.** Monochrome plus one material colour (sand, rust, moss,
  acid), or a full-colour photograph with type in paper/ink only.
- **Editorial typography.** A high-contrast serif or a characterful grotesk at
  display size; mixed italics; justified or stepped line breaks crafted by hand.
- **Narrative pacing.** Few sections, each a "scene" with one idea, with long
  transitions between them (pinned sections, masks, scrub).
- **Craft in the small things.** Custom cursor, page transitions, preloader that shows
  the brand mark, hover reveals, sound toggles, footers that end with a moment.

## 2. Hero families

| Family | Recipe | Fits |
|---|---|---|
| **Cinematic full-bleed + serif** | Full-viewport photo/film, bottom-left serif headline 160–260px (1920) in paper colour, a gradient scrim only behind type, tiny nav on top | Institutions, impact, travel, real estate |
| **Type as image** | One or two words at 300–500px spanning the width, cropped by the frame; an image or 3D object interleaved between letters (in front of some, behind others) | Studios, culture, product launches |
| **Window / mask** | A shape (often the logo) masks a second image or video; on scroll the mask scales until it fills the screen | Brands with a strong symbol |
| **Split horizon** | The screen is divided by one strong horizontal line; headline above, image below (or a reflection). The line becomes the page's divider system | Calm, editorial, "roots and horizon" stories |
| **3D object stage** | A single rendered object centred, rotating with the cursor; type orbits or sits in the corners | Products, tech |
| **Index hero** | Huge list of projects or chapters; hovering a line shows its image following the cursor | Portfolios, publications, research labs |
| **Collage / scatter** | 6–12 images floating at different depths; parallax on mouse; headline centred | Culture, festivals, fashion |

## 3. Mid-page set pieces

- **Sticky statement with scrolling images.** A big sentence pinned while photographs
  pass by it at different speeds.
- **Expanding mask.** An image starts as a small window and scales to full-bleed while
  the copy changes.
- **Horizontal gallery.** A pinned section that scrolls sideways, with large captions
  and an index counter (01/06).
- **Number as hero.** A single statistic at 280–400px counting up on scroll, one line of
  context, and the source in small type.
- **Word-by-word manifesto.** A long paragraph in display size whose words light up as
  you scroll (opacity 0.15 → 1).
- **Stacking cards.** Full-width panels that pin and stack on top of each other (for
  steps or principles).
- **Before/after or two-state.** A slider or scroll-driven reveal between two images
  (for example a classroom without the product and with it).
- **Product in context.** A real UI on a device or floating in the photograph, with
  annotations appearing on scroll.
- **Quote as full scene.** A portrait at full height on one side, a 72–110px quote on
  the other, and nothing else.
- **Closing moment.** The footer opens with the brand mark or wordmark at giant scale,
  or with a final full-bleed image and a single CTA.

## 4. Interaction catalogue

| Pattern | Spec |
|---|---|
| Preloader | Brand mark draws/assembles in 0.8–1.5s, then becomes the hero mask or nav logo (shared element) |
| Hero intro | Image scales 1.12 → 1 over 1.6–2s (expo out); headline lines rise 40–80px with 60–90ms stagger; nav fades last |
| Text reveal | Lines masked (overflow hidden), translateY 100% → 0, 0.9s, cubic-bezier(.16,1,.3,1) |
| Scroll mask | Clip shape scales from about 30% of viewport to 100%, scrubbed over 100–150vh |
| Parallax | Images move 8–15% slower than scroll; never on text blocks |
| Hover image preview | Index row hover shows an image (320–480px) that follows the cursor with lerp 0.1–0.15, scale 0.9 → 1 |
| Magnetic button | The button moves up to 8–12px towards the cursor within a 60px radius |
| Custom cursor | A 12–16px dot; grows to 80px with a label ("View", "Play", "Drag") over media |
| Link hover | Underline wipes left → right (0.4s); text swaps with a duplicate sliding up |
| Marquee | Slow (40–60s per loop), large serif, pauses on hover; one per page at most |
| Page transition | A panel or the brand shape wipes the screen (0.6–0.9s); the next page's hero intro continues the motion |
| Counter | Numbers count with the scroll, not on a timer, and settle with ease-out |
| Sticky nav | Hides on scroll down, shows on scroll up; switches ink/paper over dark and light scenes |

Easing defaults: expo-out `cubic-bezier(.16,1,.3,1)` for entrances and quart-in-out for
pins and masks. Never use linear except for marquees and progress bars.

## 5. Teardown template

Copy this table into your notes for each reference:

| Site | Device (1 line) | Hero type % of width | Image share, first viewport | Nav weight | Archetypes used | Set piece | Signature interaction | What to borrow (principle) |
|---|---|---|---|---|---|---|---|---|

End with three principles you will apply. They must be principles, not layouts:
"type crosses the image", not "copy their hero".
