"""03/12/2026, pedido do dono no chat ("Post 3 stories com cta agora"). 3 telas ligadas aos posts do dia (farda 12:40, número mínimo 14:20), CTA "me manda CLIENTES no direct".
Base: 29/11/2026, pedido do dono no chat ("crie stories para agora no instagram e poste"). 5 telas sobre a conta do mês,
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
O = f"{R}/posts/2026-12-03/stories-cta"; os.makedirs(O, exist_ok=True)
FL = lambda x: f"{R}/assets/fotos-liuri/{x}"
tela("/tmp/d03/cafe-crop.jpg", 0.5, [("QUINTA, CEDO", 44, AM), ("Na Aeronáutica eu fazia a cama e a barba todo dia.", 70, B), ("Hoje a minha tarefa chata é outra: mensagens antes do primeiro cliente. Qual é a sua?", 46, B)], f"{O}/01.jpg")
tela(FL("coco-verde-mesa.jpg"), 0.4, [("UMA PERGUNTA", 44, AM), ("Quantos clientes você precisa só para pagar as contas do mês?", 70, B), ("Se você não sabe esse número, está trabalhando no escuro.", 46, B)], f"{O}/02.jpg")
tela(FL("cafe-tapioca-mesa-casa.jpg"), 0.4, [("FAZ COMIGO", 44, AM), ("Me manda CLIENTES aqui no direct.", 76, B), ("Eu te ajudo a fazer essa conta e respondo pessoalmente.", 52, AM)], f"{O}/03.jpg")
print("ok")
