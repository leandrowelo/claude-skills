# Building a full site layout in Figma

The working manual for turning an art direction into a real, handoff-ready Figma
file. Read the sections you need; skim the rest.

**Contents**
1. Before you start
2. File and page architecture
3. Frame architecture for a web page
4. The auto layout doctrine
5. Bleeds, overlaps, and absolute positioning
6. Text and fonts
7. Variables and tokens
8. Components, variants, properties
9. Images, gradients, effects, grain
10. Responsive frames
11. Working method — batch, build in order, verify
12. Failure modes that cost the most time
13. Handoff polish

---

## 1. Before you start

- Invoke the `figma-use` skill before **every** `use_figma` call. It carries the
  current calling contract; this file only covers design construction.
- Confirm what you're building into: a new file (`figma-create-new-file` →
  `create_new_file`) or an existing one. If existing, inspect first —
  `get_metadata` for structure, `get_variable_defs` for tokens,
  `get_screenshot` for what the file actually looks like. Never bolt a new visual
  language onto a file that already has one.
- Check the fonts you intend to use are actually available (§6). Deciding the
  type direction before checking is the single most common way to lose an hour.
- Plan the sections before writing code. A landing page is usually: nav, hero,
  proof/logos, one big idea section, feature detail (2–3), demo/visual,
  testimonial, pricing (if any), CTA, footer. Vary their shape — see the
  composition rules in SKILL.md.

## 2. File and page architecture

Pages, in this order:

```
Cover            — 1600×960 frame, project name, direction in one line
01 Desktop       — the real screens
02 Responsive    — tablet/mobile frames
03 Components    — buttons, inputs, cards, nav; the working library
04 Foundations   — color, type scale, spacing, grid, icon set
99 Explorations  — killed directions, kept for the story
```

For a single-screen request, don't build all five — one page is fine. Scale the
structure to the ask.

```js
const page = figma.createPage();
page.name = '01 Desktop';
await figma.setCurrentPageAsync(page);   // async form is required
```

If you need to read across pages in a large file, `await figma.loadAllPagesAsync()`
first, or `getNodeByIdAsync` will fail on unloaded pages.

## 3. Frame architecture for a web page

```
Page / Home — Desktop            1440 wide · VERTICAL auto layout · height HUG
├── Section / Nav                width FILL · height HUG
├── Section / Hero               width FILL · height FIXED (e.g. 900) or HUG
│   └── Container                width FILL · maxWidth 1200 · centered
│       ├── Display / Headline
│       └── Row / Actions        HORIZONTAL auto layout
├── Section / Proof
└── Section / Footer
```

Rules that make this hold together:

- **The page frame hugs vertically** (`primaryAxisSizingMode = 'AUTO'`) and is
  fixed horizontally at the viewport width. Sections stack; the page grows.
- **Sections are full-bleed**: width FILL, their own background, their own
  vertical padding. Background color lives on the section, never on a floating
  rectangle behind it.
- **A container inside each section holds the content** at the real content
  width. Set the section's `counterAxisAlignItems = 'CENTER'` and give the
  container a fixed width (1200) — or give the container FILL width with
  `maxWidth = 1200`, which survives resizing better.
- **Standard geometry**: desktop frame 1440 (or 1512/1728 for a Mac-first
  audience), content 1200–1280, side margin 80–120, 12 columns, 24–32 gutter.
  Mobile frame 390, margin 20–24. Section vertical padding 120–200 desktop,
  64–88 mobile. Push these numbers when the direction calls for it — dense
  editorial layouts use 64px sections; luxury uses 240.
- **Layout grid on the page frame** so the file reads as designed and the
  developer sees the system:

```js
pageFrame.layoutGrids = [{
  pattern: 'COLUMNS', alignment: 'STRETCH', count: 12,
  gutterSize: 24, offset: 120, visible: true,
  color: { r: 1, g: 0, b: 0, a: 0.06 }
}];
```

## 4. The auto layout doctrine

Everything is auto layout. A layout built from absolutely positioned rectangles
looks identical in a screenshot and is worthless the moment anyone edits it.

```js
const s = figma.createFrame();
s.name = 'Section / Hero';
s.layoutMode = 'VERTICAL';            // set this FIRST
s.primaryAxisSizingMode = 'AUTO';     // height hugs content
s.counterAxisSizingMode = 'FIXED';    // width controlled by parent/self
s.counterAxisAlignItems = 'CENTER';   // center the container horizontally
s.itemSpacing = 32;
s.paddingTop = 160; s.paddingBottom = 160;
s.paddingLeft = 120; s.paddingRight = 120;
s.clipsContent = false;               // true only when you want to crop bleeds
parent.appendChild(s);
s.layoutSizingHorizontal = 'FILL';    // only AFTER appendChild
```

| Intent | Property |
|---|---|
| Direction | `layoutMode = 'VERTICAL' \| 'HORIZONTAL' \| 'NONE'` |
| Fill / hug / fixed | `layoutSizingHorizontal`, `layoutSizingVertical` = `'FILL' \| 'HUG' \| 'FIXED'` |
| Gap | `itemSpacing`; with wrapping, also `counterAxisSpacing` |
| Space-between | `primaryAxisAlignItems = 'SPACE_BETWEEN'` |
| Align along the axis | `primaryAxisAlignItems = 'MIN' \| 'CENTER' \| 'MAX' \| 'SPACE_BETWEEN'` |
| Align across the axis | `counterAxisAlignItems = 'MIN' \| 'CENTER' \| 'MAX' \| 'BASELINE'` |
| Wrapping grid | `layoutWrap = 'WRAP'` on a HORIZONTAL frame |
| Per-child stretch | `child.layoutGrow = 1` (fill along the axis) |
| Padding | `paddingTop/Right/Bottom/Left` |

**Ordering rules that cause most errors**

1. `layoutMode` on the parent **before** anything else about layout.
2. `appendChild` **before** `layoutSizingHorizontal = 'FILL'` on the child —
   FILL requires an auto layout parent, otherwise it throws.
3. Set `layoutSizingVertical = 'HUG'` only on frames whose children can define a
   height (a frame with no children can't hug).
4. `resize(w, h)` is for FIXED dimensions only; on a HUG axis it is overwritten.

**Card grids**: use a HORIZONTAL frame with `layoutWrap = 'WRAP'`, children set
to a fixed or min width, `itemSpacing` for the column gap and `counterAxisSpacing`
for the row gap. This behaves like a real CSS grid when the frame resizes, which
a row of three fixed cards does not.

## 5. Bleeds, overlaps, and absolute positioning

Overlap is a design tool — an image sliding under a headline, a card that breaks
its section, type crossing an edge. Do it *inside* auto layout:

```js
badge.layoutPositioning = 'ABSOLUTE';   // parent must have auto layout
parent.appendChild(badge);
badge.x = parent.width - 120;
badge.y = -40;
badge.constraints = { horizontal: 'MAX', vertical: 'MIN' };
```

The parent keeps its auto layout behavior; the absolute child floats with
constraints so it survives resizing. Set `clipsContent = true` on the parent when
you want the bleed cropped by the section edge, `false` when it should spill.

## 6. Text and fonts

Every font style you touch must be loaded first, and it must exist locally.

```js
const fonts = [
  { family: 'Instrument Serif', style: 'Regular' },
  { family: 'Inter Tight',      style: 'Medium'  },
];
const available = await figma.listAvailableFontsAsync();
const has = f => available.some(a =>
  a.fontName.family === f.family && a.fontName.style === f.style);
const missing = fonts.filter(f => !has(f));
if (missing.length) { /* stop and report — do not guess a substitute silently */ }
await Promise.all(fonts.filter(has).map(f => figma.loadFontAsync(f)));
```

A missing font is a hard stop for *writes*, not for rendering: Figma's server has
the font, so screenshots look right while `characters`, `fontSize`, and even
`insertCharacters` throw `Cannot write to node with unloaded font`. When the
brand's display face isn't installed locally, **clone existing frames** that
already use it (`node.clone()` preserves the type) and author new copy in a font
you do have — then tell the user which fonts to install.

Display type, in the plugin API:

```js
const t = figma.createText();
await figma.loadFontAsync({ family: 'Instrument Serif', style: 'Regular' });
t.fontName = { family: 'Instrument Serif', style: 'Regular' };
t.characters = 'Everything is a system';
t.fontSize = 148;
t.letterSpacing = { unit: 'PERCENT', value: -3 };
t.lineHeight   = { unit: 'PERCENT', value: 92 };
t.textAutoResize = 'HEIGHT';        // width from the layout, height from content
container.appendChild(t);
t.layoutSizingHorizontal = 'FILL';
```

Mixed styling inside one line (the serif/sans headline move) uses ranges:
`t.setRangeFontName(6, 12, { family: 'PP Eiko', style: 'Medium' })`,
`setRangeFills`, `setRangeFontSize`. Load every family/style used in any range.

Once there is more than one screen, create text styles
(`figma.createTextStyle()`) and apply them with `setTextStyleIdAsync` — a file
where headings are ad-hoc font sizes is not handoff-ready.

## 7. Variables and tokens

```js
const c = figma.variables.createVariableCollection('Color');
const light = c.modes[0].modeId;
c.renameMode(light, 'Light');
const dark = c.addMode('Dark');

const ink = figma.variables.createVariable('text/primary', c, 'COLOR');
ink.setValueForMode(light, { r: 0.04, g: 0.05, b: 0.05 });
ink.setValueForMode(dark,  { r: 0.96, g: 0.96, b: 0.93 });

// bind a fill
const paint = { type: 'SOLID', color: { r: 0, g: 0, b: 0 } };
node.fills = [figma.variables.setBoundVariableForPaint(paint, 'color', ink)];

// bind a number
const space = figma.variables.createVariable('space/xl', spacing, 'FLOAT');
space.setValueForMode(mode, 64);
section.setBoundVariable('itemSpacing', space);
section.setBoundVariable('paddingTop', space);
card.setBoundVariable('topLeftRadius', radiusVar);
```

Colors are 0–1 floats, not 0–255. If `setBoundVariable(field, variable)` is
rejected in the runtime you're on, pass an alias instead:
`{ type: 'VARIABLE_ALIAS', id: variable.id }`.

Name tokens semantically (`surface/raised`, `text/muted`, `accent/default`), not
by their value (`green-500`). Semantic names survive a rebrand; value names don't.
Collections worth having: `Color` (with Light/Dark modes), `Spacing`, `Radius`,
and `Breakpoint` if you're driving responsive frames from modes.

## 8. Components, variants, properties

```js
const base = figma.createComponent();
base.name = 'Button';
// build its contents as auto layout, then:
const variants = figma.combineAsVariants([restNode, hoverNode, disabledNode], page);
variants.name = 'Button';
```

Each component inside a variant set must be named as property pairs:
`Style=Primary, Size=L, State=Hover`. Figma derives the property panel from those
names, so inconsistent naming produces a broken set.

```js
const labelProp = base.addComponentProperty('Label', 'TEXT', 'Get started');
textNode.componentPropertyReferences = { characters: labelProp };

const iconProp = base.addComponentProperty('Show icon', 'BOOLEAN', true);
iconNode.componentPropertyReferences = { visible: iconProp };
```

Build components for anything that appears three or more times: button, input,
card, nav item, tag, avatar, footer link column. Below that threshold, a frame is
fine — premature componentisation slows the design down.

Cover the real states: default, hover, focus, active, disabled, loading, and for
inputs also filled and error. A file with only default states is a mockup, not a
design.

## 9. Images, gradients, effects, grain

```js
// image fill
const img = await figma.createImageAsync(url);      // or use upload_assets for local files
const { width, height } = await img.getSizeAsync();
rect.fills = [{ type: 'IMAGE', imageHash: img.hash, scaleMode: 'FILL' }];

// linear gradient — the transform is the part people get wrong
const leftToRight = [[1, 0, 0], [0, 1, 0]];
const topToBottom = [[0, 1, 0], [-1, 0, 1]];
node.fills = [{
  type: 'GRADIENT_LINEAR',
  gradientTransform: topToBottom,
  gradientStops: [
    { position: 0, color: { r: 0.02, g: 0.02, b: 0.03, a: 1 } },
    { position: 1, color: { r: 0.02, g: 0.02, b: 0.03, a: 0 } },
  ],
}];

// shadow and blur
node.effects = [
  { type: 'DROP_SHADOW', color: { r: 0, g: 0, b: 0, a: 0.18 },
    offset: { x: 0, y: 24 }, radius: 60, spread: -12,
    blendMode: 'NORMAL', visible: true },
  { type: 'LAYER_BLUR', radius: 40, visible: true },
];
```

Always screenshot after a gradient or effect — the transform matrices and blend
modes are easy to get subtly wrong and impossible to judge from code.

For grain, try Figma's native noise fill first; if the runtime doesn't expose it,
place a tiling grain PNG (`upload_assets`) as the top layer of the section at
6–10% opacity with `blendMode = 'OVERLAY'` and `isMask = false`. Grain is what
separates a flat gradient from one that looks printed.

## 10. Responsive frames

Design desktop first, then mobile — mobile is where the hierarchy gets tested.
Duplicate the desktop page frame, resize to 390, then fix, in this order:
type scale (display drops to 48–72), section padding (÷2), multi-column rows
(switch `layoutMode` to `'VERTICAL'`), nav (collapse to a menu), and any absolute
elements (they need new constraints or removal).

Don't ship a mobile frame that is just the desktop one squeezed. The mobile
version usually needs a different crop of the same idea, not a smaller copy.

## 11. Working method — batch, build in order, verify

- **One `use_figma` call does a lot.** Round trips are the slowest part of the
  job. Write a script that builds a whole section (or the whole page skeleton)
  and returns a compact summary of node ids, rather than a dozen small calls.
- **Build in order**: foundations (variables, type styles) → components →
  sections → page assembly. Building sections first means rebuilding them.
- **Verify visually after each section** with `get_screenshot`. Full-page
  screenshots hide detail errors — shoot individual sections too.
- **Return small payloads.** Return ids and a one-line summary, not whole node
  trees.
- **Leave the file where the user can see it**:
  `figma.viewport.scrollAndZoomIntoView([pageFrame])` and a `figma.notify()` at
  the end.

## 12. Failure modes that cost the most time

| Symptom | Cause / fix |
|---|---|
| `Cannot write to node with unloaded font "X"` | Font isn't installed locally. Clone frames that already use it; author new copy in an available font; ask the user to install it (§6). |
| SSE / `Invalid JSON: EOF while parsing a string` on the return | A returned string contains U+2028 (LINE SEPARATOR), often a soft line break in real copy. It looks like a size limit and isn't — the error column is identical on every retry. Return `encodeURIComponent(str)` for any text content and decode on this side. |
| `FILL` throws on a child | Parent has no auto layout, or you set sizing before `appendChild`. |
| Frame collapses to 0 height | `layoutSizingVertical = 'HUG'` on a frame with no children, or all children absolutely positioned. |
| Section background doesn't span the width | Color is on an inner container, not the section; or the section is HUG instead of FILL. |
| Text nodes overflow their container | `textAutoResize = 'WIDTH_AND_HEIGHT'` — switch to `'HEIGHT'` after setting FILL width. |
| Everything is 8px apart and looks flat | `itemSpacing` inherited from a default. Space is a design decision per section, not a global. |
| Deprecated-API warnings | Use the async forms: `getNodeByIdAsync`, `setCurrentPageAsync`, `getLocalTextStylesAsync`, `getLocalPaintStylesAsync`, `loadAllPagesAsync`. |

## 13. Handoff polish

Before calling it done:

- Layers named as a designer names them, in the order they appear.
- No `Frame 427`, no stray hidden nodes, no off-canvas leftovers.
- Variables bound for color, spacing, radius; text styles applied.
- All interactive elements have their states as variants.
- Desktop + mobile frames present and consistent.
- A short spec on the Cover page: the concept in one line, the type scale, the
  palette, the grid, and any motion notes (see `motion.md`).
- Screenshot the result and run the critique pass (`critique.md`) before you tell
  the user it's finished.
