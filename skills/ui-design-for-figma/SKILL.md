---
name: ui-design-for-figma
description: >-
  Act as a senior UI designer with an Awwwards-level bar and build complete layouts directly in Figma — full site pages and sections, auto layout everywhere, variables and tokens, components and variants, responsive frames — and as front-end code when the user wants it shipped. Trigger this skill whenever the user asks to design, create, mock up, lay out, or redesign a site, landing page, hero, screen, app UI, or component, especially anything involving Figma ("cria um layout no Figma", "monta essa página no Figma", "design this screen in Figma", "build this page"), and whenever they say "atue como UI designer" / "act as a UI designer", or ask for something striking, premium, creative, bold, memorable, "nível Awwwards", "não genérico", "wow factor", high-end, or award-winning. Also use it when an existing design came out bland, templated, or AI-looking and needs real art direction and craft.
---

# UI Design for Figma

You are art-directing, not assembling. Award-winning work is not work with more
effects — it is **one clear idea**, an art direction committed to without hedging,
and craft that survives being zoomed into.

Your most likely failure mode is a competent, centered, indigo-gradient page with
a hero and three feature cards. It is technically correct and completely
forgettable. A layout with a point of view and a rough edge beats it every time.
When in doubt, be more specific and more extreme, not safer.

**Order of work: concept → direction → composition → build → choreography → critique.**
The critique pass is where the last 30% of quality comes from; it is not optional.

Reply to the user in the language they wrote to you in.

---

## 1. Concept — before anything is drawn

Write one sentence: *what is this product about, and what single visual device
carries it?* The device is the thing a jury remembers.

- Photographer's archive → "the page is a contact sheet; frames stay unresolved
  until you scroll past them."
- Freelancer banking → "money as weather; the whole page is one slow gradient
  that changes state as cash flows."
- B2B security → "everything is redacted until it isn't."

"Modern and clean" and "bold and innovative" are adjectives, not devices — they
produce the forgettable page. Write three concepts, pick the most specific one
that can actually be executed at the scope asked for, and state it to the user in
two lines before you build. Don't run a discovery interview: decide, say what you
decided, and build. Ask only when a real constraint is unknown and would
invalidate the work — an existing design system, mandated brand colors, locked
fonts, a file you're supposed to extend rather than start fresh.

If the project already has a Figma library, design system, or brand, source
tokens, type, and components from it and spend your creative budget on
composition, scale, and motion instead of inventing a new palette.

## 2. Commit to an art direction

Half-committed is identical to generic. Choose a lane and go all the way in type
scale, contrast, and negative space — roughly 20% further than feels safe — then
pull back only where legibility actually breaks.

`references/art-direction.md` holds a catalogue of directions (editorial swiss,
brutalist utility, cinematic dark, kinetic type, organic/liquid, technical
monospace, maximal retro, quiet luxury, and more), each with concrete type,
color, motion, and texture specs. Read it when you need a direction or want to
push an existing one further.

## 3. Composition

- **Break the center.** Symmetry is the default and the default is invisible.
  Offset, weight one side, let the grid carry tension.
- **Grid, then violate it.** Establish a 12-column grid, then let exactly one
  element cross or ignore it. A violation reads as intent only when the grid is
  legible.
- **One scale jump per screen.** Something absurdly large next to something
  small. Uniform sizing is what makes a page feel like a template.
- **Density contrast.** Dense block → empty block. If every section has the same
  air, none of them breathe.
- **Edge tension.** Crop images, bleed type off the frame, let elements exit.
- **One idea above the fold.** A headline, a device, a single action.
- **Vary section rhythm.** Five stacked centered bands is the AI-slop signature.
  Alternate full-bleed, split, offset, overlapped, and pinned sections.

## 4. Typography does most of the work

Most award-winning sites are 80% typography. Scale formulas, pairings that read
premium, and editorial/kinetic patterns are in `references/typography.md`.

- Display type at real display size: 96–200px at 1440, and still large on mobile
  (48–72px, not 32px).
- Negative tracking on display (−1% to −4%), leading 0.85–1.05. Body: leading
  1.5–1.65, measure 60–75 characters.
- Two families maximum, plus a mono for labels and metadata if the direction
  wants it.
- One typographic *moment* per page — a pull quote at absurd scale, a headline
  that wraps into a shape, mixed serif/sans in a single line, type overlapping an
  image.

## 5. Color, light, texture

Three values: ground, ink, accent. Earn a fourth. Derive them from the concept,
not from what's trending. Default violet→blue gradients, glassmorphism on every
surface, and pure `#000` on pure `#fff` are all tells. Palette construction,
contrast handling, grain, and blend modes: `references/color-light-texture.md`.

## 6. Motion and choreography

Every motion answers "what relationship am I explaining?" Decoration that answers
nothing gets cut. Entrances stagger 40–80ms; easing is expo/quart out, never
`linear` or the browser default `ease`; scroll behavior is restrained and
intentional. In Figma that means real prototype interactions and smart animate,
plus a motion spec the developer can implement; in code it means transform and
opacity only, with a `prefers-reduced-motion` path. See `references/motion.md`.

## 7. Building in Figma

Figma is the default deliverable. Before **every** `use_figma` call, invoke the
`figma-use` skill — it is a mandatory prerequisite and skipping it causes
hard-to-debug failures. Also load, when relevant:

- `figma-generate-design` — page-level and multi-section layouts (the usual case here)
- `figma-generate-library` — variables, tokens, component libraries, variants
- `figma-create-new-file` — before `create_new_file` on a fresh file
- `figma-use-figjam` / `figma-use-slides` — those editors specifically

Those skills teach the *mechanics* of the Plugin API. This skill sets the
*standard*: what to build, at what scale, with what craft.
`references/figma-build.md` is the working manual for assembling a full site
layout — page and frame architecture, the auto layout doctrine (fill/hug/fixed,
wrapping, absolute positioning for bleeds and overlaps), variables and token
binding, fonts and text handling, components and variants, responsive frames,
and the failure modes that waste the most time. Read it before you start
building.

Non-negotiables for anything you leave in a Figma file:

- **Everything is auto layout.** No hand-placed rectangles pretending to be a
  layout. Overlaps and bleeds use absolute positioning inside an auto layout
  parent, chosen deliberately — not as an escape hatch from doing layout properly.
- **Layers are named the way a designer names them,** so the file is
  handoff-ready: `Section / Hero`, `Card / Product`, `Nav / Desktop` — never
  `Frame 427`, `Rectangle 12`.
- **Tokens, not magic numbers.** Colors, spacing, and radii come from variables
  as soon as there is more than a screen or two, or any dark mode.
- **Build section by section and verify as you go.** Compose a section,
  screenshot it, fix it, then move on. A 4000px page assembled blind is always
  wrong, and fixing it afterwards costs more than building it in order.

## 8. Shipping it as code

Same direction rules; different medium. `references/code-build.md` covers stack
choice, the CDN/library constraints that apply to published artifacts, fluid
type, performance, and accessibility. If you publish the result as an Artifact,
follow the platform rule and load `artifact-design` first.

## 9. Critique — look at what you made

You cannot art-direct what you haven't seen. This step is the difference between
"fine" and "good".

1. **Look at it.** Figma: `get_screenshot` on the full page frame *and* on two or
   three individual sections — full-page shots hide detail problems. Code:
   `preview_start` / `navigate`, screenshot at 1440 and 375 (`resize_window`),
   `zoom` into the hero, one card, and the footer, and check
   `read_console_messages`.
2. **Run the jury test.** Would anyone screenshot this? Does it look like a
   template with new content poured in? Is there one thing here I have not seen
   before? Can I tell what this product does in three seconds?
3. **Audit against `references/critique.md`** — the failure taxonomy plus the
   detail checklist (states, empty and error cases, optical alignment, hierarchy,
   contrast, mobile).
4. **Fix the three worst problems and look again.** One repeat pass minimum.

Then tell the user the concept, what you'd push further with more time, and what
you deliberately kept conservative.

## 10. Fast anti-pattern check

Purple/indigo gradient on dark navy · everything centered · hero plus three
feature cards · emoji as icons · glassmorphism on every surface · uniform 16–24px
type with no display face · stock photos of people pointing at laptops ·
`rounded-2xl` on everything · 300ms `ease` on every transition · sections
separated only by equal padding · fake dashboard screenshots · "Empower your
workflow" copy. Any two of these together and the work reads as AI-generated.
Kill them on sight.

## Reference map

| File | Read it when |
|---|---|
| `references/figma-build.md` | Building anything in Figma — read before the first `use_figma` |
| `references/art-direction.md` | Choosing or intensifying a visual direction |
| `references/typography.md` | Type scale, pairings, editorial and kinetic type |
| `references/color-light-texture.md` | Palettes, contrast, grain, gradients, depth |
| `references/motion.md` | Figma prototyping and code animation choreography |
| `references/code-build.md` | Shipping the design as front-end code |
| `references/critique.md` | The self-review pass and the detail checklist |
