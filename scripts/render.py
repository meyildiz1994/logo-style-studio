#!/usr/bin/env python3
"""Render every SVG in a folder to PNG sizes and build a preview sheet.

Usage:
    python3 render.py <folder-with-svgs> [--sizes 16,32,64,180,512,1024]

Output:
    <folder>/png/<name>-<size>.png
    <folder>/preview.png   (all versions on light + dark, plus 16/32/64 px checks)

Renderer is picked automatically, best first:
    rsvg-convert  >  resvg  >  inkscape  >  Playwright/Chromium  >  cairosvg (no filter support)
"""
import argparse
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

DEFAULT_SIZES = [16, 32, 64, 180, 512, 1024]


def pick_renderer():
    if shutil.which("rsvg-convert"):
        return "rsvg"
    if shutil.which("resvg"):
        return "resvg"
    if shutil.which("inkscape"):
        return "inkscape"
    try:
        import playwright  # noqa: F401
        return "playwright"
    except ImportError:
        pass
    try:
        import cairosvg  # noqa: F401
        return "cairosvg"
    except ImportError:
        pass
    sys.exit(
        "No SVG renderer found. Install one of: librsvg (rsvg-convert), resvg, "
        "inkscape, `pip install playwright && playwright install chromium`, or `pip install cairosvg`."
    )


def svg_aspect(svg_path):
    """Return width/height from the root viewBox (defaults to 1)."""
    import re
    text = Path(svg_path).read_text(encoding="utf-8", errors="ignore")[:2000]
    m = re.search(r'viewBox\s*=\s*"([^"]+)"', text)
    if not m:
        return 1.0
    parts = [float(p) for p in m.group(1).replace(",", " ").split()]
    return parts[2] / parts[3] if len(parts) == 4 and parts[3] else 1.0


def render(renderer, svg, out_png, width, _pw=None):
    if renderer == "rsvg":
        subprocess.run(["rsvg-convert", "-w", str(width), "-o", str(out_png), str(svg)], check=True)
    elif renderer == "resvg":
        subprocess.run(["resvg", "-w", str(width), str(svg), str(out_png)], check=True)
    elif renderer == "inkscape":
        subprocess.run(["inkscape", str(svg), "--export-type=png", f"--export-filename={out_png}",
                        f"--export-width={width}"], check=True, capture_output=True)
    elif renderer == "playwright":
        page = _pw
        height = round(width / svg_aspect(svg))
        page.set_viewport_size({"width": width, "height": height})
        page.set_content(
            f'<html><body style="margin:0;background:transparent">'
            f'<img src="{Path(svg).resolve().as_uri()}" style="width:{width}px;height:{height}px;display:block">'
            f"</body></html>"
        )
        page.wait_for_load_state("networkidle")
        page.screenshot(path=str(out_png), omit_background=True)
    else:
        import cairosvg
        cairosvg.svg2png(url=str(svg), write_to=str(out_png), output_width=width)


def build_preview(folder, svgs, png_dir):
    from PIL import Image, ImageDraw

    cell, pad, label_h = 300, 24, 28
    small = [16, 32, 64]
    rows = len(svgs)
    small_w = max(
        sum(Image.open(png_dir / f"{svg.stem}-{s}.png").width + pad for s in small) for svg in svgs
    )
    width = pad + 2 * (cell + pad) + small_w + pad
    height = pad + rows * (cell + label_h + pad)
    sheet = Image.new("RGB", (width, height), "#F5F5F4")
    draw = ImageDraw.Draw(sheet)

    for r, svg in enumerate(svgs):
        y = pad + r * (cell + label_h + pad)
        draw.text((pad, y), svg.stem, fill="#111")
        y += label_h
        big = Image.open(png_dir / f"{svg.stem}-512.png").convert("RGBA")
        big.thumbnail((cell - 20, cell - 20))
        for c, bg in enumerate(["#FFFFFF", "#111111"]):
            x = pad + c * (cell + pad)
            draw.rectangle([x, y, x + cell, y + cell], fill=bg, outline="#D6D3D1")
            sheet.paste(big, (x + (cell - big.width) // 2, y + (cell - big.height) // 2), big)
        x = pad + 2 * (cell + pad)
        for s in small:
            im = Image.open(png_dir / f"{svg.stem}-{s}.png").convert("RGBA")
            draw.rectangle([x - 2, y - 2, x + im.width + 2, y + im.height + 2], fill="#FFFFFF", outline="#D6D3D1")
            sheet.paste(im, (x, y), im)
            draw.text((x, y + im.height + 6), f"{s}px", fill="#57534E")
            x += im.width + pad
    out = folder / "preview.png"
    sheet.save(out)
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("folder")
    ap.add_argument("--sizes", default=",".join(map(str, DEFAULT_SIZES)))
    args = ap.parse_args()

    folder = Path(args.folder)
    svgs = sorted(folder.glob("*.svg"))
    if not svgs:
        sys.exit(f"No .svg files in {folder}")
    sizes = sorted({int(s) for s in args.sizes.split(",")} | {16, 32, 64, 512})
    png_dir = folder / "png"
    png_dir.mkdir(exist_ok=True)

    renderer = pick_renderer()
    print(f"Renderer: {renderer}")
    if renderer == "cairosvg":
        print("WARNING: cairosvg ignores most SVG filters — glass/neu/clay/liquid-glass effects "
              "will look flat in these PNGs. Check the SVG in a browser.")

    pw_ctx = None
    page = None
    if renderer == "playwright":
        from playwright.sync_api import sync_playwright
        pw_ctx = sync_playwright().start()
        browser = pw_ctx.chromium.launch()
        page = browser.new_page()

    try:
        for svg in svgs:
            aspect = svg_aspect(svg)
            for s in sizes:
                # sizes refer to the shorter side so wide lockups stay legible
                w = s if aspect <= 1 else round(s * aspect)
                render(renderer, svg, png_dir / f"{svg.stem}-{s}.png", w, page)
            print(f"  {svg.name}: {len(sizes)} PNGs")
    finally:
        if pw_ctx:
            pw_ctx.stop()

    try:
        preview = build_preview(folder, svgs, png_dir)
        print(f"Preview: {preview}")
    except ImportError:
        print("Pillow not installed (`pip install pillow`) — skipped preview.png")


if __name__ == "__main__":
    main()
