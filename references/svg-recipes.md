# SVG Effect Recipes

Tested, working code for each effect style. Each recipe has a complete reference file in `examples/` — open it, copy its `<defs>`, and adapt shapes and colors. All recipes render in browsers, `rsvg-convert` and Figma/Illustrator imports. Coordinates assume a 512×512 artboard; scale offsets/blur proportionally for other sizes.

General rules:
- Always give filters a generous region (`x="-30%" y="-30%" width="160%" height="160%"`) or shadows get clipped.
- Keep a solid, effect-free shape in `#base` so the flat version is just "delete `#effects` and filters".
- SVG has no `backdrop-filter`. To frost or refract what's *behind* a shape, **re-draw the background inside a `clipPath` of that shape** and blur/distort the copy. Put reusable background content in `<defs>` and reference it with `<use>`.

---

## `glass` — Glassmorphism → `examples/glass.svg`
1. Colorful blobs in `<defs>` as `<g id="blobs">`; draw them on the tile with a heavy blur (stdDeviation ≈ 40).
2. Glass shape = `clipPath`. Inside it, draw the blobs again with a smaller blur (≈ 22) — that's the frosted look — then a white top-to-bottom sheen gradient (35% → 8%).
3. Rim: same shape, `fill="none"`, 2–3 px stroke with a diagonal white gradient (85% → 15% → 50%).
```xml
<filter id="frost" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="22"/></filter>
<linearGradient id="rim" x1="0" y1="0" x2="1" y2="1">
  <stop offset="0" stop-color="#fff" stop-opacity=".85"/>
  <stop offset=".5" stop-color="#fff" stop-opacity=".15"/>
  <stop offset="1" stop-color="#fff" stop-opacity=".5"/>
</linearGradient>
```

## `neu` / `neu-inset` — Neumorphism → `examples/neu.svg`
Background and shape share **one** color. Raised = light shadow up-left + dark shadow down-right *outside*; inset = the same *inside* the shape.
```xml
<filter id="neu" x="-30%" y="-30%" width="160%" height="160%">
  <feGaussianBlur in="SourceAlpha" stdDeviation="16" result="blur"/>
  <feOffset in="blur" dx="-14" dy="-14" result="lightOff"/>
  <feFlood flood-color="#FFFFFF" flood-opacity=".9"/><feComposite in2="lightOff" operator="in" result="light"/>
  <feOffset in="blur" dx="14" dy="14" result="darkOff"/>
  <feFlood flood-color="#A3B1C6" flood-opacity=".9"/><feComposite in2="darkOff" operator="in" result="dark"/>
  <feMerge><feMergeNode in="light"/><feMergeNode in="dark"/><feMergeNode in="SourceGraphic"/></feMerge>
</filter>
<filter id="neuInset" x="-10%" y="-10%" width="120%" height="120%">
  <feGaussianBlur in="SourceAlpha" stdDeviation="8" result="b"/>
  <feOffset in="b" dx="8" dy="8" result="o1"/>
  <feComposite in="SourceAlpha" in2="o1" operator="out" result="edgeTL"/>
  <feFlood flood-color="#A3B1C6"/><feComposite in2="edgeTL" operator="in" result="darkIn"/>
  <feOffset in="b" dx="-8" dy="-8" result="o2"/>
  <feComposite in="SourceAlpha" in2="o2" operator="out" result="edgeBR"/>
  <feFlood flood-color="#FFFFFF"/><feComposite in2="edgeBR" operator="in" result="lightIn"/>
  <feMerge><feMergeNode in="SourceGraphic"/><feMergeNode in="darkIn"/><feMergeNode in="lightIn"/></feMerge>
</filter>
```
Dark shadow color = base color darkened ~25% with a slight blue cast.

## `clay` — Claymorphism → `examples/clay.svg`
Two inner shadows (dark bottom-right, light top-left) + a soft colored drop shadow below.
```xml
<filter id="clay" x="-30%" y="-30%" width="160%" height="170%">
  <feGaussianBlur in="SourceAlpha" stdDeviation="14" result="b"/>
  <feOffset in="b" dx="-16" dy="-16" result="oDark"/>
  <feComposite in="SourceAlpha" in2="oDark" operator="out" result="edgeBR"/>
  <feFlood flood-color="#000" flood-opacity=".28"/><feComposite in2="edgeBR" operator="in" result="innerDark"/>
  <feOffset in="b" dx="14" dy="14" result="oLight"/>
  <feComposite in="SourceAlpha" in2="oLight" operator="out" result="edgeTL"/>
  <feFlood flood-color="#fff" flood-opacity=".7"/><feComposite in2="edgeTL" operator="in" result="innerLight"/>
  <feGaussianBlur in="SourceAlpha" stdDeviation="18" result="ds"/>
  <feOffset in="ds" dx="0" dy="22" result="dsO"/>
  <feFlood flood-color="#3B2A6B" flood-opacity=".35"/><feComposite in2="dsO" operator="in" result="drop"/>
  <feMerge><feMergeNode in="drop"/><feMergeNode in="SourceGraphic"/><feMergeNode in="innerDark"/><feMergeNode in="innerLight"/></feMerge>
</filter>
```
Tint the drop-shadow flood with a dark version of the background hue, not grey.

## `liquid-glass` — Liquid Glass → `examples/liquid-glass.svg`
1. Background content in `<defs>` as `<g id="scene">` (it must have stripes/shapes — refraction of a flat color is invisible).
2. Lens shape as `clipPath`. Inside: the scene again, **magnified ~1.15–1.2× around the lens center** and passed through a displacement filter → lensing.
3. On top, inside the clip: white fill at 10–15% + a radial inner glow toward the edge.
4. Rim stroke with a white→clear→cyan→white gradient; one blurred white ellipse as the specular highlight (top-left, rotated −35°).
```xml
<filter id="refract" x="0" y="0" width="100%" height="100%">
  <feTurbulence type="fractalNoise" baseFrequency=".012" numOctaves="2" seed="3" result="n"/>
  <feDisplacementMap in="SourceGraphic" in2="n" scale="38" xChannelSelector="R" yChannelSelector="G"/>
</filter>
<radialGradient id="innerGlow" cx=".5" cy=".5" r=".5">
  <stop offset=".7" stop-color="#fff" stop-opacity="0"/>
  <stop offset="1" stop-color="#fff" stop-opacity=".45"/>
</radialGradient>
```
Keep `scale` between 20 and 45; higher looks like water ripple, not glass.

## `brutal` — Neubrutalism → `examples/brutal.svg`
No filters. Shadow = an exact copy of the shape, solid `#111`, `transform="translate(14 14)"` (≈ 3% of artboard), drawn first. Shapes: flat fill + `stroke="#111"` at 10–14 px.

## `chrome` — Y2K chrome → `examples/chrome.svg`
Vertical gradient with a hard "horizon" (two stops very close together, light→dark) gives the reflective metal look; a thin iridescent stroke on top adds the Y2K sheen; add a 4-point sparkle:
```xml
<linearGradient id="chrome" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#FFFFFF"/><stop offset=".45" stop-color="#9CA3AF"/>
  <stop offset=".5" stop-color="#1F2937"/><stop offset=".62" stop-color="#6B7280"/>
  <stop offset="1" stop-color="#F3F4F6"/>
</linearGradient>
<!-- sparkle centered at (cx,cy), size s=26 -->
<path d="M380 120q4 22 26 26-22 4-26 26-4-22-26-26 22-4 26-26z" fill="#fff"/>
```

## `aurora` — Gradient / mesh → `examples/aurora.svg`
Base fill + 3 big circles in different hues, blurred with stdDeviation ≈ 60, all inside the tile `clipPath`. The logo mark sits on top in solid white.

## Other techniques
- **Long shadow (flat 2.0):** a polygon from the mark's edges extended at 45° to the tile edge, `fill="#000" fill-opacity=".15"`, clipped to the tile.
- **Grain / naive texture:** `<feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2"/>` → `feColorMatrix` to low alpha → `feComposite operator="in" in2="SourceGraphic"`.
- **Hand-drawn wobble:** `feTurbulence baseFrequency=".03"` + `feDisplacementMap scale="4"` on strokes.
- **Negative space:** `fill-rule="evenodd"` on a compound path, or a `<mask>` with a black shape cutting the hidden form.
- **Text on a circle (badges):** `<path id="arc" d="M96 256a160 160 0 0 1 320 0"/>` then `<text><textPath href="#arc" startOffset="50%" text-anchor="middle">…</textPath></text>`.
