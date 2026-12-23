# Shipping the design as code

Use this when the deliverable is a working page rather than (or in addition to) a
Figma file. The art direction rules don't change; only the medium does.

## Choosing the stack

- **Existing project** — match it. Read the components, tokens, and conventions
  already there and extend them. A beautiful page built outside the project's
  system is a liability.
- **New, single page** — one HTML file with inline CSS and JS. Fastest to iterate,
  trivial to publish as an Artifact, no build step.
- **New, multi-page or app** — Vite + React (or the framework the user names),
  Tailwind only if the user already uses it. Tailwind's defaults push everything
  toward the generic look, so if you use it, define real tokens in the config and
  ban the default palette from the page.

If you publish as an Artifact, load the `artifact-design` skill first — that's a
platform rule, and it also calibrates how much design investment the page needs.

## Library constraints in published artifacts

A published artifact runs under a strict CSP. Scripts load only from
`cdnjs.cloudflare.com`, `cdn.jsdelivr.net/npm/`, `cdn.tailwindcss.com`, and
`code.jquery.com`; stylesheets only from `fonts.googleapis.com` (with faces from
`fonts.gstatic.com`). Everything else — unpkg, esm.sh, external images, fetches,
self-hosted fonts, Fontshare — fails silently. Inline all other CSS/JS and embed
assets as data URIs.

Practical consequences:

- **Fonts**: Google Fonts only. Always give a real fallback stack.
- **Images**: embed as data URIs, generate with SVG/canvas, or design without
  photography. External URLs will not load.
- **Animation**: GSAP (with ScrollTrigger and SplitText) and Lenis are available
  from the allowed CDNs; pin an exact version and load the UMD build before any
  inline script that uses it. If a plugin fails to load, fall back to
  IntersectionObserver + CSS transitions rather than shipping a broken page.
- **Downloads**: the sandbox blocks page-initiated downloads, so don't offer one.

## The baseline every page needs

```css
:root {
  --ground: #FBFAF7;  --ink: #141210;  --muted: #6B665E;  --accent: #E0491B;
  --display: clamp(3rem, 11vw, 12.5rem);
  --ease-out: cubic-bezier(.16, 1, .3, 1);
  --section: clamp(5rem, 12vw, 12.5rem);
}
:root:not([data-theme="light"]) { }          /* dark tokens under prefers-color-scheme */
* { box-sizing: border-box; }
body { background: var(--ground); color: var(--ink); margin: 0;
       font-synthesis-weight: none; -webkit-font-smoothing: antialiased; }
::selection { background: var(--accent); color: var(--ground); }
:focus-visible { outline: 2px solid var(--accent); outline-offset: 3px; }
img, video { max-width: 100%; display: block; }
```

Then: fluid type via `clamp`, a real container (`width: min(100% - 2 * var(--gutter), 1200px)`),
grain as a fixed overlay (`pointer-events: none`, `mix-blend-mode: overlay`,
opacity .06), and a reveal utility driven by IntersectionObserver.

## Performance

- Animate `transform` and `opacity` only. Animating `width`, `top`, `filter`, or
  `box-shadow` on scroll is what makes a fancy page feel broken on a laptop.
- `will-change` on the few elements that actually animate, removed afterwards.
- Images: correct dimensions, `loading="lazy"` below the fold, explicit
  width/height to prevent layout shift, modern formats.
- Fonts: `display=swap`, subset to the weights actually used, preconnect to
  `fonts.gstatic.com`. Two families, two or three weights total.
- Target: LCP under 2.5s, no CLS from late-loading type or images. A slow
  award-bait page loses to a fast plain one.

## Accessibility (non-negotiable, and quick)

- Real landmarks (`header`, `nav`, `main`, `footer`), one `h1`, headings in order.
- Everything interactive is a `button` or `a` and reachable by keyboard, with a
  visible focus style that suits the direction (not `outline: none`).
- Contrast per `color-light-texture.md`.
- `alt` text that says what the image contributes; `alt=""` for decoration.
- `prefers-reduced-motion` path (see `motion.md`).
- Custom cursors, smooth scroll, and scroll-jacking must never break keyboard
  navigation or the browser's own scrolling.

## Verify before you call it done

Run it, look at it at 1440 and 375, zoom into the hero, one card, and the footer,
and read the console. Then run `critique.md`. Every problem you find by looking is
one the user won't have to.
