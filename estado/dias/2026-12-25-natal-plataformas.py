"""Pedido do dono no chat (25/12/2026, 10:40): 1 post de Feliz Natal para @lisboamassagens e 1 para @medportugal.pt,
com design que chame a atenção, legenda com SEO e CTA para registo no site.
LM: fatos do site relido hoje (+112 terapeutas, +16 cidades, registo gratuito sem cartão, sem comissão, planos pagos com
destaque na pesquisa, Elite com destaque máximo). MED: site não abriu hoje; só registo grátis e contacto direto.
Capa desenhada à mão (enfeites, estrelas, luzes) com a paleta de cada marca; slides internos no molde."""
import importlib.util, random, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R = "/home/claude/carrosseis"; W, H = 1080, 1350
def mod(n, p):
    s = importlib.util.spec_from_file_location(n, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
m = mod("molde", f"{R}/estado/dias/2026-12-02-institucionais.py")
g = mod("g14", f"{R}/estado/dias/2026-12-14-plataformas.py")
pr = mod("g15", f"{R}/estado/dias/2026-12-15-plataformas.py").prancha
LM, MED, render, grad, glow, inter = m.LM, m.MED, m.render, g.grad, g.glow, m.inter
FR = f"{R}/assets/fonts/Fraunces.ttf"
S, D = f"{R}/assets/spa-fundos", f"{R}/assets/med-fundos"

def estrela(d, x, y, r, cor, w=3):
    for a in range(4):
        ang = a * math.pi / 4
        d.line([(x - r * math.cos(ang), y - r * math.sin(ang)), (x + r * math.cos(ang), y + r * math.sin(ang))], fill=cor, width=w)

def festivo(c1, c2, ouro, claro, seed, enfeites=True, arvore=False):
    random.seed(seed)
    im = glow(grad(c1, c2), (140, 380, 940, 1180), ouro, 70, 220)
    # luzes desfocadas
    lay = Image.new("RGB", (W, H), (0, 0, 0)); dl = ImageDraw.Draw(lay)
    for _ in range(46):
        x, y, r = random.randint(0, W), random.randint(0, H), random.randint(6, 26)
        dl.ellipse((x - r, y - r, x + r, y + r), fill=tuple(int(c * random.uniform(0.35, 0.8)) for c in ouro))
    im = Image.blend(im, Image.composite(lay, im, lay.convert("L").point(lambda v: 255 if v else 0)).filter(ImageFilter.GaussianBlur(7)), 0.55)
    d = ImageDraw.Draw(im)
    # grinalda de luzes no topo
    for k in range(0, W + 1, 4):
        y = 40 + 38 * math.sin(k / W * math.pi) 
        d.point((k, y), fill=claro)
    for k in range(18):
        x = 30 + k * 60; y = 40 + 38 * math.sin(x / W * math.pi)
        d.ellipse((x - 7, y - 7, x + 7, y + 7), fill=ouro if k % 2 else claro)
    if enfeites:
        for x, l, r in [(110, 70, 40), (240, 130, 30), (850, 110, 34), (975, 60, 28)]:
            d.line([(x, 0), (x, l)], fill=claro, width=2)
            d.ellipse((x - r, l, x + r, l + 2 * r), fill=ouro)
            d.ellipse((x - r + 10, l + 10, x - r + 30, l + 30), fill=claro)
            d.rectangle((x - 9, l - 12, x + 9, l + 2), fill=claro)
    for _ in range(14):
        estrela(d, random.choice([random.randint(30, 70), random.randint(1010, 1050)]), random.randint(320, 1000), random.randint(6, 12), claro, 2)
    for _ in range(8):
        estrela(d, random.randint(60, 640), random.randint(1195, 1235), random.randint(6, 12), claro, 2)
    if arvore:
        cx, top = 900, 980
        for k in range(5):
            w = 40 + k * 34; y = top + k * 50
            d.line([(cx - w, y + 50), (cx, y), (cx + w, y + 50)], fill=ouro, width=4)
        estrela(d, cx, top - 18, 20, claro, 4)
    return im

def capa(bg, out, logo, marca, label, sub, ouro, claro, pal):
    im = bg.copy(); d = ImageDraw.Draw(im)
    y = 300
    if logo:
        lg = Image.open(logo).convert("RGBA"); lg.thumbnail((420, 260)); im.paste(lg, ((W - lg.width) // 2, 190), lg); y = 420
    else:
        d.text((W / 2, 260), marca, font=inter(46, "Bold"), fill=claro, anchor="mm"); y = 340
    f = inter(30, "Bold"); tw = d.textlength(label, font=f)
    d.rounded_rectangle(((W - tw) / 2 - 26, y, (W + tw) / 2 + 26, y + 58), 29, fill=ouro)
    d.text((W / 2, y + 29), label, font=f, fill=pal["escuro"], anchor="mm")
    ft = ImageFont.truetype(FR, 205)
    try: ft.set_variation_by_axes([144, 700, 100, 0])
    except Exception: pass
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ds = ImageDraw.Draw(sh)
    for t, yy in (("Feliz", y + 230), ("Natal", y + 440)):
        ds.text((W / 2 + 5, yy + 7), t, font=ft, fill=(0, 0, 0, 150), anchor="mm")
    im.paste(sh.filter(ImageFilter.GaussianBlur(8)), (0, 0), sh.filter(ImageFilter.GaussianBlur(8)))
    d = ImageDraw.Draw(im)
    d.text((W / 2, y + 230), "Feliz", font=ft, fill=claro, anchor="mm")
    d.text((W / 2, y + 440), "Natal", font=ft, fill=ouro, anchor="mm")
    estrela(d, W / 2 + 330, y + 150, 26, claro, 4)
    yy = y + 600
    m.texto(d, (110, yy), sub, inter(40, "Medium"), claro, W - 220, 1.3, centro=True)
    d.text((W - 90, H - 130), "DESLIZA →" if marca.startswith("LISBOA") else "DESLIZE →", font=inter(28, "Bold"), fill=ouro, anchor="ra")
    d.text((W / 2, H - 70), f"{marca}  •  01/04", font=inter(26, "Medium"), fill=(200, 200, 200), anchor="ma")
    im.save(f"{out}/CAPA.jpg", quality=92, subsampling=0)

LMo, LMc = (201, 164, 134), (244, 237, 228)
MDo, MDc = (64, 182, 172), (235, 246, 246)
fl = [festivo((52, 40, 30), (20, 15, 11), LMo, LMc, s, e, a) for s, e, a in [(1, True, False), (2, False, True), (3, False, False)]]
fm = [festivo((16, 52, 74), (8, 28, 44), MDo, MDc, s, e, a) for s, e, a in [(4, True, False), (5, False, True), (6, False, False)]]
for k, im in enumerate(fl): im.save(f"{S}/58-natal-{k+1}.jpg", quality=92)
for k, im in enumerate(fm): im.save(f"{D}/52-petroleo-natal-{k+1}.jpg", quality=92)

lm = [
  {"bg": f"{S}/58-natal-1.jpg", "escurecer": 0.0},
  {"bg": f"{S}/58-natal-2.jpg", "escurecer": 0.0, "y": 300, "etiqueta": "OBRIGADO",
   "titulo": "2026 foi feito por quem cuida dos outros.", "tam": 92,
   "sub": "Aos +112 terapeutas em +16 cidades e a cada pessoa que marcou a sua massagem connosco: obrigado."},
  {"titulo": "Depois das festas, o corpo pede uma pausa.", "tam": 84, "y": 260, "itens": [
     "Relaxante, para desligar a cabeça.",
     "Descontraturante, para as costas que carregaram o ano.",
     "Drenagem linfática e reflexologia.",
     "A casal, para começar 2027 a dois."]},
  {"bg": f"{S}/58-natal-3.jpg", "escurecer": 0.0, "y": 300, "etiqueta": "ÉS TERAPEUTA?",
   "titulo": "Começa 2027 com o teu perfil no ar.", "tam": 92,
   "sub": "Registo gratuito, sem cartão e sem comissão. Queres aparecer primeiro? Os planos pagos dão destaque na pesquisa e o Elite dá destaque máximo.",
   "botao": "Criar o meu perfil", "nota": "Procuras massagem? Link na bio: lisboamassagem.pt\nEnvia este post a quem merece uma pausa."},
]
med = [
  {"bg": f"{D}/52-petroleo-natal-1.jpg", "escurecer": 0.0},
  {"bg": f"{D}/52-petroleo-natal-2.jpg", "escurecer": 0.0, "y": 300, "etiqueta": "OBRIGADO",
   "titulo": "Obrigado a quem cuidou de tantas pessoas em 2026.", "tam": 90,
   "sub": "Aos profissionais e aos pacientes que encontraram na MedPortugal um contacto direto, sem intermediários."},
  {"titulo": "Comece 2027 a cuidar de si.", "tam": 92, "y": 300, "numerado": True, "itens": [
     "Escolha a especialidade de que precisa.",
     "Encontre um profissional na sua cidade.",
     "Fale com ele diretamente e marque."]},
  {"bg": f"{D}/52-petroleo-natal-3.jpg", "escurecer": 0.0, "y": 320, "etiqueta": "É PROFISSIONAL DE SAÚDE?",
   "titulo": "Deixe os pacientes encontrá-lo em 2027.", "tam": 92,
   "sub": "O registo é gratuito e os pacientes falam consigo diretamente.",
   "botao": "Registar-me grátis", "nota": "Procura um profissional? medportugal.pt, link na bio.\nEnvie este post a um colega."},
]
a, b = f"{R}/posts/2026-12-25/lisboamassagens-natal", f"{R}/posts/2026-12-25/medportugal-natal"
render(lm, a, "LISBOAMASSAGEM.PT", LM); render(med, b, "MEDPORTUGAL.PT", MED)
capa(fl[0], a, f"{R}/assets/logos/lisboa-massagem.png", "LISBOAMASSAGEM.PT", "A LISBOA MASSAGEM DESEJA-TE",
     "Que este Natal te traga descanso e paz.", LMo, LMc, LM)
capa(fm[0], b, None, "MEDPORTUGAL.PT", "A MEDPORTUGAL DESEJA-LHE",
     "Que 2027 comece com saúde e com as pessoas certas por perto.", MDo, MDc, MED)

