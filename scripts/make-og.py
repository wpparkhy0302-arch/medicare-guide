#!/usr/bin/env python3
"""Generate 1200x630 social/thumbnail images for every guide.

Usage: python3 scripts/make-og.py [--force]
Writes public/og/<slug>.png for each src/content/guides/<slug>.md (skips existing unless --force)
and public/og/default.png. Requires Pillow.
"""
import re, sys, pathlib
from PIL import Image, ImageDraw, ImageFont

ROOT = pathlib.Path(__file__).resolve().parent.parent
FONTS = ROOT / 'scripts' / 'fonts'
OUT = ROOT / 'public' / 'og'
W, H = 1200, 630

def font(name, size):
    return ImageFont.truetype(str(FONTS / name), size)

def background():
    img = Image.new('RGB', (W, H))
    d = ImageDraw.Draw(img)
    top, bot = (15, 53, 120), (26, 79, 160)
    for y in range(H):
        t = y / H
        d.line([(0, y), (W, y)], fill=tuple(int(top[i] + (bot[i] - top[i]) * t) for i in range(3)))
    # accent bar + soft circle
    d.rectangle([0, 0, 14, H], fill=(56, 189, 248))
    d.ellipse([W - 330, -170, W + 170, 330], outline=(52, 96, 170), width=3)
    return img, d

def wrap(d, text, f, max_w):
    lines, cur = [], ''
    for w in text.split():
        trial = (cur + ' ' + w).strip()
        if d.textlength(trial, font=f) <= max_w:
            cur = trial
        else:
            lines.append(cur); cur = w
    lines.append(cur)
    return lines

def draw_card(title, category, path):
    img, d = background()
    x = 80
    if category:
        cf = font('Inter-SemiBold.otf', 28)
        tw = d.textlength(category.upper(), font=cf)
        d.rounded_rectangle([x, 70, x + tw + 40, 122], radius=26, fill=(255, 255, 255))
        d.text((x + 20, 80), category.upper(), font=cf, fill=(15, 53, 120))
    for size in (68, 60, 54, 48):
        tf = font('Inter-ExtraBold.otf', size)
        lines = wrap(d, title, tf, W - 2 * x - 40)
        if len(lines) <= 4:
            break
    y = 160 + (4 - len(lines)) * size * 0.35
    for ln in lines[:4]:
        d.text((x, y), ln, font=tf, fill=(255, 255, 255))
        y += size * 1.18
    bf = font('Inter-SemiBold.otf', 30)
    d.text((x, H - 90), 'US Medicare Guide', font=bf, fill=(255, 255, 255))
    d.text((x + d.textlength('US Medicare Guide', font=bf) + 18, H - 88), '· medicarecoverinfo.com',
           font=font('Inter-Medium.otf', 28), fill=(186, 214, 255))
    img.save(path, optimize=True)

def frontmatter(md):
    m = re.match(r'^---\n(.*?)\n---', md, re.S)
    fm = m.group(1) if m else ''
    def get(k):
        mm = re.search(rf'^{k}:\s*"?(.*?)"?\s*$', fm, re.M)
        return mm.group(1) if mm else ''
    return get('title'), get('category')

if __name__ == '__main__':
    force = '--force' in sys.argv
    OUT.mkdir(parents=True, exist_ok=True)
    if force or not (OUT / 'default.png').exists():
        draw_card('Medicare coverage, costs and rules — explained clearly', 'Independent Guide', OUT / 'default.png')
    for md in sorted((ROOT / 'src' / 'content' / 'guides').glob('*.md')):
        out = OUT / f'{md.stem}.png'
        if out.exists() and not force:
            continue
        title, cat = frontmatter(md.read_text())
        draw_card(title, cat, out)
        print('wrote', out.relative_to(ROOT))
