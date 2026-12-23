---
name: awwwards-sotd-design
description: >-
  Senior art-director workflow for designing websites at the level of Awwwards Sites of the Day — premium, cinematic, editorial, award-calibre landing pages and multi-page sites — built in Figma (default) or as front-end code. Covers brand-asset intake, live reference teardown, a single signature concept, scroll storyboarding, hero explorations, numeric craft specs for 1440/1920 desktops and mobile, interaction and motion design, and a harsh jury review loop with screenshots. Use this skill whenever the user asks to design, redesign, or "refazer" a website, homepage, landing page, or hero; says the UI is ugly, generic, template-like, "péssima", "horrível", "AI-looking" or "sem graça"; mentions Awwwards, SOTD, FWA, CSS Design Awards, "nível premiado", "alta qualidade", "premium", "high-end"; or hands over a brand guide, logo, or moodboard and expects a site. Prefer it over generic UI skills for any marketing or brand website, even when the user only says "make the site".
---

# Awwwards SOTD design

A Site of the Day is not a page with more effects. It is **one idea, executed with
total conviction, at a scale and finish a template never reaches**. Juries score
Design (40%), Usability (30%), Creativity (20%) and Content (10%), and sites that win
typically average 7.5+ with Design at 8+. Every step below exists to hit that bar.

Reply to the user in their language. Keep process talk short; show work.

## Why designs fail this bar (read first)

These are the failure patterns that turn a competent page into a forgettable one.
They come from real post-mortems, including a full homepage the user called
"horrível":

1. **No brand intake.** An identity existed (logo, palette, type, graphic system,
   photography, even website concepts), but a new one was invented instead.
2. **Document, not experience.** Each section had the same skeleton: small label
   (`01 — Title`), H2, content row. Six times. The repeated skeleton *is* the template smell.
3. **SaaS blocks.** Stats row, three cards, logo wall, three story cards and an
   accordion. These are modules, not design.
4. **Timid scale.** A 128px headline on a 1920 canvas (6% of width) and photos boxed at
   700px. Award heroes use 180–360px type or full-bleed imagery that owns the viewport.
5. **Noise.** Mono captions, credits, placeholder tags and micro-labels everywhere.
   Every small text competes with the one thing that matters.
6. **Weak imagery.** Low-resolution, inconsistent stock or archive photos, cropped
   politely. Imagery is half of the Design score.
7. **Decoration as system.** A pattern used as wallpaper, not as a device that does
   narrative work.

If your output shows two or more of these, it is not done.

## The workflow

Work in this order. Each phase has a visible artefact, so the user can redirect early.

### 0. Intake: find what already exists

Before designing anything, look for the brand. Check folders the user mentions, the
Figma file's pages, attachments and the repo for logo files, brand guidelines,
palettes, type specs, graphic elements, photography, motion studies, copy decks and
earlier website concepts. Render SVG or PDF slides to PNG to read them. Headless Edge
or Chrome with `--headless=new --screenshot` works on Windows.

Write a short **brand digest**: the symbol and its meaning, colours *with
proportions*, type pair and scale, graphic devices, photographic direction, motion
principles, voice and any website direction already sketched. The identity designer's
decisions are constraints; your job is to stage them, not replace them.

If nothing exists, say so and ask once for a logo, colours and fonts. If the user
wants you to proceed anyway, derive a minimal system from the concept in phase 2.

### 1. Direction and references, chosen for this brief

Every site gets references selected for *its* brief. Never reuse the last project's
direction by default. `references/direction-library.md` holds nine directions:
- hand-made world
- typography-led
- data as spectacle
- product and matter
- cinematic photo
- quiet institutional
- Swiss technical
- collage
- heritage ornament

For each direction it lists when it fits, its devices and its asset needs, plus a
scoring table that maps brief signals to directions.

1. Score the directions against the brief, the audience and the **assets you actually
   have**. A photo-led direction with stock or AI-generated photos fails. Choose a
   primary direction and at most one secondary.
2. Build a **per-project reference board** in Figma with 2–3 recent Awwwards winners
   per shortlisted direction. Use `scripts/awwwards_refs.py` (`list sotd|sotm|soty`,
   then `fetch <dir> <slugs> --per-site 3`). It downloads Awwwards' curated gallery
   screenshots and a contact sheet, which beats screenshotting live sites (those return
   preloaders and cookie banners).
3. If the user asked you to decide or to adapt per project, pick the direction yourself,
   state why in two lines, and show the board so they can redirect. Otherwise let them
   choose or mix.

Then study 6–10 of those references closely. For each one, note:

- **The device:** what single idea makes it memorable?
- Hero composition: type size as a percentage of viewport width, and image share of the
  first viewport.
- Navigation weight, and how much UI chrome is visible.
- Section rhythm: how many distinct layout archetypes, and where the set pieces sit.
- Signature interaction or motion.

`references/sotd-patterns.md` has the current pattern catalogue and a teardown
template. Extract principles. Never copy layouts, assets or copy.

### 2. Concept: one sentence and three moments

Write the **concept** as one sentence: *what the site is about, and the single visual
device that carries it.* Derive it from the brand digest. The best devices are already
in the identity, waiting to be staged. For example, a symbol that is a window becomes a
hero where the symbol masks a colour photograph over a monochrome one, and a "horizon
line" graphic becomes the divider every image and headline aligns to.

Then name three **signature moments**: the opening (hero), one mid-page set piece and
the closing. Everything else is supporting cast and should be quieter.

State concept and moments to the user in a few lines and proceed. Don't run an
interview.

### 3. Storyboard the scroll as scenes

Plan the page as a film, not a stack. Write a table with one row per scene: purpose,
archetype, scale (XL/L/M), density (sparse/dense), tone (light/dark/image),
and motion. Rules of rhythm:

- No archetype twice in a row; at most twice per page.
- Alternate density and tone. Never three light, sparse, text-led scenes in a row.
- At least three full-bleed image scenes on a marketing homepage.
- One idea per viewport. If a scene needs two headlines, it is two scenes.
- Proof (numbers, partners, studies) gets *staged*: a number at 300px with one line,
  not a row of four.

Pick archetypes from `references/section-archetypes.md` (30+ patterns with geometry,
type sizes and motion). Avoid the banned defaults listed there.

### 4. Hero explorations before the page

Build **2–3 distinct hero directions** as full first-viewport frames (1920×1080 or
1440×900), each with real type, real imagery and the logo. Screenshot them side by
side, score them with the jury rubric, and pick one (or show the user if the choice is
genuinely theirs). A great hero sets scale, tone and craft for everything after it;
a page built on a weak hero cannot be rescued.

Hero rules learned from jury feedback:
- **Reading order follows importance.** The headline is read first, then one supporting
  sentence, then the CTA. Don't place body copy above or before the headline in the
  eye's path.
- **Devices must frame the subject.** A mask or window that frames empty sky is
  decoration. Point it at people, hands or the product.
- **Type must not hide the subject.** Re-crop the photo so the headline sits on calm
  areas.
- **Name the product and the place in the hero.** Sceptical audiences need the concrete
  noun ("Name, a booking tool for small clinics") within five seconds.
- **Authenticity beats polish for sceptical audiences.** If the imagery is AI-generated
  or stock and the audience distrusts hype, flag it and recommend a real documentary
  shoot. Keep using the best available images in the meantime.

Expect the first pass to score 5–7 with an honest critic. That is normal; iterate.

### 5. Build the page

Follow `references/craft-specs.md`. It holds the numeric rules: type ramp per
breakpoint, grid, spacing scale, image share, text-over-image legibility, button and
nav sizing, colour proportions, and mobile. The essentials:

- Display type on desktop runs 160–360px (1920) or 120–280px (1440), with tight leading
  and negative tracking. Body is 18–22px. Use no more than three type sizes per viewport.
- Imagery covers at least 45% of the page area. Use full-bleed or deliberate,
  grid-breaking crops, never thumbnails in polite boxes. Use one consistent grade and
  light.
- Keep small text rare. Captions and labels appear only where they carry meaning.
  Placeholder and verification notes live **off-canvas** in a notes panel, never inside
  the design.
- Keep UI chrome light: thin nav, few buttons, one primary CTA style.
- Use the brand's graphic device as a *layout tool* (a mask, a divider, a transition, a
  reveal) more than as wallpaper.

**In Figma:** load `figma-use` before every `use_figma` call, plus
`figma-generate-design` for pages and `figma-use-motion` for timelines. Practical
recipes for full-bleed imagery, masks, scrims, sticky scenes, prototype interactions
and verification crops are in `references/figma-execution.md`. Build scene by scene and
screenshot each scene at full resolution before moving on.

**In code:** the same art direction applies. Use `build-awwwards-quality-sites`, `gsap`
and `cinematic-gsap-lenis-motion-system` for implementation patterns.

### 6. Interaction and motion

Design motion as part of the concept, not as garnish. The minimum set for this bar is:

- A choreographed hero intro (≤ 2.5s, content readable early).
- One scroll-linked set piece: a mask that expands, a pinned sequence, a horizontal
  gallery, or a number that counts with the scroll.
- Hover states that reveal something: an image preview on an index list, a mask, a
  cursor label.
- Page-level polish: a transition between pages or scenes, a sticky nav that adapts, and
  a reduced-motion path.

`references/sotd-patterns.md` lists interaction patterns with specs. In Figma, build them
as interactive components, prototype transitions and `figma-use-motion` timelines, and
write a short motion spec for developers.

### 7. Jury review: score honestly, fix, re-shoot

Screenshot every scene at **1:1 crops** (not just the full page; tall pages hide
defects), then score with `references/jury-rubric.md`:

- Design, Usability, Creativity and Content, each from 1 to 10, with reasons.
- The template smell test and the failure list above.
- The viewport-by-viewport checks: one idea per viewport, legibility over images, and
  rhythm.

For an independent eye, give a subagent the screenshots and the rubric, without your
reasoning, and ask for a harsh score. Give it the **brief facts** too: the audience,
hard requirements (for example a mandated second language), approved brand lines,
and where the imagery came from. Without them it reports false problems. Ship only when every category is at 8 or higher
and no smell-test item fails. Otherwise fix the three worst problems and re-shoot. Two
passes is normal.

### 8. Hand-off message

Tell the user the concept in two lines, the three signature moments, and what the user
must supply or verify (real photography, licences, facts), plus where the notes live.
Don't list every micro-decision. Never claim the work is award-winning; say it was
designed to that bar.

## Reference map

| File | Read when |
|---|---|
| `references/direction-library.md` | Phase 1: choosing a direction for this brief; building the reference board |
| `scripts/awwwards_refs.py` | Phase 1: list recent winners and download their gallery images and contact sheet |
| `references/sotd-patterns.md` | Phase 1–2 and 6: current SOTD patterns, teardown template, interaction catalogue |
| `references/section-archetypes.md` | Phase 3: choosing scenes; banned defaults |
| `references/craft-specs.md` | Phase 4–5: numbers for type, grid, imagery, colour, UI, mobile |
| `references/figma-execution.md` | Building in Figma: images, masks, scrims, prototypes, motion, QA crops |
| `references/jury-rubric.md` | Phase 4 and 7: scoring, smell test, critique prompt for a subagent |
