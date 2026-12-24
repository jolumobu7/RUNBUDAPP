"""Turns raw app captures into full iPhone screens: status bar with the Dynamic Island on top,
whole tab labels and the home indicator at the bottom, same picture size as before.

    python3 _build/iphone_screens.py raw_folder    # raw_folder mirrors img/ (app-*.webp, f/*.webp)

A little of the scrolled content above the tab bar or button makes room for the bars,
the way it does on a real phone."""
import pathlib
import sys
from PIL import Image, ImageDraw, ImageFont

SITE = pathlib.Path(__file__).resolve().parent.parent
FONT = next((SITE / 'app').rglob('Inter*600*.ttf'))
TAB = set('app-learn app-log app-today app-todaydark backup delete join plan profile reminders shop tables today watch'.split())
BUTTON = set('checkin email events goals post results school-create session tutorial'.split())
S = 4  # drawn at 4x, then shrunk, so edges stay smooth


def bars(w, h, p, bg, fg):
    """The status bar and home indicator as one transparent layer. p = pixels per iPhone point."""
    im = Image.new('RGBA', (w * S, h * S))
    d = ImageDraw.Draw(im)
    k = p * S
    box = lambda x, y, bw, bh: [x * k, y * k, (x + bw) * k, (y + bh) * k]
    d.rounded_rectangle(box(133.5, 11, 126, 36.5), 18.3 * k, fill=(0, 0, 0, 255))
    d.text((66 * k, 29.5 * k), '9:41', font=ImageFont.truetype(str(FONT), int(17 * k)), fill=fg, anchor='mm')
    for i, bh in enumerate((4.2, 6.4, 9, 12)):
        d.rounded_rectangle(box(293 + i * 5, 35.5 - bh, 3.3, bh), 1 * k, fill=fg)
    cx, cy = 327.5, 36
    for r, t in ((12.6, 2.6), (8.3, 2.6), (3.9, 3.9)):
        d.arc([(cx - r) * k, (cy - r) * k, (cx + r) * k, (cy + r) * k], 226, 314, fill=fg, width=int(t * k))
    d.rounded_rectangle(box(344, 23.5, 24.5, 12.5), 3.8 * k, outline=fg[:3] + (110,), width=int(1.1 * k))
    d.rounded_rectangle(box(346, 25.5, 20.5, 8.5), 2.2 * k, fill=fg)
    d.rounded_rectangle(box(369.6, 27.6, 1.5, 4.4), 0.8 * k, fill=fg[:3] + (120,))
    d.rounded_rectangle([(196.5 - 67) * k, h * S - 13 * k, (196.5 + 67) * k, h * S - 8 * k], 2.5 * k, fill=fg)
    return im.resize((w, h), Image.LANCZOS)


def convert(src, dst):
    n = src.stem
    im = Image.open(src).convert('RGB')
    w, h = im.size
    p = w / 393
    top, bottom = round(52 * p), round(22 * p)
    bg = im.getpixel((3, 3))
    dark = sum(bg) < 300
    fg = (255, 255, 255, 255) if dark else (11, 11, 15, 255)
    foot = round((50 if n in TAB else 78 if n in BUTTON else 0) * p)
    body = h - top - bottom - foot
    out = Image.new('RGB', (w, h), bg)
    out.paste(im.crop((0, 0, w, body)), (0, top))
    if foot:
        out.paste(im.crop((0, h - foot, w, h)), (0, h - bottom - foot))
    else:
        out.paste(im.crop((0, body, w, body + bottom)), (0, h - bottom))
    if foot:
        d = ImageDraw.Draw(out)
        fb = im.getpixel((3, h - 4))
        d.rectangle([0, h - bottom, w, h], fill=fb)
        if n in TAB:
            # The captures cut the tab labels in half; draw them whole, keeping each one's color.
            y0 = h - bottom - round(14 * p)
            cols = []
            for i in range(5):
                x = round(w * (i + 0.5) / 5)
                px = [im.getpixel((a, b)) for a in range(x - 20, x + 20) for b in range(h - foot + round(8 * p), h - round(13 * p))]
                cols.append(max(px, key=lambda c: sum(abs(c[j] - fb[j]) for j in range(3))))
            d.rectangle([0, y0, w, h], fill=fb)
            f = ImageFont.truetype(str(FONT), round(10.5 * p * S))
            lab = Image.new('RGBA', (w * S, h * S))
            ld = ImageDraw.Draw(lab)
            for i, t in enumerate(('Today', 'Log', 'Learn', 'Team', 'Profile')):
                ld.text((w * (i + 0.5) / 5 * S, (y0 + 9 * p) * S), t, font=f, fill=cols[i] + (255,), anchor='mm')
            lab = lab.resize((w, h), Image.LANCZOS)
            out.paste(lab, (0, 0), lab)
    b = bars(w, h, p, bg, fg)
    out.paste(b, (0, 0), b)
    out.save(dst, quality=88, method=6)


if __name__ == '__main__':
    raw = pathlib.Path(sys.argv[1])
    for f in sorted(raw.rglob('*.webp')):
        if 'web-' not in f.name:
            convert(f, SITE / 'img' / f.relative_to(raw))
