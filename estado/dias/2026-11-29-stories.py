"""29/11/2026, pedido do dono no chat ("crie stories para agora no instagram e poste"). 5 telas sobre a conta do mês,
ligadas aos posts de 14:20 (empréstimo) e 20:30 (prova). Fotos que saíram do 22:15 cancelado + historia-portugal 66.
Enquete e caixa de pergunta não passam pela API do Buffer: o dono acrescenta à mão (ver relatório)."""
import runpy, os
m = runpy.run_path("/home/claude/carrosseis/estado/dias/2026-11-28-stories-banho.py", run_name="lib") if False else None
import sys
sys.path.insert(0, "/home/claude/carrosseis/scripts")
from preset_liuri import aplicar
from PIL import Image, ImageDraw, ImageFont, ImageOps
R = "/home/claude/carrosseis"; D = lambda x: f"/tmp/d29/{x}.jpg"
W, H = 1080, 1920; AM = (245, 197, 24); B = (255, 255, 255)
def font(sz, w="Bold"):
    f = ImageFont.truetype(f"{R}/assets/fonts/Inter.ttf", sz)
    try: f.set_variation_by_name(w)
    except Exception: pass
    return f
def wrap(d, t, f, mw):
    out = []; l = ""
    for w in t.split(" "):
        x = (l + " " + w).strip()
        if d.textlength(x, font=f) <= mw: l = x
        else: out.append(l); l = w
    out.append(l); return out
def tela(foto, foco, linhas, out, nota=None, preset=True):
    im = ImageOps.exif_transpose(Image.open(foto)).convert("RGB")
    if preset: im = aplicar(im)
    s = max(W / im.width, H / im.height); im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1))
    x = (im.width - W) // 2; y = int((im.height - H) * foco); im = im.crop((x, y, x + W, y + H))
    g = Image.new("L", (1, H))
    for i in range(H): g.putpixel((0, i), int(235 * max(0, (i - H * 0.38) / (H * 0.62)) ** 0.9))
    im.paste(Image.new("RGB", (W, H), "black"), (0, 0), g.resize((W, H)))
    d = ImageDraw.Draw(im); blocos = []
    for txt, sz, cor in linhas:
        txt = txt.replace(" €", " €")
        f = font(sz); blocos.append([(l, f, cor) for l in wrap(d, txt, f, W - 140)] + [None])
    hs = sum((it[1].size + 14) if it else 30 for b in blocos for it in b)
    y = H - 330 - hs
    for b in blocos:
        for it in b:
            if it is None: y += 30; continue
            l, f, cor = it; tw = d.textlength(l, font=f)
            d.text(((W - tw) / 2, y), l, font=f, fill=cor); y += f.size + 14
    if nota:
        f = font(28, "Regular"); tw = d.textlength(nota, font=f); d.text(((W - tw) / 2, H - 260), nota, font=f, fill=(210, 210, 210))
    im.save(out, quality=92)
O = f"{R}/posts/2026-11-29/stories-conta"; os.makedirs(O, exist_ok=True)
tela(D("hp69"), 0.35, [("DOMINGO EM LISBOA", 44, AM), ("Hoje eu fiz a conta que quase nenhum dono de negócio faz.", 70, B), ("Te mostro nos próximos stories.", 46, B)], f"{O}/01.jpg")
tela(D("macbook-blur"), 0.3, [("A CONTA", 44, AM), ("Quanto rendeu cada atendimento em novembro?", 72, B), ("Faturamento do mês ÷ número de atendimentos. Leva 10 minutos.", 46, B)], f"{O}/02.jpg")
tela(D("escada9532"), 0.4, [("O MEU NÚMERO, NA MASSAGEM", 44, AM), ("Fevereiro: 90,67 € por atendimento. Outubro: 178,59 €.", 70, B), ("Hoje às 20:30 eu conto no feed o que mudou.", 46, B)], f"{O}/03.jpg", "Planilha de 2026, só da massagem.")
tela(D("hp66"), 0.45, [("NO COMEÇO EM LISBOA", 44, AM), ("Eu precisava de 800 a 900 € por mês e recebia 700 €.", 70, B), ("A história inteira sai hoje às 14:20.", 46, B)], f"{O}/04.jpg")
tela(D("hp37c"), 0.4, [("E VOCÊ?", 44, AM), ("Quanto rende cada atendimento no seu negócio?", 68, B), ("Me manda CLIENTES aqui no direct que eu te respondo pessoalmente.", 52, AM)], f"{O}/05.jpg")
print("ok")
