# Typography

Most award-winning sites are typography and space. If the type is right, an
otherwise plain page looks designed; if it's wrong, no amount of gradient
rescues it.

## The scale

Pick a ratio and stay on it. Ratios that work for web: 1.25 (dense, editorial),
1.333 (general purpose), 1.5 (spacious), 1.618 (dramatic, few levels).

A working desktop scale at 1440 (ratio ≈1.4, hand-tuned at the top):

| Role | Size | Tracking | Leading |
|---|---|---|---|
| Display XL | 148–200 | −3% | 0.88 |
| Display L | 96–128 | −2.5% | 0.92 |
| H1 | 64–72 | −2% | 1.0 |
| H2 | 40–48 | −1.5% | 1.1 |
| H3 | 28–32 | −1% | 1.2 |
| Body L | 18–20 | 0 | 1.6 |
| Body | 16 | 0 | 1.6 |
| Caption | 13–14 | +1% | 1.4 |
| Label / eyebrow | 11–12 uppercase | +6 to +10% | 1.2 |

Two rules behind the numbers: **the bigger the type, the tighter the tracking and
leading** (large text has too much apparent space by default), and **the smaller
the type, the looser** (small text needs air to stay readable). Uppercase always
needs positive tracking.

Mobile: display drops to 48–72, body stays 16–17 (never below 15), and the leap
between levels compresses. Don't scale everything by the same factor.

Fluid CSS version:

```css
--display: clamp(3rem, 11vw, 12.5rem);
--h1:      clamp(2.25rem, 5vw, 4.5rem);
--body:    clamp(1rem, 0.95rem + 0.25vw, 1.125rem);
```

## Pairings that read premium

Two families is the limit; a mono for labels is a third only if the direction
earns it.

**Serif display + neutral sans**
- Instrument Serif + Inter Tight — modern editorial, works almost everywhere
- Fraunces (high optical size) + Archivo — warm, characterful
- Bodoni Moda + Inter — fashion, luxury, high contrast
- Newsreader + Schibsted Grotesk — journalistic, readable
- Gloock or Young Serif + DM Sans — contemporary, a bit softer

**Sans display + sans body**
- Archivo Expanded + Archivo — one family, two personalities, very safe bet
- Anton or Bebas Neue + Inter — poster energy, headline-only display
- Syne + Space Grotesk — art/creative studio
- Unbounded + Manrope — geometric, tech-forward
- Bricolage Grotesque (variable) + Inter — expressive, great for kinetic type

**Mono-led**
- JetBrains Mono / Geist Mono / IBM Plex Mono + a neutral grotesk
- Martian Mono for display, Inter for body — technical, distinctive

Only the first family in a pairing needs personality. A characterful body font
plus a characterful display font is a fight.

**Availability matters more than taste.** In Figma, verify with
`listAvailableFontsAsync` before committing (see `figma-build.md` §6). In a
published artifact, webfonts load only from Google Fonts — Fontshare, Adobe
Fonts, and self-hosted files will silently fail, so always give a real fallback
stack.

## Craft details that separate good from generic

- **Measure**: 60–75 characters for body. Anything wider is unread; anything
  narrower fragments.
- **One scale jump per screen.** A 200px headline next to 16px body is a design.
  48 / 32 / 24 / 16 all on one screen is a document.
- **Optical alignment.** Quotes, bullets, and round letterforms hang slightly
  outside the box. A quotation mark aligned mathematically looks indented.
- **Hanging punctuation and no orphans.** Break headlines manually where the
  meaning breaks — never leave one word on the last line.
- **Numerals**: tabular figures in tables and prices, proportional in prose.
- **Weight is hierarchy, size is hierarchy, color is hierarchy — use two, not
  three.** All three at once flattens the page.
- **Uppercase is for labels, never for sentences.**
- **Set a max line-length on the container, not on the text node**, so the
  layout stays responsive.

## Editorial devices worth stealing

- **The oversized pull quote** — 60–120px, no quotation marks, off-grid.
- **Serif/sans split in one line** — `Game. Set.` in the sans, `Smash.` in the
  serif italic. Set with per-range font in Figma (`setRangeFontName`).
- **Type as image mask** — a headline whose fill is a video or photograph.
- **The stacked lockup** — three lines, each a different size, left-aligned to
  the same rail, leading tight enough that they read as one shape.
- **Vertical/rotated labels** on the section edge, mono, 11px, uppercase.
- **Numbered sections** (01 / 02 / 03) in the margin — instant editorial credibility.
- **A run-in caption**: 12px mono label, then 16px body on the same baseline.

## Kinetic type patterns

- **Per-character reveal**: split into characters, stagger 15–30ms, translateY
  0.6em → 0, clip the parent so letters rise out of a mask.
- **Per-line mask reveal**: split into lines, each in a `overflow:hidden`
  wrapper, translateY 100% → 0, stagger 80ms. Reads more expensive than the
  character version and is safer with long copy.
- **Variable-weight on scroll**: map scroll progress to `font-variation-settings`
  weight or width. Needs a variable font.
- **Marquee at two speeds** in opposite directions, paused on hover.
- **Scale-on-scroll headline** locked to a pinned section.

In Figma, kinetic type is documented, not simulated: build the start and end
frames, connect them with smart animate, and write the timing into the motion
spec (`motion.md`) so the developer can implement it exactly.
