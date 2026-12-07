---
name: logo-style-studio
description: Design original, non-generic logos as SVG in named global styles: glassmorphism, neumorphism, claymorphism, liquid glass, neubrutalism, Swiss, Bauhaus, Y2K. Use for any logo, wordmark or app icon.
---

# Logo Style Studio

Turn a short brief into an original, production-ready logo in a recognizable global design style, delivered as hand-written SVG plus PNG exports and a preview sheet.

## Ground rules

- **Original work only.** Never copy, trace or closely imitate an existing logo, mascot or trademark (no "like the Apple logo but…"). A style is a set of techniques; borrow techniques, never marks. If the brief describes an existing brand's mark, say so in one line and propose an original direction.
- **Logos must survive being small.** Every concept needs a version that reads at 16–32 px and works in one flat color. Effects (glass, blur, shadows) live on top of a solid underlying shape, never instead of it.
- **Real text, real fonts.** Use web-safe or Google Fonts named explicitly in the SVG `font-family`, and also provide an outlined version when a converter is available (see "Exports"). Never invent letterforms that depend on a font the user won't have without saying which font it is.
- **No AI slop.** A logo is an idea, not an effect. Before drawing, reject the first obvious metaphor (lightbulb = ideas, brain/circuit = AI, rocket = growth, leaf = eco, globe = global, swoosh, generic sparkle) unless the brief truly earns it. Don't default to "first letter in a rounded gradient tile", purple-to-pink gradients or Inter for every brand. Each concept must answer "why this shape for *this* brand?" in one sentence that would not fit a competitor. If a concept would still work after swapping the brand name, it's generic: push it further.
- **Speak the user's language.** Reply in the language the user writes in; keep SVG ids and file names in English ASCII.

## Workflow

### 1. Brief (ask only what is missing, max 4 questions in one go)
Collect:
1. Brand name (exact spelling, capitalization) and optional tagline
2. What the brand does + audience (one sentence)
3. Personality: 2–3 adjectives (e.g. calm, premium, playful, technical)
4. Style: a named style from the catalog, or "recommend"
5. Logo type: wordmark, lettermark/monogram, symbol + wordmark, emblem/badge, mascot, app icon
6. Constraints: must-use colors, colors to avoid, where it will mostly live (app store, signage, social, print)

If the user gives enough to start, start; ask follow-ups alongside the first concepts.

### 2. Pick the style
Read `references/styles.md` for the chosen style before drawing — it holds the visual DNA, palette, type, SVG recipe and pitfalls for each one.
- If the user named a style, use it.
- If they said "recommend", use the matching table in `references/style-matching.md` and propose **2–3 styles** with one line each on why it fits.
- Styles that depend on effects (glass, neu, clay, liquid glass) are best for app icons, digital and motion; flag that print/embroidery needs the flat fallback.

### 3. Concept
Before writing SVG, state for each concept in 2–3 lines: the core idea (metaphor or letter play), the shape, palette (hex codes), and typeface. Default: **3 distinct concepts** in the chosen style(s). Distinct means a different idea, not a recolor.

### 4. Build the SVG
Follow `references/svg-recipes.md` for the exact filter/gradient code of each effect style. Rules:
- `viewBox` based, no fixed pixel `width`/`height` on the root except for exports; artboard 512×512 for marks/icons, 1200×400 for horizontal lockups.
- Build on a geometric grid (multiples of 8 or a golden-ratio circle set); keep stroke widths consistent.
- Group layers with ids: `#base` (flat solid shape), `#effects`, `#text`. The flat version = `#base` + `#text` alone.
- Keep files lean: no embedded rasters, no unused defs, round coordinates to ≤ 2 decimals.
- Contrast: text vs. background ≥ 4.5:1 in the primary version.

### 5. Deliverables per chosen concept
Write into an output folder `logo-<brand-slug>/` (in Claude apps, put it under `/mnt/user-data/outputs/` so the user can download the files):
| File | What |
|---|---|
| `<slug>-primary.svg` | Full style version, symbol + wordmark |
| `<slug>-symbol.svg` | Symbol / app icon only, 512×512 |
| `<slug>-flat.svg` | Same mark, effects removed, solid colors |
| `<slug>-mono-dark.svg` / `<slug>-mono-light.svg` | One color on light / on dark |
| `<slug>-horizontal.svg` | Horizontal lockup (optional when the mark is a wordmark) |

### 6. Exports and self-check
Run `python3 <this-skill-folder>/scripts/render.py logo-<brand-slug>/` — it renders every SVG to PNG (16, 32, 64, 180, 512, 1024 px) and builds `preview.png`, a sheet showing all versions on light and dark backgrounds plus tiny sizes. **Open preview.png and look at it** before presenting:
- Does the 16/32 px version still read? If not, simplify.
- Are effects rendering (filters can fail in some renderers)? If the script warns that it fell back to a renderer without filter support, say so.
- Is any text clipped or overlapping?
Fix and re-render until it passes.

### 7. Present
Show the preview, then for each concept: name, one-line idea, style, palette hexes, fonts. Offer the next step (refine one concept, try another style, build a mini brand sheet). Keep it short.

## Iteration
When the user gives feedback, change only what they asked about, keep file names, re-render, and show before/after in the preview.

## References
- `references/styles.md` — the style catalog (visual DNA, pioneers, palettes, type, do/don't)
- `references/svg-recipes.md` — copy-paste SVG code for each effect
- `references/style-matching.md` — which style suits which industry / personality
- `scripts/render.py` — PNG exports + preview sheet
