"""Plataformas Lisboa Massagem + MedPortugal (18/12/2026), dentro da rotina do Plano 100k.
LM: lisboamassagem.pt relido hoje: "+92 terapeutas", "+17 cidades", cliente não paga taxa, plano grátis sem cartão, sem comissão.
MED: medportugal.pt NÃO pôde ser relido (sem permissão no WebFetch, pesquisa sem resultado); sem números, só fatos de 12/12.
Temas: LM C institucional (cidades, sem taxa, contacto direto); MED A (preparar a consulta). Fundos novos: spa 34 a 36, med 28 a 30."""
import importlib.util, math
from PIL import Image, ImageDraw
R = "/home/claude/carrosseis"
def mod(n, p):
    s = importlib.util.spec_from_file_location(n, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
m = mod("molde", f"{R}/estado/dias/2026-12-02-institucionais.py")
g = mod("g14", f"{R}/estado/dias/2026-12-14-plataformas.py")
pr = mod("g15", f"{R}/estado/dias/2026-12-15-plataformas.py").prancha
LM, MED, render, grad, glow = m.LM, m.MED, m.render, g.grad, g.glow
W, H = 1080, 1350
S, D = f"{R}/assets/spa-fundos", f"{R}/assets/med-fundos"

def fundos():
    for pasta, ns, c1, c2, ac, li in [(S, ("34-teia", "35-hexagonos", "36-mare"), (50, 39, 29), (21, 16, 12), (201, 164, 134), (92, 72, 56)),
                                      (D, ("28-petroleo-teia", "29-petroleo-hexagonos", "30-petroleo-mare"), (16, 50, 72), (9, 30, 46), (64, 182, 172), (36, 94, 108))]:
        im = glow(grad(c1, c2), (500, -400, 1500, 500), ac, 90, 190); d = ImageDraw.Draw(im)
        pts = [(700, 60), (850, 170), (1000, 80), (940, 300), (760, 290), (1060, 220), (880, 400)]
        for i, p in enumerate(pts):
            for q in pts[i + 1:]:
                if math.dist(p, q) < 230: d.line((*p, *q), fill=li, width=2)
        for x, y in pts: d.ellipse((x - 7, y - 7, x + 7, y + 7), fill=ac)
        im.save(f"{pasta}/{ns[0]}.jpg", quality=92)
        im = glow(grad(c2, c1), (-300, -400, 700, 500), ac, 85, 180); d = ImageDraw.Draw(im)
        for a, b in [(0, 0), (1, 0), (2, 0), (0, 1), (1, 1), (2, 1), (1, 2), (2, 2)]:
            cx, cy = 720 + a * 156 + (b % 2) * 78, 60 + b * 135
            d.polygon([(cx + 84 * math.sin(math.pi / 3 * k), cy + 84 * math.cos(math.pi / 3 * k)) for k in range(6)], outline=li)
        im.save(f"{pasta}/{ns[1]}.jpg", quality=92)
        im = glow(grad(c1, c2), (300, 900, 1400, 1800), ac, 90, 190); d = ImageDraw.Draw(im)
        for k in range(7): d.line([(x, 60 + k * 38 + 26 * math.sin(x / 150 + k * .5)) for x in range(0, W + 10, 10)], fill=li, width=2)
        im.save(f"{pasta}/{ns[2]}.jpg", quality=92)

lm = [
  {"bg": f"{S}/34-teia.jpg", "escurecer": 0.1, "logo": f"{R}/assets/logos/lisboa-massagem.png", "logo_w": 440, "logo_y": 130,
   "y": 520, "etiqueta": "EM PORTUGAL", "titulo": "Escolher massagem à sorte sai caro.", "tam": 104,
   "sub": "+92 terapeutas em +17 cidades.", "arraste": True},
  {"bg": f"{S}/35-hexagonos.jpg", "escurecer": 0.1, "y": 480, "etiqueta": "PERTO DE TI",
   "titulo": "Começa pelo teu distrito.", "tam": 96,
   "sub": "Filtras por zona, escolhes o tipo de massagem e vês quem trabalha perto de ti."},
  {"titulo": "O que não vais encontrar", "tam": 84, "y": 320, "numerado": True, "itens": [
     "Taxa para o cliente. Pesquisar e contactar não custa nada.",
     "Intermediários. Falas direto por WhatsApp.",
     "Horário imposto. O dia, a hora e o local combinam-se entre os dois.",
     "Perfil às escuras. Vês as fotos, as massagens e as avaliações antes."]},
  {"bg": f"{S}/36-mare.jpg", "escurecer": 0.1, "y": 440, "etiqueta": "PARA TERAPEUTAS",
   "titulo": "Quem procura na tua cidade encontra-te?", "tam": 90,
   "sub": "Registo grátis, sem cartão e sem comissão. O plano Elite dá prioridade na pesquisa."},
  {"titulo": "Pede a tua massagem", "tam": 92, "y": 440, "sub": "Pesquisa pelo teu distrito. O link está na bio: lisboamassagem.pt",
   "botao": "Pedir massagem agora", "nota": "És terapeuta? Anuncia-te grátis no mesmo link.\nEnvia este post a quem anda a adiar a massagem."},
]
med = [
  {"bg": f"{D}/28-petroleo-teia.jpg", "escurecer": 0.0, "y": 440, "etiqueta": "ANTES DA CONSULTA",
   "titulo": "A consulta é curta. Prepare-a na véspera.", "tam": 94,
   "sub": "Guarde esta lista para a próxima marcação.", "arraste": True},
  {"bg": f"{D}/29-petroleo-hexagonos.jpg", "escurecer": 0.0, "y": 440, "etiqueta": "ACONTECE A MUITA GENTE",
   "titulo": "Só no caminho para casa se lembra da pergunta.", "tam": 92,
   "sub": "Escrever tudo na véspera demora cinco minutos."},
  {"titulo": "Leve isto consigo", "tam": 92, "y": 320, "numerado": True, "itens": [
     "A lista dos medicamentos e as doses.",
     "Os exames e relatórios mais recentes.",
     "Quando começou a queixa e o que a faz melhorar ou piorar.",
     "As suas alergias e as doenças que já teve."]},
  {"bg": f"{D}/30-petroleo-mare.jpg", "escurecer": 0.0, "y": 330, "etiqueta": "COPIE ESTAS PERGUNTAS",
   "titulo": "Três perguntas\npara fazer na consulta", "tam": 78, "itens": [
     "O que devo fazer em casa a partir de hoje?",
     "Que sinais me devem fazer voltar mais cedo?",
     "Quando devemos voltar a falar?"],
   "nota": "Numa emergência, ligue 112."},
  {"titulo": "Encontre um profissional", "tam": 88, "y": 440, "sub": "Fale diretamente com ele por WhatsApp. O link está na bio: medportugal.pt",
   "botao": "Encontrar profissional", "nota": "É profissional de saúde? Registe-se grátis no mesmo link.\nEnvie este post a quem tem consulta marcada."},
]
if __name__ == "__main__":
    fundos()
    a, b = f"{R}/posts/2026-12-18/lisboamassagens-1", f"{R}/posts/2026-12-18/medportugal-1"
    render(lm, a, "LISBOAMASSAGEM.PT", LM); render(med, b, "MEDPORTUGAL.PT", MED)
    sh = Image.new("RGB", (2050, 1020)); sh.paste(pr(a), (0, 0)); sh.paste(pr(b), (0, 510)); sh.save("/tmp/claude-0/plat.jpg")
