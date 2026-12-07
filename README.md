# Logo Style Studio — a Claude Skill

Design original logos with Claude in **20+ named global design styles** — glassmorphism, neumorphism, claymorphism, liquid glass, neubrutalism, flat, Swiss, Bauhaus, Art Deco, Memphis, Y2K chrome, aurora gradients, negative space, monoline, vintage badge and more.

Claude writes the logo as clean, editable **SVG**, exports **PNG sizes** (16 → 1024 px), and builds a **preview sheet** on light and dark backgrounds so you can check small-size legibility at a glance.

![Effect styles rendered by the skill's recipes](examples/styles-preview.png)

## What you get for each logo
- `primary.svg`: the full style version
- `symbol.svg`: the icon/app icon (512×512)
- `flat.svg`: the same mark without effects (for print, embroidery, favicons)
- `mono-dark.svg` / `mono-light.svg`: one-color versions
- `horizontal.svg`: a horizontal lockup
- `png/`: every file exported at 16, 32, 64, 180, 512 and 1024 px
- `preview.png`: all versions side by side

## Install

**Claude apps (web / desktop):**
1. Download [`logo-style-studio.zip`](https://github.com/meyildiz1994/logo-style-studio/raw/main/dist/logo-style-studio.zip) (use this file, not GitHub's "Download ZIP" button, because the folder inside must be named `logo-style-studio`). Don't unzip it. Safari on Mac may unzip it automatically: download it with Chrome, or turn off "Open safe files after downloading".
2. In Claude, go to **Settings → Capabilities** and turn on **Code execution and file creation** (called **Create and edit files** in newer layouts).
3. Open **Customize → Plugins** (older layouts: **Customize → Skills**), click **Add → Upload plugin** (older layouts: **+ → Create skill → Upload a skill**), select the ZIP and click **Upload**.
4. The skill appears under **Your plugins** when you filter by **Skills**. Start a new chat and ask Claude for a logo.

Available on Free, Pro, Max, Team and Enterprise plans. On Team/Enterprise an owner must enable skills first.

**Claude Code:**
```bash
git clone https://github.com/meyildiz1994/logo-style-studio ~/.claude/skills/logo-style-studio
```

**Requirements for exports:** one SVG renderer: `rsvg-convert` (librsvg, recommended), `resvg`, `inkscape`, or Playwright/Chromium. Also Pillow (`pip install pillow`) for the preview sheet. Claude's cloud environment usually has these already.

## Usage
Just ask:
> Make a glassmorphism logo for "Mira", a meditation app. Calm and premium.

> Logo for my coffee shop "Kahve Durağı", recommend 3 styles.

> Neubrutalism wordmark for my design newsletter, pink and black.

Claude asks only for what's missing (name, what you do, personality, style), proposes 3 distinct concepts, builds them, checks them at 16/32 px, and shows you the preview.

## Styles included
| Digital surface | Classic schools | Trend overlays |
|---|---|---|
| Glassmorphism · Neumorphism · Claymorphism · Liquid Glass · Neubrutalism · Skeuomorphism · Flat / Flat 2.0 · Gradient / Aurora | Swiss · Bauhaus · Corporate Modernism · Negative Space · Art Deco · Memphis · Psychedelic / 70s · Grunge · Y2K Chrome · Minimal Luxury · Monoline · Vintage Badge · Mascot · Dynamic Identity | Naive / hand-drawn · Chunky 70s type · Maximal / asymmetric · "Beautiful mistakes" · Type collage · Logo kits |

Each style in [`references/styles.md`](references/styles.md) lists its visual DNA, the designers who shaped it, palettes, fonts, build notes and pitfalls. Working SVG filter code for every effect is in [`references/svg-recipes.md`](references/svg-recipes.md).

## Originality
The skill tells Claude to create **original marks only**: styles are techniques, not other brands' logos. It won't copy or closely imitate existing trademarks. You're responsible for checking trademark availability before using a logo commercially.

## Structure
```
logo-style-studio/
├── SKILL.md                  # workflow Claude follows
├── references/
│   ├── styles.md             # style catalog
│   ├── svg-recipes.md        # tested SVG effect code
│   └── style-matching.md     # industry / personality → style
├── scripts/render.py         # PNG exports + preview sheet
├── dist/logo-style-studio.zip  # ready-to-upload package
└── examples/                 # reference SVG for each effect
```

## Contributing
New styles, better recipes and example logos are welcome. Add a style to `references/styles.md` (same fields as the others). If it needs special SVG code, add a tested file to `examples/` and its recipe to `svg-recipes.md`.

## License
MIT

---

## 🇹🇷 Türkçe

**Logo Style Studio**, Claude'a dünyada kullanılan 20'den fazla tasarım stilinde özgün logo tasarlatan bir skill. Stiller arasında glassmorphism, neumorphism, claymorphism, liquid glass, neubrutalism, Swiss, Bauhaus, Art Deco, Memphis ve Y2K var.

Claude logoyu düzenlenebilir **SVG** olarak yazar, **PNG boyutlarını** (16–1024 px) çıkarır ve açık/koyu zeminde **önizleme sayfası** hazırlar. Her logo için ana sürüm, sadece ikon, efektsiz düz sürüm, tek renkli sürümler ve yatay yerleşim gelir.

**Kurulum:** [`logo-style-studio.zip`](https://github.com/meyildiz1994/logo-style-studio/raw/main/dist/logo-style-studio.zip) dosyasını indir ama açma (GitHub'ın "Download ZIP" butonunu kullanma; Mac'te Safari ZIP'i kendiliğinden açarsa Chrome ile indir). Claude'da **Settings → Capabilities** altında **Code execution and file creation** (yeni arayüzde **Create and edit files**) seçeneğini aç. Sonra **Customize → Plugins → Add → Upload plugin** yolunu izleyip ZIP'i seç ve **Upload**'a bas (eski arayüzde: **Customize → Skills → + → Create skill → Upload a skill**). Yeni bir sohbet açıp logo iste. Claude Code kullanıyorsan yukarıdaki `git clone` komutunu çalıştırman yeterli.

**Kullanım:** Claude'a şöyle yazman yeterli: *"Mira adlı meditasyon uygulamam için glassmorphism logo yap, sakin ve premium olsun"* ya da *"Kahve dükkânım için logo, 3 stil öner."*

Skill sadece **özgün** logolar üretir, var olan markaların logolarını kopyalamaz. Ticari kullanımdan önce marka tescil kontrolünü kendin yapmalısın.
