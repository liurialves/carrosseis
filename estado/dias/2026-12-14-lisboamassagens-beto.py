"""@lisboamassagens 14/12/2026 (Beto; molde de 13/12): um carrossel por terapeuta (pedido do dono no chat). Nomes dados pelo dono:
Melissa (fotos de vestido vermelho e preto), Daniela (blazer cinza), Ladilene (3.ª foto, de óculos).
Ladilene: site em 13/12 lista Lisboa, Terapêutica e Drenagem Linfática. Melissa e Daniela: sem dados do site (não confirmados)."""
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R = "/home/claude/carrosseis"; W, H = 1080, 1350
UP = "/root/.claude/uploads/c7e511cf-77b8-51a1-8b2a-56c50432e7ce/"
SERIF = f"{R}/assets/fonts/InstrumentSerif-Regular.ttf"; INTER = f"{R}/assets/fonts/Inter.ttf"
AREIA, CAFE, CREME = (201, 164, 134), (30, 23, 18), (244, 237, 228)
T = [
 {"nome": "Beto", "pasta": "lisboamassagens-beto", "fotos": ["d4731dcb", "545fffa5", "da690ae7", "cb8b4bea"], "info": None,
  "frases": ["O espaço onde vais ser atendido.", "Fala com ele antes de marcar.", "Combina dia, hora e local."]},
]
def fundo():
    im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im)
    for y in range(H):
        t = y / H; d.line((0, y, W, y), fill=tuple(int(a + (b - a) * t) for a, b in zip((50, 38, 29), (24, 18, 14))))
    lay = Image.new("L", (W, H), 0); ImageDraw.Draw(lay).ellipse((300, -400, 1400, 600), fill=90)
    im.paste(Image.new("RGB", (W, H), AREIA), (0, 0), lay.filter(ImageFilter.GaussianBlur(170))); return im
def centro(d, y, txt, f, cor, maxw=920, gap=1.15):
    ws, ls, cur = txt.split(), [], ""
    for p in ws:
        t = (cur + " " + p).strip()
        if d.textlength(t, font=f) <= maxw: cur = t
        else: ls.append(cur); cur = p
    ls.append(cur)
    for l in ls: d.text(((W - d.textlength(l, font=f)) / 2, y), l, font=f, fill=cor); y += int(f.size * gap)
    return y
def rod(d, n, tot):
    f = ImageFont.truetype(INTER, 24); t = f"LISBOAMASSAGEM.PT  •  {n:02d}/{tot:02d}"
    d.text(((W - d.textlength(t, font=f)) / 2, H - 70), t, font=f, fill=AREIA)
def foto(im, d, k, ph=860, y0=100):
    src = Image.open(UP + k + "-image.webp").convert("RGB")
    g = src.convert("L"); rows = [sum(g.crop((0, y, g.width, y + 1)).getdata()) / g.width for y in range(g.height)]
    ok = [y for y, m in enumerate(rows) if m > 30]
    if ok: src = src.crop((0, ok[0], src.width, ok[-1] + 1))
    pw = int(ph * src.width / src.height)
    if pw > 860: pw = 860; ph = int(pw * src.height / src.width)
    f = src.resize((pw, ph), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 60, 2)); x0 = (W - pw) // 2
    d.rectangle((x0 - 10, y0 - 10, x0 + pw + 10, y0 + ph + 10), fill=CREME); im.paste(f, (x0, y0)); return y0 + ph
def pill(d, y, txt):
    fl = ImageFont.truetype(INTER, 22); w = d.textlength(txt, font=fl) + 60
    d.rounded_rectangle(((W - w) / 2, y, (W + w) / 2, y + 52), 26, fill=AREIA)
    d.text(((W - d.textlength(txt, font=fl)) / 2, y + 14), txt, font=fl, fill=CAFE)
for t in T:
    out = f"{R}/posts/2026-12-14/{t['pasta']}"; os.makedirs(out, exist_ok=True)
    tot = len(t["fotos"]) + 2; n = t["nome"]; ims = []
    im = fundo(); d = ImageDraw.Draw(im); y = foto(im, d, t["fotos"][0], 820, 90)
    pill(d, y + 40, "TERAPEUTA LISBOA MASSAGEM")
    y = centro(d, y + 110, f"Conhece o {n}.", ImageFont.truetype(SERIF, 96), CREME)
    f = ImageFont.truetype(INTER, 26); d.text((W - 190, H - 120), "DESLIZA →", font=f, fill=AREIA)
    rod(d, 1, tot); ims.append(im)
    frases = t["frases"]
    for i, k in enumerate(t["fotos"][1:]):
        im = fundo(); d = ImageDraw.Draw(im); y = foto(im, d, k)
        centro(d, y + 70, frases[i % len(frases)], ImageFont.truetype(SERIF, 62), CREME); rod(d, len(ims) + 1, tot); ims.append(im)
    im = Image.new("RGB", (W, H), CREME); d = ImageDraw.Draw(im)
    y = centro(d, 230, f"Como marcar com o {n}", ImageFont.truetype(SERIF, 84), CAFE) + 40
    if t["info"]: y = centro(d, y, t["info"], ImageFont.truetype(INTER, 36), (150, 112, 86)) + 40
    fi = ImageFont.truetype(INTER, 36)
    for j, s in enumerate(["Abre o perfil dele em lisboamassagem.pt.", "Vê as massagens e a zona de atendimento.", "Fala com ele direto no WhatsApp.", "Combina dia, hora e local."]):
        d.ellipse((120, y, 180, y + 60), fill=AREIA); num = str(j + 1)
        d.text((150 - d.textlength(num, font=fi) / 2, y + 9), num, font=fi, fill=CAFE)
        d.text((210, y + 9), s, font=fi, fill=CAFE); y += 110
    rod(d, len(ims) + 1, tot); ims.append(im)
    im = Image.new("RGB", (W, H), CREME); d = ImageDraw.Draw(im)
    y = centro(d, 400, f"Marca com o {n}", ImageFont.truetype(SERIF, 96), CAFE)
    y = centro(d, y + 20, "O link está na bio: lisboamassagem.pt", ImageFont.truetype(INTER, 34), (150, 112, 86))
    d.rounded_rectangle((300, y + 50, 780, y + 140), 45, fill=AREIA); fb = ImageFont.truetype(INTER, 34); s = "Ver o perfil dele"
    d.text(((W - d.textlength(s, font=fb)) / 2, y + 74), s, font=fb, fill=CAFE)
    centro(d, y + 220, "Envia este post a quem precisa de uma pausa.", ImageFont.truetype(INTER, 30), (110, 84, 64))
    rod(d, tot, tot); ims.append(im)
    nomes = ["CAPA"] + [f"fatia-{i}" for i in range(1, tot)]
    for nm, im in zip(nomes, ims): im.save(f"{out}/{nm}.jpg", quality=92)
    sh = Image.new("RGB", (tot * 280, 348), "white")
    for i, im in enumerate(ims): sh.paste(im.resize((270, 338)), (i * 280, 5))
    sh.save(f"{out}/prancha.jpg", quality=85); print(out, nomes)
