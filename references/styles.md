# Style Catalog

Each entry: **DNA** (what makes it read as this style), **Pioneers** (context only — never imitate their actual marks), **Palette**, **Type**, **Build**, **Avoid**. Effect styles point to a recipe in `svg-recipes.md`.

---

## A. Digital surface styles ("-morphisms")

### Glassmorphism
- **DNA:** Frosted, translucent panel over vivid blurred color; thin bright rim; soft highlight on the top edge; content floats on a layer.
- **Pioneers:** Term coined by Michał Malewicz (2020); roots in Windows Aero / Vista and iOS 7 blur.
- **Palette:** Saturated background blobs (e.g. `#7C3AED`, `#EC4899`, `#06B6D4`), glass white at 15–30% opacity, rim white at 40–60%.
- **Type:** Geometric or neo-grotesk sans, medium–semibold (Inter, Manrope, Plus Jakarta Sans, SF-like).
- **Build:** Recipe `glass`. The glass shape needs colorful blobs *behind* it to have anything to frost — include them inside the icon tile.
- **Avoid:** Glass over flat white (looks grey and dead); white text on light glass (contrast fails); more than 2 glass layers.

### Neumorphism (Soft UI)
- **DNA:** Shape extruded from (or pressed into) a background of the *same* color; light shadow top-left, dark shadow bottom-right; low contrast, pastel.
- **Pioneers:** Alexander Plyuto's Dribbble concept (2019); name spread by Jason Kelley and Michał Malewicz.
- **Palette:** One mid-light base (`#E0E5EC`, `#EDE7F6`, `#E6EEF5`) + a single accent for the symbol (`#6C63FF`, `#FF6B6B`).
- **Type:** Rounded sans (Nunito, Quicksand, Varela Round), medium weight, accent-colored.
- **Build:** Recipe `neu` (raised) or `neu-inset` (pressed). The symbol itself gets the accent color so it doesn't disappear.
- **Avoid:** Using it for the wordmark itself (illegible); dark base colors; tiny sizes — always ship the flat version.

### Claymorphism
- **DNA:** Puffy, inflated, clay/toy-like 3D: big radii, double inner shadows (light top-left inside, dark bottom-right inside) plus a soft outer drop shadow; bright, friendly color.
- **Pioneers:** Named by Michał Malewicz (2021); 3D "clay" illustration scene on Dribbble/Behance.
- **Palette:** Candy pastels with punch: `#FF8FAB`, `#7BD3EA`, `#FFD166`, `#A78BFA`, `#80ED99`.
- **Type:** Chunky rounded display (Fredoka, Baloo 2, Nunito Black, Rubik Bold).
- **Build:** Recipe `clay`. Shapes should be soft blobs, pills and circles — no sharp corners.
- **Avoid:** Thin strokes, serious/finance brands, more than 3 colors.

### Liquid Glass
- **DNA:** Thick, optical glass that *refracts* what's behind it: bright specular rim, lensing distortion at edges, inner glow, slight chromatic tint; shapes feel fluid and concentric with rounded corners.
- **Pioneers:** Apple's Liquid Glass material (WWDC 2025, Human Interface Design team under Alan Dye), app icons built from layered glass.
- **Palette:** Clear glass (white 10–25%) over one or two rich hues; specular `#FFFFFF` at 70–90%; subtle edge tint (cyan/magenta).
- **Type:** SF-style grotesk (Inter, Geist, Figtree), semibold, slightly tight tracking.
- **Build:** Recipe `liquid-glass`. Layer the mark: colored base layer → glass layer offset above → specular highlight. Keep the silhouette simple; the material does the work.
- **Avoid:** Busy symbols (refraction turns detail to mush); claiming it is "Apple's" style in the deliverable.

### Neubrutalism (Neo-brutalism)
- **DNA:** Thick black outlines (3–6% of the artboard), hard offset shadow with zero blur, flat loud fills, raw or slightly awkward layout, visible boxes.
- **Pioneers:** Gumroad's 2021 redesign (Sahil Lavingia), Figma's marketing; roots in 1950s brutalist architecture and 90s brutalist web.
- **Palette:** Black `#111111` + 1–2 flat brights: `#FF90E8`, `#FFC900`, `#23A094`, `#90A8ED`, cream `#F4F4F0`.
- **Type:** Heavy grotesk or mono (Archivo Black, Space Grotesk Bold, Darker Grotesque Black, Space Mono).
- **Build:** Recipe `brutal`. Shadow = the same shape, solid black, offset (+8, +8) on 512 artboard.
- **Avoid:** Gradients, blur, rounded softness everywhere (a few rounded corners are fine).

### Skeuomorphism / Hyper-real
- **DNA:** Imitates real materials — leather, metal, wood, enamel; strong lighting, bevels, textures.
- **Pioneers:** Early iPhone OS era (Apple, Scott Forstall); "skeuomorphism 2.0" icons on Dribbble.
- **Build:** Layered gradients, highlights, bevel with two offset strokes, `feTurbulence` for grain. Use sparingly — mostly for app icons.
- **Avoid:** For a primary brand logo; always pair with a flat version.

### Flat / Flat 2.0
- **DNA:** Solid fills, no depth (flat) or very subtle long shadow / single soft shadow (flat 2.0); simple geometry.
- **Pioneers:** Microsoft Metro / Windows Phone (2010), iOS 7 (2013), Google Material Design (2014, Matías Duarte).
- **Palette:** 2–4 clean brand colors at full saturation.
- **Type:** Neutral geometric sans (Poppins, Montserrat, Roboto).
- **Build:** Plain paths. Optional "long shadow" = 45° polygon at 15% black clipped to the tile.
- **Avoid:** Generic-looking marks — push the idea since there are no effects to hide behind.

### Gradient / Aurora
- **DNA:** Smooth multi-stop or mesh-like gradients, glowing color transitions, often on a simple mark or rounded tile.
- **Pioneers:** Instagram's 2016 icon redesign (Ian Spalter's team) re-popularized it; aurora/mesh backgrounds of the 2020s.
- **Palette:** Analogous 3-stop ramps: sunset `#FEDA75→#FA7E1E→#D62976→#962FBF`, ocean `#00C6FF→#0072FF`, aurora `#43E97B→#38F9D7→#6A82FB`.
- **Build:** Recipe `aurora` (stacked blurred circles) or plain `linearGradient`.
- **Avoid:** Muddy mid-tones (complementary colors through grey) — route the gradient through a saturated middle color.

---

## B. Classic schools

### Swiss / International Typographic Style
- **DNA:** Grid, asymmetric balance, objective sans-serif, flush-left, lots of white space, red/black/white.
- **Pioneers:** Josef Müller-Brockmann, Armin Hofmann, Massimo Vignelli.
- **Palette:** `#E30613` red, black, white; occasionally one extra primary.
- **Type:** Helvetica-like neo-grotesk (Inter, Arimo, Work Sans), bold, tight leading.
- **Build:** Wordmark-led; symbol is a pure geometric unit (square, circle, bar) aligned to the grid.
- **Avoid:** Decoration of any kind.

### Bauhaus
- **DNA:** Circle, square, triangle; primary colors; constructed geometric letters; functional.
- **Pioneers:** Herbert Bayer (universal alphabet), László Moholy-Nagy, Joost Schmidt.
- **Palette:** `#D62828` red, `#F7B801` yellow, `#1D3557` blue, black, off-white `#F1EDE4`.
- **Type:** Geometric (Futura-like: Jost, League Spartan), lowercase often.
- **Build:** Compose the symbol from 2–4 primitive shapes; letters built from arcs and bars.

### Corporate Modernism (geometric symbol)
- **DNA:** A single bold, reducible symbol with a clever idea; works in one color at any size.
- **Pioneers:** Paul Rand, Saul Bass, Chermayeff & Geismar, Otl Aicher.
- **Palette:** One strong brand color + black.
- **Type:** Clean sans or a custom-feeling geometric wordmark.
- **Build:** Start from a circle or square; one cut, one twist, one negative space. Test in mono first.

### Negative Space
- **DNA:** A second image hidden in the gaps between shapes or letters.
- **Pioneers:** Lindon Leader's FedEx arrow (1994) is the textbook case; illustrator Noma Bar for the visual language.
- **Build:** Use `mask` / `clipPath` or `fill-rule="evenodd"`. The hidden element must relate to the brand.
- **Avoid:** Hidden images so subtle nobody finds them, or so forced they look like an accident.

### Art Deco
- **DNA:** Symmetry, sunbursts, stepped forms, fan shapes, thin-thick lines, gold on dark, elegant geometry.
- **Pioneers:** A.M. Cassandre (posters, the YSL monogram), 1920s–30s architecture.
- **Palette:** Gold `#C9A227`/`#D4AF37`, black `#0B0B0B`, emerald `#0B6E4F`, navy `#14213D`, cream.
- **Type:** High-contrast display (Poiret One, Limelight, Josefin Sans, Cinzel Decorative).
- **Build:** Mirror-symmetric emblem, radial lines, double-line frames.

### Memphis
- **DNA:** Playful clashing colors, squiggles, confetti shapes, dots, zigzags, terrazzo; deliberately "bad taste".
- **Pioneers:** Ettore Sottsass and the Memphis Group (1981).
- **Palette:** `#FF5E5B`, `#FFED66`, `#00CECB`, `#D8D8D8`, black, `#FF9BC2`.
- **Type:** Bold quirky display (Bungee, Righteous, Lilita One).
- **Build:** Wordmark or badge surrounded by 4–8 small decorative shapes; keep the wordmark clean so it reads.

### Psychedelic / 60s–70s Retro
- **DNA:** Warped, melting, swirling letters; warm groovy colors; chunky 70s display type.
- **Pioneers:** Wes Wilson's concert posters, Milton Glaser.
- **Palette:** `#E76F51`, `#F4A261`, `#E9C46A`, `#2A9D8F`, brown `#6B3E26`, cream.
- **Type:** Chunky soft serifs or bubbly display (Shrikhand, Rubik Mono One, Righteous, "Cooper"-like).
- **Build:** Wavy outline bands (offset strokes in 2–3 colors) around the wordmark.

### Grunge / Deconstructed
- **DNA:** Distressed textures, broken grids, overlapping letters, intentional "mistakes".
- **Pioneers:** David Carson (Ray Gun), 90s skate and music graphics.
- **Build:** `feTurbulence` + `feDisplacementMap` for roughness, masks for wear. Ship a clean version too.

### Y2K / Chrome
- **DNA:** Liquid chrome, metallic gradients, bubble shapes, sparkles, pixel or techno type, iridescent sheen.
- **Pioneers:** The Designers Republic, late-90s/2000s tech and music branding.
- **Palette:** Chrome ramp `#FFFFFF→#9CA3AF→#1F2937→#E5E7EB`, iridescent `#A5F3FC`, `#F0ABFC`, `#C4B5FD`.
- **Type:** Wide techno (Orbitron, Michroma, Audiowide), or bubble letters.
- **Build:** Recipe `chrome`. Add 1–3 four-point sparkles.

### Minimal Luxury ("blanding" wordmark)
- **DNA:** All-caps or lowercase clean sans wordmark, wide tracking, monochrome; the restraint *is* the message.
- **Pioneers:** Hedi Slimane's Saint Laurent rebrand (2012), Peter Saville's Burberry (2018).
- **Type:** Neo-grotesk or geometric, tracking +80 to +200.
- **Build:** Wordmark only; add a monogram for small sizes so it isn't generic.
- **Avoid:** Using it when the brand needs to stand out among competitors who already did the same.

### Monoline / Line Art
- **DNA:** One constant stroke width, rounded caps, continuous line drawings; light and elegant.
- **Build:** `fill="none"`, `stroke-linecap="round"`, `stroke-linejoin="round"`, stroke 3–4% of the artboard. Pair with a light geometric sans.
- **Avoid:** Strokes thinner than 2 px at 32 px rendering.

### Vintage Badge / Emblem
- **DNA:** Circular or shield badge, text on a path, established-date line, stars, ribbon banner; craft, heritage.
- **Type:** Slab or condensed serif + script accent (Bevan, Oswald, Pacifico).
- **Build:** `<textPath>` on circles; two concentric rings; provide a simplified inner mark for small sizes.

### Mascot / Character
- **DNA:** An original character with a simple, bold silhouette, 2–4 flat colors, expressive face.
- **Build:** Geometric construction (circles + rounded rects), thick consistent outline. Must be an original character — never resemble an existing one.

### Dynamic / Responsive Identity
- **DNA:** A system, not one mark: a base element that changes shape/color per context, and simplifies progressively at smaller sizes.
- **Pioneers:** Pentagram's MIT Media Lab system (Michael Bierut, 2014); responsive logo work by Joe Harrison.
- **Build:** Deliver 3–4 sizes (full → compact → symbol → favicon) and 2–3 color/variation states.

---

## C. 2025–2026 trend overlays
Combine one of these with a base style above:
- **Naive / hand-drawn:** wobbly hand-made lines (slight `feDisplacementMap` or hand-tuned paths), feels authored, anti-AI-polish.
- **Chunky 70s type:** fat soft serifs and bubbly display wordmarks.
- **Maximal / asymmetric:** unexpected shapes, deliberate imbalance, texture.
- **Beautiful mistakes:** dirty gradients, misaligned type, grain — curated, not random.
- **Type collage:** mixed typefaces within one wordmark.
- **Logo kits:** always deliver a system of variants rather than one file.
