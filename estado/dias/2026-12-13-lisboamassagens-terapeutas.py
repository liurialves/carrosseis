"""@lisboamassagens 13/12/2026: carrossel "Conhece algumas das nossas terapeutas" com as 7 fotos enviadas pelo dono no chat
(pedido: publicar agora). Sem nomes (o dono não indicou quem é quem). Só textos neutros; nenhuma categoria sensual."""
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
R = "/home/claude/carrosseis"; W, H = 1080, 1350
UP = "/root/.claude/uploads/c7e511cf-77b8-51a1-8b2a-56c50432e7ce/"
FOTOS = ["f9471703", "3d5dc98e", "f374d45b", "3710b117", "6f8ecee9", "11e06567", "af31e016"]
SERIF = f"{R}/assets/fonts/InstrumentSerif-Regular.ttf"; INTER = f"{R}/assets/fonts/Inter.ttf"
AREIA, CAFE, CREME = (201, 164, 134), (30, 23, 18), (244, 237, 228)
OUT = f"{R}/posts/2026-12-13/lisboamassagens-2"; os.makedirs(OUT, exist_ok=True)

def fundo():
    im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im)
    for y in range(H):
        t = y / H; d.line((0, y, W, y), fill=tuple(int(a + (b - a) * t) for a, b in zip((50, 38, 29), (24, 18, 14))))
    lay = Image.new("L", (W, H), 0); ImageDraw.Draw(lay).ellipse((300, -400, 1400, 600), fill=90)
    im.paste(Image.new("RGB", (W, H), AREIA), (0, 0), lay.filter(ImageFilter.GaussianBlur(170)))
    return im

def centro(d, y, txt, f, cor, maxw=920, gap=1.12):
    palavras, linhas, cur = txt.split(), [], ""
    for p in palavras:
        t = (cur + " " + p).strip()
        if d.textlength(t, font=f) <= maxw: cur = t
        else: linhas.append(cur); cur = p
    linhas.append(cur)
    for l in linhas:
        d.text(((W - d.textlength(l, font=f)) / 2, y), l, font=f, fill=cor); y += int(f.size * gap)
    return y

def rodape(d, n, tot):
    f = ImageFont.truetype(INTER, 24); t = f"LISBOAMASSAGEM.PT  •  {n:02d}/{tot:02d}"
    d.text(((W - d.textlength(t, font=f)) / 2, H - 70), t, font=f, fill=AREIA)

TOT = len(FOTOS) + 2
# capa
im = fundo(); d = ImageDraw.Draw(im)
logo = Image.open(f"{R}/assets/logos/lisboa-massagem.png").convert("RGBA"); logo.thumbnail((440, 300))
im.paste(logo, ((W - logo.width) // 2, 150), logo)
# mosaico de 3 fotos
xs = [90, 390, 690]
for i, k in enumerate([FOTOS[2], FOTOS[3], FOTOS[1]]):
    f = ImageOps.fit(Image.open(UP + k + "-image.webp").convert("RGB"), (300, 400), centering=(0.5, 0.25))
    f = f.resize((300, 400), Image.LANCZOS); im.paste(f, (xs[i], 420))
y = centro(d, 880, "Conhece algumas das nossas terapeutas.", ImageFont.truetype(SERIF, 84), CREME)
centro(d, y + 20, "Escolhe, fala direto no WhatsApp e marca.", ImageFont.truetype(INTER, 34), AREIA)
f = ImageFont.truetype(INTER, 28); d.text((W - 210, H - 140), "DESLIZA →", font=f, fill=AREIA)
rodape(d, 1, TOT); im.save(f"{OUT}/CAPA.jpg", quality=92)

frases = ["Atendimento com marcação direta.", "Fala com ela antes de marcar.", "Combina dia, hora e local.",
          "Perfil completo no site.", "Contacto direto, sem intermediários.", "Escolhe a massagem que procuras.",
          "Marca a tua pausa desta semana."]
for i, k in enumerate(FOTOS):
    im = fundo(); d = ImageDraw.Draw(im)
    src = Image.open(UP + k + "-image.webp").convert("RGB")
    ph = 900; pw = int(ph * src.width / src.height)
    if pw > 860: pw = 860; ph = int(pw * src.height / src.width)
    f = src.resize((pw, ph), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 60, 2))
    x0, y0 = (W - pw) // 2, 110
    d.rectangle((x0 - 10, y0 - 10, x0 + pw + 10, y0 + ph + 10), fill=CREME)
    im.paste(f, (x0, y0))
    y = y0 + ph + 50
    d.rounded_rectangle(((W - 330) // 2, y, (W + 330) // 2, y + 52), 26, fill=AREIA)
    lab = "TERAPEUTA LISBOA MASSAGEM"; fl = ImageFont.truetype(INTER, 20)
    d.text(((W - d.textlength(lab, font=fl)) / 2, y + 15), lab, font=fl, fill=CAFE)
    centro(d, y + 80, frases[i], ImageFont.truetype(SERIF, 58), CREME)
    rodape(d, i + 2, TOT); im.save(f"{OUT}/fatia-{i+1}.jpg", quality=92)

# CTA
im = Image.new("RGB", (W, H), CREME); d = ImageDraw.Draw(im)
y = centro(d, 380, "Pede a tua massagem", ImageFont.truetype(SERIF, 100), CAFE)
y = centro(d, y + 20, "O link está na bio: lisboamassagem.pt", ImageFont.truetype(INTER, 34), (150, 112, 86))
d.rounded_rectangle((300, y + 50, 780, y + 140), 45, fill=AREIA)
fb = ImageFont.truetype(INTER, 34); t = "Encontrar terapeuta"
d.text(((W - d.textlength(t, font=fb)) / 2, y + 74), t, font=fb, fill=CAFE)
y = centro(d, y + 210, "És terapeuta? Anuncia-te grátis no mesmo link.", ImageFont.truetype(INTER, 30), (110, 84, 64))
centro(d, y + 10, "Envia este post a quem precisa de uma pausa.", ImageFont.truetype(INTER, 30), (110, 84, 64))
rodape(d, TOT, TOT); im.save(f"{OUT}/fatia-{TOT-1}.jpg", quality=92)

ordem = ["CAPA"] + [f"fatia-{i}" for i in range(1, TOT)]
ims = [Image.open(f"{OUT}/{n}.jpg").resize((270, 338)) for n in ordem]
sh = Image.new("RGB", (5 * 280, 2 * 348), "white")
for i, m in enumerate(ims): sh.paste(m, ((i % 5) * 280, (i // 5) * 348))
sh.save(f"{OUT}/prancha.jpg", quality=85); print("ok", ordem)
