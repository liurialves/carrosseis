"""@lisboamassagens · carrossel de terapeuta, design v2 (pedido do dono em 14/12/2026):
degradê nude com as cores da marca, fontes Fraunces (títulos, suave) e Nunito (texto, arredondada),
foto da capa e das fatias de foto a ocupar o slide inteiro (sem moldura).
Uso: python3 scripts/render_lm_terapeuta.py spec.json
spec: {"nome": "Beto", "genero": "m"|"f", "saida": "posts/AAAA-MM-DD/lisboamassagens-beto",
       "fotos": ["/caminho/capa.jpg", "/caminho/2.jpg", ...], "foco": [0.35, ...] (opcional, altura do rosto 0-1),
       "frases": ["legenda da foto 2", ...], "info": "texto opcional no slide de como marcar"}"""
import sys, json, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); W, H = 1080, 1350
CREME, NUDE, AREIA, ROSE, CAFE = (247, 240, 233), (234, 216, 200), (201, 164, 134), (222, 190, 172), (46, 33, 25)
def F(nome, tam, peso):
    f = ImageFont.truetype(f"{R}/assets/fonts/{nome}.ttf", tam)
    if nome == "Fraunces": f.set_variation_by_axes([72, peso, 100, 0])
    else: f.set_variation_by_axes([peso])
    return f
def degrade():
    im = Image.new("RGB", (W, H)); px = im.load()
    for y in range(H):
        for x in range(0, W, 4):
            t = min(1, max(0, (0.65 * y / H + 0.35 * x / W))); t = t * t * (3 - 2 * t)
            c = tuple(int(a + (b - a) * t) for a, b in zip(CREME, ROSE))
            for k in range(4):
                if x + k < W: px[x + k, y] = c
    lay = Image.new("L", (W, H), 0); ImageDraw.Draw(lay).ellipse((520, -380, 1500, 560), fill=120)
    im.paste(Image.new("RGB", (W, H), (252, 247, 242)), (0, 0), lay.filter(ImageFilter.GaussianBlur(160)))
    return im
def preset_nude(im, forca=1.0):
    """Preset "Nude Spa" da Lisboa Massagem (14/12/2026): corrige luz azul/LED, aquece, mate suave,
    menos saturação, sombras café e altas luzes creme, nitidez suave."""
    a = np.asarray(im).astype(np.float32) / 255.0
    m = a.reshape(-1, 3).mean(0); g = m.mean()
    if m[2] > m[0]: a = a * np.clip(1 + 0.85 * (g / np.maximum(m, 1e-3) - 1), 0.8, 1.4)   # só corrige luz fria/LED
    a[..., 0] *= 1.05; a[..., 1] *= 1.01; a[..., 2] *= 0.90
    a = np.clip(a, 0, 1); a = a - 0.12 * np.sin(2 * np.pi * a) / (2 * np.pi) * 2.2
    lum = (a * [0.299, 0.587, 0.114]).sum(-1, keepdims=True)
    a = lum + (a - lum) * 0.93
    sh = np.array([58, 40, 30], np.float32) / 255; hi = np.array([247, 236, 224], np.float32) / 255
    w_sh = np.clip(1 - lum * 2.2, 0, 1) * 0.16; w_hi = np.clip(lum * 2 - 1.1, 0, 1) * 0.18
    a = a * (1 - w_sh - w_hi) + sh * w_sh + hi * w_hi
    a = 0.04 + a * 0.95
    a = np.clip(a, 0, 1); out = Image.fromarray((a * 255).astype(np.uint8))
    out = out.filter(ImageFilter.UnsharpMask(1.6, 45, 2))
    return Image.blend(im, out, forca) if forca < 1 else out
def cobrir(p, foco):
    im = Image.open(p).convert("RGB"); g = im.convert("L")
    rows = [sum(g.crop((0, y, g.width, y + 1)).get_flattened_data()) / g.width for y in range(g.height)]
    ok = [y for y, m in enumerate(rows) if m > 45]
    if ok: im = im.crop((0, ok[0], im.width, ok[-1] + 1))
    w, h = im.size
    if w / h > W / H: cw, ch = int(h * W / H), h; x0, y0 = (w - cw) // 2, 0
    else: cw, ch = w, int(w * H / W); x0 = 0; y0 = int(min(max(foco * h - ch * 0.35, 0), h - ch))
    return preset_nude(im.crop((x0, y0, x0 + cw, y0 + ch)).resize((W, H), Image.LANCZOS))
def sombra_base(im, inicio=0.45, forca=235):
    g = Image.new("L", (W, H), 0); d = ImageDraw.Draw(g)
    for y in range(int(H * inicio) + 1, H):
        t = (y - H * inicio) / (H * (1 - inicio)); d.line((0, y, W, y), fill=int(forca * t ** 1.4))
    im.paste(Image.new("RGB", (W, H), (58, 40, 30)), (0, 0), g)
def linhas(d, txt, f, maxw):
    ls, cur = [], ""
    for p in txt.split():
        t = (cur + " " + p).strip()
        if d.textlength(t, font=f) <= maxw: cur = t
        else: ls.append(cur); cur = p
    ls.append(cur)
    if len(ls) > 1 and len(ls[-1].split()) == 1: a = ls[-2].split(); ls[-2], ls[-1] = " ".join(a[:-1]), a[-1] + " " + ls[-1]
    return ls
SOMBRA = None   # (imagem, alpha, blur) ativa enquanto desenha um slide
def texto(d, x, y, txt, f, cor, maxw=920, centro=False, gap=1.18):
    ls = linhas(d, txt, f, maxw); pos = []
    for l in ls:
        xx = (W - d.textlength(l, font=f)) / 2 if centro else x
        pos.append((xx, y, l)); y += int(f.size * gap)
    if SOMBRA:
        im, alpha, blur = SOMBRA; lay = Image.new("L", (W, H), 0); dl = ImageDraw.Draw(lay)
        for xx, yy, l in pos: dl.text((xx + 2, yy + 5), l, font=f, fill=alpha, stroke_width=3, stroke_fill=alpha)
        im.paste(Image.new("RGB", (W, H), (30, 20, 14)), (0, 0), lay.filter(ImageFilter.GaussianBlur(blur)))
    for xx, yy, l in pos: d.text((xx, yy), l, font=f, fill=cor)
    return y
def pill(d, x, y, txt, fundo, cor):
    f = F("Nunito", 30, 900); w = d.textlength(txt, font=f)
    d.rounded_rectangle((x, y, x + w + 52, y + 60), 30, fill=fundo); d.text((x + 26, y + 12), txt, font=f, fill=cor)
def rodape(d, n, tot, cor):
    f = F("Nunito", 28, 800); t = f"lisboamassagem.pt  ·  {n}/{tot}"
    d.text(((W - d.textlength(t, font=f)) / 2, H - 62), t, font=f, fill=cor)
def logo(im, y, w, claro):
    lg = Image.open(f"{R}/assets/logos/lisboa-massagem.png").convert("RGBA"); lg = lg.resize((w, int(lg.height * w / lg.width)), Image.LANCZOS)
    a = lg.split()[3]; lg = Image.new("RGBA", lg.size, (CREME if claro else CAFE) + (255,)); lg.putalpha(a)
    im.paste(lg, ((W - w) // 2, y), lg)
def render(spec):
    global SOMBRA
    n = spec["nome"]; m = spec.get("genero", "f") == "m"; art, pron = ("o", "ele") if m else ("a", "ela")
    out = f"{R}/{spec['saida']}"; os.makedirs(out, exist_ok=True)
    fotos = spec["fotos"]; foco = spec.get("foco", [0.3] * len(fotos)); tot = len(fotos) + 2; sl = []
    # capa
    im = cobrir(fotos[0], foco[0]); sombra_base(im, 0.40, 245)
    top = Image.new("L", (W, H), 0); dt = ImageDraw.Draw(top)
    for y in range(260): dt.line((0, y, W, y), fill=int(120 * (1 - y / 260)))
    im.paste(Image.new("RGB", (W, H), (40, 28, 22)), (0, 0), top)
    logo(im, 60, 360, True); d = ImageDraw.Draw(im); SOMBRA = (im, 230, 10)
    ft = F("Fraunces", 128, 650); nl = len(linhas(d, f"Conhece {art} {n}.", ft, 960))
    y0 = H - 140 - 60 - nl * int(128 * 1.18)
    pill(d, 70, y0 - 80, "TERAPEUTA LISBOA MASSAGEM", AREIA, CAFE)
    y = texto(d, 70, y0, f"Conhece {art} {n}.", ft, CREME, 960)
    texto(d, 72, y + 4, "Desliza para veres mais  »", F("Nunito", 40, 750), CREME)
    SOMBRA = None; rodape(d, 1, tot, CREME); sl.append(im)
    # fotos
    for i, p in enumerate(fotos[1:]):
        im = cobrir(p, foco[i + 1]); sombra_base(im, 0.50, 240); d = ImageDraw.Draw(im); SOMBRA = (im, 230, 10)
        texto(d, 70, 1040, spec["frases"][i % len(spec["frases"])], F("Fraunces", 82, 600), CREME, 940)
        SOMBRA = None; rodape(d, i + 2, tot, CREME); sl.append(im)
    # como marcar
    im = degrade(); d = ImageDraw.Draw(im); SOMBRA = (im, 45, 6)
    pill(d, 80, 230, "COMO MARCAR", AREIA, CAFE)
    y = texto(d, 80, 315, f"Marcar com {art} {n} é simples.", F("Fraunces", 96, 650), CAFE, 920) + 40
    if spec.get("info"): y = texto(d, 80, y, spec["info"], F("Nunito", 36, 600), (120, 88, 66), 900) + 30
    fb = F("Nunito", 48, 700); fn = F("Nunito", 40, 900)
    for j, s in enumerate([f"Abre o perfil d{pron} em lisboamassagem.pt.", "Vê as massagens e a zona de atendimento.",
                           f"Fala com {pron} direto no WhatsApp.", "Combina dia, hora e local."]):
        d.ellipse((80, y, 156, y + 76), fill=AREIA); d.text((118 - d.textlength(str(j + 1), font=fn) / 2, y + 14), str(j + 1), font=fn, fill=CREME)
        yy = texto(d, 186, y + 10, s, fb, CAFE, 820, gap=1.22); y = max(y + 135, yy + 40)
    SOMBRA = None; rodape(d, tot - 1, tot, (150, 112, 86)); sl.append(im)
    # CTA
    im = degrade(); logo(im, 160, 420, False); d = ImageDraw.Draw(im); SOMBRA = (im, 45, 6)
    y = texto(d, 0, 540, f"Marca com {art} {n}", F("Fraunces", 118, 650), CAFE, 960, True)
    y = texto(d, 0, y + 10, "O link está na bio: lisboamassagem.pt", F("Nunito", 44, 700), (110, 78, 58), 960, True)
    SOMBRA = None; fb = F("Nunito", 46, 800); t = f"Ver o perfil d{pron}"; tw = d.textlength(t, font=fb)
    d.rounded_rectangle(((W - tw) / 2 - 70, y + 50, (W + tw) / 2 + 70, y + 160), 55, fill=CAFE)
    d.text(((W - tw) / 2, y + 77), t, font=fb, fill=CREME)
    texto(d, 0, y + 230, "Envia este post a quem precisa de uma pausa.", F("Nunito", 40, 700), (110, 78, 58), 960, True)
    rodape(d, tot, tot, (150, 112, 86)); sl.append(im)
    nomes = ["CAPA"] + [f"fatia-{i}" for i in range(1, tot)]
    for nm, im in zip(nomes, sl): im.save(f"{out}/{nm}.jpg", quality=92)
    sh = Image.new("RGB", (tot * 280, 348), "white")
    for i, im in enumerate(sl): sh.paste(im.resize((270, 338)), (i * 280, 5))
    sh.save(f"{out}/prancha.jpg", quality=88); print("OK", out, nomes)
if __name__ == "__main__": render(json.load(open(sys.argv[1])))
