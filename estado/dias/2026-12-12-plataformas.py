"""Plataformas Lisboa Massagem + MedPortugal (12/12/2026), dentro da rotina do Plano 100k (pedido do dono em 12/12).
Sites relidos hoje com WebFetch. LM: "Mais de 78 terapeutas", "+14 Cidades", 4 passos (pesquise, escolha, contacte, agende).
MED: 4 passos iguais; selo "Credenciais verificadas" só após confirmação documental e nunca por plano pago; registo grátis; sem comissão.
@lisboamassagens: tema A/C (quem procura): marcar em 4 passos + tipos permitidos. @medportugal.pt: tema C (como funciona + verificação).
Fundos novos (spa 16 a 18, med 10 a 12) para não repetir os dos últimos 14 dias."""
import importlib.util, math, os, random
from PIL import Image, ImageDraw, ImageFilter
R = "/home/claude/carrosseis"
spec = importlib.util.spec_from_file_location("molde", f"{R}/estado/dias/2026-12-02-institucionais.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
LM, MED, render = m.LM, m.MED, m.render
W, H = 1080, 1350

def grad(c1, c2):
    im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im)
    for y in range(H):
        t = y / H; d.line((0, y, W, y), fill=tuple(int(c1[k] + (c2[k] - c1[k]) * t) for k in range(3)))
    return im

def glow(im, box, cor, a, blur):
    lay = Image.new("L", (W, H), 0); ImageDraw.Draw(lay).ellipse(box, fill=a)
    im.paste(Image.new("RGB", (W, H), cor), (0, 0), lay.filter(ImageFilter.GaussianBlur(blur))); return im

def fundos():
    random.seed(12)
    im = glow(grad((48, 36, 28), (22, 17, 13)), (-300, 700, 700, 1700), (201, 164, 134), 120, 170)
    d = ImageDraw.Draw(im)
    for r in range(200, 1300, 90): d.arc((-r + 100, H - r, r + 100, H + r), 270, 360, fill=(120, 92, 72), width=2)
    im.save(f"{R}/assets/spa-fundos/16-horizonte.jpg", quality=92)
    im = grad((56, 42, 32), (26, 20, 15)); d = ImageDraw.Draw(im)
    for k in range(9):
        x = 120 + k * 110; d.line((x, 0, x - 260, H), fill=(92, 70, 55), width=2)
    glow(im, (500, -200, 1400, 600), (201, 164, 134), 90, 150).save(f"{R}/assets/spa-fundos/17-feixes.jpg", quality=92)
    im = grad((40, 30, 24), (20, 15, 12)); d = ImageDraw.Draw(im)
    for _ in range(26):
        x, y, r = random.randint(0, W), random.randint(0, H), random.randint(30, 140)
        d.ellipse((x - r, y - r, x + r, y + r), outline=(110, 86, 68), width=2)
    im.filter(ImageFilter.GaussianBlur(1.2)).save(f"{R}/assets/spa-fundos/18-gotas.jpg", quality=92)
    im = glow(grad((12, 36, 54), (8, 24, 38)), (500, 800, 1500, 1700), (64, 182, 172), 100, 180)
    d = ImageDraw.Draw(im)
    for y in range(0, H, 46): d.line((0, y, W, y + 220), fill=(22, 58, 74), width=1)
    im.save(f"{R}/assets/med-fundos/10-petroleo-linhas.jpg", quality=92)
    im = grad((10, 30, 46), (14, 42, 60)); d = ImageDraw.Draw(im)
    for x in range(-200, W + 200, 120):
        for y in range(-100, H + 100, 120): d.rectangle((x, y, x + 60, y + 60), outline=(26, 66, 80), width=2)
    glow(im, (-300, -300, 600, 600), (64, 182, 172), 80, 160).save(f"{R}/assets/med-fundos/11-petroleo-quadros.jpg", quality=92)
    im = grad((14, 40, 58), (8, 22, 34)); d = ImageDraw.Draw(im)
    for k in range(12):
        pts = [(x, 300 + k * 70 + 60 * math.sin(x / 180 + k)) for x in range(-20, W + 40, 20)]
        d.line(pts, fill=(30, 84, 96), width=2)
    im.save(f"{R}/assets/med-fundos/12-petroleo-pulso.jpg", quality=92)

lm = [
  {"bg": f"{R}/assets/spa-fundos/16-horizonte.jpg", "escurecer": 0.1, "logo": f"{R}/assets/logos/lisboa-massagem.png", "logo_w": 440, "logo_y": 130,
   "y": 520, "etiqueta": "PARA QUEM PROCURA", "titulo": "Precisas de uma massagem esta semana? Marca em 4 passos.", "tam": 80,
   "sub": "Sem intermediários. Falas direto com o terapeuta.", "arraste": True},
  {"bg": f"{R}/assets/spa-fundos/17-feixes.jpg", "escurecer": 0.2, "y": 320, "etiqueta": "COMO FUNCIONA",
   "titulo": "Do telemóvel à marcação.", "tam": 88, "numerado": True, "itens": [
     "Pesquisa por distrito, tipo de massagem ou nome.",
     "Escolhe: vê fotos, massagens e avaliações do perfil.",
     "Contacta o terapeuta direto no WhatsApp.",
     "Agenda: combinas dia, hora e local com ele."]},
  {"titulo": "Que massagem procuras?", "tam": 90, "y": 330, "itens": [
     "Relaxante", "Terapêutica", "Desportiva", "Descontraturante",
     "Drenagem linfática", "Reflexologia", "Massagem a casal"]},
  {"bg": f"{R}/assets/spa-fundos/18-gotas.jpg", "escurecer": 0.15, "y": 400, "etiqueta": "NA LISBOA MASSAGEM",
   "titulo": "Mais de 78 terapeutas, em mais de 14 cidades.", "tam": 86,
   "sub": "Contacto 100% direto, pelo WhatsApp."},
  {"titulo": "Pede a tua massagem", "tam": 96, "y": 460, "sub": "O link está na bio: lisboamassagem.pt",
   "botao": "Encontrar terapeuta", "nota": "És terapeuta? Anuncia-te grátis no mesmo link.\nEnvia este post a quem precisa de uma pausa."},
]

med = [
  {"bg": f"{R}/assets/med-fundos/10-petroleo-linhas.jpg", "escurecer": 0.0, "y": 420, "etiqueta": "COMO FUNCIONA",
   "titulo": "Encontre um profissional de saúde em quem pode confiar.", "tam": 86,
   "sub": "Em 4 passos, sem intermediários.", "arraste": True},
  {"titulo": "Do primeiro clique à consulta", "tam": 80, "y": 380, "numerado": True, "itens": [
     "Pesquise por distrito, categoria ou nome.",
     "Veja perfis, fotos, serviços e avaliações.",
     "Fale diretamente com o profissional por WhatsApp.",
     "Combine dia, hora e local com ele."]},
  {"bg": f"{R}/assets/med-fundos/11-petroleo-quadros.jpg", "escurecer": 0.05, "y": 340, "etiqueta": "VERIFICAÇÃO",
   "titulo": "O selo que não se compra.", "tam": 90, "itens": [
     "Cada perfil é conferido antes de ficar visível.",
     "O selo Credenciais verificadas só aparece depois de a credencial ser confirmada por documento.",
     "Nenhum plano pago concede esse selo."]},
  {"bg": f"{R}/assets/med-fundos/12-petroleo-pulso.jpg", "escurecer": 0.05, "y": 380, "etiqueta": "ESPECIALIDADES",
   "titulo": "Saúde e bem-estar no mesmo lugar.", "tam": 84,
   "sub": "Psicologia, nutrição, fisioterapia, medicina dentária, dermatologia, osteopatia, pilates, yoga e outras."},
  {"titulo": "Encontre o seu profissional", "tam": 92, "y": 440, "sub": "O link está na bio: medportugal.pt",
   "botao": "Pesquisar agora", "nota": "É profissional de saúde? Registe-se grátis, sem comissão.\nEnvie este post a quem procura um especialista."},
]

if __name__ == "__main__":
    fundos()
    render(lm, f"{R}/posts/2026-12-12/lisboamassagens-1", "LISBOAMASSAGEM.PT", LM)
    render(med, f"{R}/posts/2026-12-12/medportugal-1", "MEDPORTUGAL.PT", MED)
    print("ok")
