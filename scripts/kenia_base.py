from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter
import re, os

W, H = 1080, 1350
LORA = "/usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf"
EMOJI = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"
INK = (22, 22, 22)
RED = (214, 32, 39)
WHITE = (255, 255, 255)

def font(size, weight=400):
    f = ImageFont.truetype(LORA, size)
    try:
        f.set_variation_by_axes([weight])
    except Exception:
        pass
    return f

_emoji_font = ImageFont.truetype(EMOJI, 109)
_emoji_cache = {}
EMOJI_RE = re.compile(r"[\U0001F300-\U0001FAFF☀-➿❤️]+")

def emoji_img(ch, size):
    key = (ch, size)
    if key not in _emoji_cache:
        im = Image.new("RGBA", (160, 160), (0, 0, 0, 0))
        ImageDraw.Draw(im).text((10, 10), ch, font=_emoji_font, embedded_color=True)
        im = im.crop(im.getbbox())
        s = int(size * 1.0)
        _emoji_cache[key] = im.resize((s, int(s * im.height / im.width)), Image.LANCZOS)
    return _emoji_cache[key]

def tokens(text):
    """Text with *red* marks -> list of (word, red, is_emoji). Keeps spaces as separators."""
    out = []
    red = False
    for part in re.split(r"(\*)", text):
        if part == "*":
            red = not red
            continue
        for w in part.split(" "):
            if w == "":
                continue
            if EMOJI_RE.fullmatch(w):
                out.append((w, red, True))
            else:
                out.append((w, red, False))
    # glue leading punctuation onto previous token
    glued = []
    for t in out:
        if glued and re.match(r"^[,.;:!?]", t[0]) and not t[2]:
            glued.append((t[0], t[1], t[2], True))
        else:
            glued.append((t[0], t[1], t[2], False))
    return glued

def measure(tok, f):
    w, red, emo = tok[:3]
    if emo:
        return int(f.size * 1.05)
    return f.getlength(w)

def wrap(text, f, maxw):
    lines, cur, curw = [], [], 0
    sp = f.getlength(" ")
    for t in tokens(text):
        tw = measure(t, f)
        add = tw if not cur else curw + (0 if t[3] else sp) + tw
        if cur and add > maxw:
            lines.append(cur); cur, curw = [t], tw
        else:
            cur.append(t); curw = add
    if cur:
        lines.append(cur)
    return lines

def line_width(line, f):
    sp = f.getlength(" ")
    return sum(measure(t, f) for t in line) + sp * sum(1 for t in line[1:] if not t[3])

def draw_line(img, d, line, f, x, y, color, skip_emoji=False):
    sp = f.getlength(" ")
    for k, t in enumerate(line):
        if k and t[3]:
            x -= sp
        w, red, emo = t[:3]
        if emo and skip_emoji:
            pass
        elif emo:
            e = emoji_img(w, int(f.size * 0.95))
            img.paste(e, (int(x), int(y + f.size * 0.18)), e)
        else:
            d.text((x, y), w, font=f, fill=(RED if color != WHITE else (255, 72, 72)) if red else color)
        x += measure(t, f) + sp

def box(img, text, y, size=50, maxw=880, pad=(30, 20), center=True, lh=1.28):
    """White block with dark serif text, centered horizontally. Returns bottom y."""
    f = font(size)
    lines = wrap(text, f, maxw)
    lw = max(line_width(l, f) for l in lines)
    lhpx = int(size * lh)
    bw, bh = int(lw + 2 * pad[0]), int(lhpx * len(lines) + 2 * pad[1] - (lhpx - size) + 6)
    bx = (W - bw) // 2
    d = ImageDraw.Draw(img)
    d.rectangle([bx, y, bx + bw, y + bh], fill=WHITE)
    for i, l in enumerate(lines):
        x = (W - line_width(l, f)) / 2
        draw_line(img, d, l, f, x, y + pad[1] + i * lhpx - int(size * 0.08), INK)
    return y + bh

def white_text(img, text, y, size=50, maxw=900, lh=1.3):
    f = font(size, 500)
    lines = wrap(text, f, maxw)
    lhpx = int(size * lh)
    # shadow layer
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
    sd = ImageDraw.Draw(sh)
    for i, l in enumerate(lines):
        x = (W - line_width(l, f)) / 2
        draw_line(sh, sd, [(t[0], False, t[2], t[3]) for t in l], f, x + 2, y + i * lhpx + 3, (0, 0, 0), skip_emoji=True)
    sh = sh.filter(ImageFilter.GaussianBlur(6))
    img.alpha_composite(sh)
    d = ImageDraw.Draw(img)
    for i, l in enumerate(lines):
        x = (W - line_width(l, f)) / 2
        draw_line(img, d, l, f, x, y + i * lhpx, WHITE)
    return y + lhpx * len(lines)

def poll(img, y, options):
    """Instagram-style poll card."""
    d = ImageDraw.Draw(img)
    cw, ch = 560, 70 * len(options) + 50
    cx = (W - cw) // 2
    d.rounded_rectangle([cx, y, cx + cw, y + ch], 28, fill=(245, 245, 245))
    f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 28)
    for i, o in enumerate(options):
        oy = y + 25 + i * 70
        d.rounded_rectangle([cx + 25, oy, cx + cw - 25, oy + 56], 20, fill=WHITE, outline=(225, 225, 225), width=2)
        d.text((cx + 50, oy + 12), o, font=f, fill=(40, 40, 40))
    return y + ch

def bg(path, crop, darken=1.0):
    im = Image.open(path).convert("RGB")
    x0, y0, cw = crop
    chh = int(cw * H / W)
    im = im.crop((x0, y0, x0 + cw, y0 + chh)).resize((W, H), Image.LANCZOS)
    if darken != 1.0:
        im = ImageEnhance.Brightness(im).enhance(darken)
    return im.convert("RGBA")

def dots(img, n, i):
    pass  # Instagram adiciona os indicadores sozinho
