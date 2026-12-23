# Motion and choreography

Motion is hierarchy in time. Every animation should answer *what relationship am
I explaining?* — this came from that, these belong together, this is now
important. Motion that answers nothing is decoration, and decoration is the
first thing a jury discounts.

## Timing and easing

| Interaction | Duration |
|---|---|
| Micro (hover, focus, toggle) | 120–220ms |
| Element entrance / state change | 400–700ms |
| Section or page transition | 800–1400ms |
| Ambient / looping | 4–20s |

| Curve | Cubic-bezier | Use for |
|---|---|---|
| Expo out | `0.16, 1, 0.3, 1` | Entrances — the default good choice |
| Quart out | `0.25, 1, 0.5, 1` | Slightly softer entrances |
| Power4 in-out | `0.83, 0, 0.17, 1` | Page/section transitions, reveals |
| Smooth in-out | `0.65, 0, 0.35, 1` | Moves that start and end on screen |
| Overshoot | `0.34, 1.56, 0.64, 1` | Playful directions only |

Never ship `linear` (except for continuous loops like marquees) and never ship
the browser default `ease` — 300ms `ease` on everything is one of the clearest
signs a page wasn't art-directed. Things that leave the screen can be faster
(150–250ms) than things that enter.

## Choreography

- **Stagger everything that arrives together**: 40–80ms per element, 15–30ms per
  character. Simultaneous arrival reads as a page load; staggered arrival reads
  as composition.
- **Order by importance, not by DOM position.** The headline arrives first even
  if the eyebrow is above it.
- **Move less than you think.** 12–32px of translation with a fade is usually
  enough; 100px slides look cheap.
- **One hero moment per page.** A single ambitious sequence (pinned section,
  scroll-scrubbed transformation, kinetic headline) plus quiet, consistent motion
  everywhere else beats five competing effects.
- **Reveal on enter, once.** Elements that re-animate every time they scroll back
  into view become annoying by the second pass.
- **Hover states on everything interactive**, and make them specific: an
  underline that draws, an image that scales 1.0 → 1.03, a card that lifts with a
  real shadow change, an arrow that translates. A color fade alone is the
  minimum, not the goal.

## Scroll behavior

- Parallax works when layers move at *slightly* different rates (0.85×–1.15×).
  Anything more and the page feels broken.
- Pinned sections earn their cost when something actually transforms during the
  pin. Pinning to show three sequential paragraphs is a scroll tax.
- Horizontal scroll sections are memorable and easily overdone — one per site,
  with a visible progress cue.
- Smooth scrolling (Lenis) makes scroll-linked animation feel designed, but
  breaks anchor jumps and accessibility if wired carelessly. Always keep keyboard
  scrolling and `scroll-behavior` for in-page anchors working.

## Accessibility

Always ship a reduced-motion path — it's both an accessibility requirement and a
sign of craft:

```css
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: .01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: .01ms !important;
    scroll-behavior: auto !important;
  }
}
```

Reduced motion means *no movement*, not *no feedback* — keep opacity and color
transitions so states remain legible. Never animate anything that flashes more
than three times per second.

## Prototyping it in Figma

Figma is where the motion gets specified and approved. Build the states as real
frames or variants, then connect them.

```js
await node.setReactionsAsync([{
  trigger: { type: 'ON_CLICK' },
  actions: [{
    type: 'NODE',
    destinationId: targetFrame.id,
    navigation: 'NAVIGATE',
    transition: {
      type: 'SMART_ANIMATE',
      duration: 0.6,                       // seconds
      easing: { type: 'CUSTOM_CUBIC_BEZIER',
                easingFunctionCubicBezier: { x1: .16, y1: 1, x2: .3, y2: 1 } },
    },
  }],
}]);
```

- **Smart animate needs matching layer names** between the two frames. Rename
  before you prototype, not after.
- **Interactive components** carry hover/press states so every instance behaves
  correctly — build the states as variants, wire `ON_HOVER` once on the set.
- **Scroll behavior**: fixed position for nav, `scrollBehavior` on frames for
  sticky sections, and horizontal-scroll frames for carousels.
- Verify with `get_screenshot` on both the start and end frames — the transition
  can't be screenshotted, so the spec below is what actually gets implemented.

## The motion spec (handoff)

Motion that isn't written down doesn't get built. Put this on the Cover or
Foundations page:

```
Reveal (all sections)   opacity 0→1, y +24→0, 700ms, expo-out, stagger 60ms,
                        trigger: 20% in viewport, once
Hero headline           per-line mask, y 100%→0, 900ms, power4-out, stagger 90ms,
                        starts 200ms after load
Nav on scroll           background transparent→surface/base, blur 0→12px, 240ms
Card hover              y 0→-6, shadow sm→lg, image scale 1→1.04, 220ms quart-out
Page transition         overlay wipe from bottom, 600ms in / 500ms out, power4-in-out
Reduced motion          opacity only, 200ms, no translation
```
