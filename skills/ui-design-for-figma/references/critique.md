# The critique pass

Run this on every deliverable before telling the user it's done. Look at the work
first — `get_screenshot` in Figma, a real browser screenshot in code — because
you cannot critique what you have only imagined.

## 1. The jury test (30 seconds, brutal)

1. **Would anyone screenshot this?** If nothing on the page is worth sharing,
   there is no design here yet.
2. **Does it look like a template with new content poured in?** Name the thing
   that couldn't be swapped into another brand. If you can't, that's the problem.
3. **Is there one thing here I haven't seen before?** One is enough. Zero isn't.
4. **Can I tell what this product does in three seconds?** Craft that obscures
   the message is decoration.
5. **Does the direction hold from the nav to the footer?** Most pages start
   strong and end as a generic link grid.

Answer these honestly. If three of five fail, the fix is compositional — go back
to concept and direction, don't polish.

## 2. The AI-slop detector

Each of these alone is survivable; two together and the work reads as generated:

- Violet/indigo gradient, especially on dark navy
- Everything centered, every section the same shape
- Hero + three feature cards + testimonial + CTA, in that order
- Emoji used as icons
- Glassmorphism on every surface
- No display type — everything between 14 and 32px
- `rounded-2xl` and a soft shadow on every element
- 300ms `ease` on every transition
- Sections separated only by equal padding, no rhythm
- Stock photography of people at laptops
- Fake dashboard screenshots with meaningless charts
- Copy like "Empower your workflow" / "Seamlessly integrate" / "Built for the
  modern team"
- Perfectly even spacing everywhere — no density contrast
- Icons from three different visual systems

## 3. Craft checklist

**Typography**
- One clear scale jump per screen; no four-level mush
- Negative tracking on display sizes, positive on uppercase labels
- Body measure 60–75 characters
- No orphans in headlines; manual breaks where meaning breaks
- Consistent alignment rails — things line up on purpose

**Layout**
- Grid is legible; violations look intentional
- Spacing comes from the scale, not from nudging
- Optical alignment corrected (icons, quotes, round shapes)
- Something bleeds, overlaps, or breaks the box somewhere
- Mobile is a redesign, not a squeeze

**Color and light**
- Ground and ink are tinted, not pure black/white
- Accent appears few enough times to still be an accent
- Contrast passes for body and for UI elements
- One light source; shadows all agree with it
- Dark mode (if present) is designed, not inverted

**States and edges** — the part that separates designers from decorators
- Hover, focus, active, disabled for every interactive element
- Loading, empty, and error states for anything that fetches
- Long-content stress test: a 60-character name, a 5-line title, 3 tags
- Short-content test: one item in a grid built for six
- Form validation and its message styling

**Detail**
- Layer names / class names are meaningful
- Icon set is one family, one stroke weight, optically sized
- Selection color, scrollbar, and focus ring match the direction
- Real copy, or clearly-labelled placeholder — never lorem ipsum in a final
- Favicon, page title, and meta/OG image if it's a shipping page

**Motion** (see `motion.md`)
- Nothing uses `linear` or default `ease`
- Entrances staggered, not simultaneous
- One hero moment, not five competing ones
- Reduced-motion path exists

## 4. Fix and re-look

Fix the three worst problems, then screenshot again. One repeat pass minimum —
the second look catches what the first one rationalised. Stop when the remaining
issues are preferences rather than defects.

## 5. What to tell the user

Close with a short, confident summary — not a changelog:

- **The concept and direction** in two lines, so they can judge the work against
  an intention rather than a vibe.
- **The two or three decisions that carry it** (the type scale, the crop, the
  one accent).
- **What you'd push further with more time**, and **what you deliberately kept
  conservative** and why.
- **Anything they need to supply** — real photography, brand fonts to install,
  final copy.

Don't apologise for the work and don't list every micro-decision. State the
direction, show the result, name the next move.
