"""Plataformas Lisboa Massagem + MedPortugal (13/12/2026), dentro da rotina do Plano 100k (pedido do dono em 12/12).
Sites NÃO puderam ser relidos hoje (WebFetch sem permissão); só fatos sem número já confirmados em 12/12. LM: "Mais de 78 terapeutas", "+14 Cidades", 4 passos (pesquise, escolha, contacte, agende).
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
    random.seed(13)
    im = glow(grad((52, 40, 30), (24, 18, 14)), (400, -300, 1500, 700), (201, 164, 134), 110, 180)
    d = ImageDraw.Draw(im)
    for k in range(14): d.line((0, 200 + k * 85, W, 120 + k * 85), fill=(96, 74, 58), width=2)
    im.save(f"{R}/assets/spa-fundos/19-linhas-mornas.jpg", quality=92)
    im = grad((44, 33, 26), (22, 16, 12)); d = ImageDraw.Draw(im)
    for r in range(120, 1400, 110): d.ellipse((W // 2 - r, H // 2 - r, W // 2 + r, H // 2 + r), outline=(104, 80, 62), width=2)
    glow(im, (-200, 900, 600, 1700), (201, 164, 134), 80, 160).save(f"{R}/assets/spa-fundos/20-circulos.jpg", quality=92)
    im = grad((36, 28, 22), (58, 44, 34)); d = ImageDraw.Draw(im)
    for _ in range(40):
        x, y = random.randint(0, W), random.randint(0, H); d.line((x, y, x + 180, y - 60), fill=(112, 88, 70), width=2)
    im.filter(ImageFilter.GaussianBlur(0.8)).save(f"{R}/assets/spa-fundos/21-folhas.jpg", quality=92)
    im = glow(grad((10, 32, 50), (6, 20, 32)), (-400, -200, 600, 800), (64, 182, 172), 90, 170)
    d = ImageDraw.Draw(im)
    for x in range(0, W + 400, 60): d.line((x, 0, x - 400, H), fill=(20, 54, 70), width=1)
    im.save(f"{R}/assets/med-fundos/13-petroleo-chuva.jpg", quality=92)
    im = grad((12, 36, 54), (10, 28, 42)); d = ImageDraw.Draw(im)
    for x in range(40, W, 90):
        for y in range(40, H, 90): d.ellipse((x - 5, y - 5, x + 5, y + 5), fill=(30, 76, 90))
    glow(im, (500, 900, 1500, 1800), (64, 182, 172), 90, 170).save(f"{R}/assets/med-fundos/14-petroleo-malha.jpg", quality=92)
    im = grad((8, 24, 38), (14, 42, 60)); d = ImageDraw.Draw(im)
    for k in range(10): d.arc((-600 + k * 40, 200 + k * 30, 900 + k * 40, 1700 + k * 30), 280, 350, fill=(30, 84, 96), width=2)
    im.save(f"{R}/assets/med-fundos/15-petroleo-curvas.jpg", quality=92)

lm = [
  {"bg": f"{R}/assets/spa-fundos/19-linhas-mornas.jpg", "escurecer": 0.1, "logo": f"{R}/assets/logos/lisboa-massagem.png", "logo_w": 440, "logo_y": 130,
   "y": 520, "etiqueta": "PARA TERAPEUTAS", "titulo": "O cliente decide em segundos se te contacta.", "tam": 82,
   "sub": "O teu perfil está a ajudar ou a atrapalhar?", "arraste": True},
  {"bg": f"{R}/assets/spa-fundos/20-circulos.jpg", "escurecer": 0.2, "y": 340, "etiqueta": "COMO TE ENCONTRAM",
   "titulo": "Primeiro ele pesquisa. Depois escolhe.", "tam": 84, "itens": [
     "Pesquisa por distrito, tipo de massagem ou nome.",
     "Abre o perfil e olha fotos, massagens e avaliações.",
     "Se gostar, fala contigo direto no WhatsApp."]},
  {"titulo": "4 ajustes para receber mais contactos", "tam": 78, "y": 330, "numerado": True, "itens": [
     "Foto real, nítida e com boa luz.",
     "Cada massagem explicada numa frase simples.",
     "A tua zona bem indicada no perfil.",
     "Resposta rápida no WhatsApp."]},
  {"bg": f"{R}/assets/spa-fundos/21-folhas.jpg", "escurecer": 0.15, "y": 420, "etiqueta": "SEM COMISSÃO",
   "titulo": "O que o cliente te paga fica contigo.", "tam": 86,
   "sub": "Anunciar é grátis. O contacto é direto, sem intermediários."},
  {"titulo": "Anuncia-te grátis", "tam": 96, "y": 460, "sub": "O link está na bio: lisboamassagem.pt",
   "botao": "Criar o meu perfil", "nota": "Procuras massagem? Pede a tua no mesmo link.\nEnvia este post a um terapeuta que conheces."},
]

med = [
  {"bg": f"{R}/assets/med-fundos/13-petroleo-chuva.jpg", "escurecer": 0.0, "y": 420, "etiqueta": "PARA PROFISSIONAIS",
   "titulo": "Os seus próximos pacientes já procuram online.", "tam": 84,
   "sub": "A questão é se o encontram a si.", "arraste": True},
  {"titulo": "Como o paciente chega até si", "tam": 80, "y": 380, "numerado": True, "itens": [
     "Pesquisa por distrito, categoria ou nome.",
     "Vê o seu perfil: fotos, serviços e avaliações.",
     "Fala consigo diretamente por WhatsApp.",
     "Combina dia, hora e local consigo."]},
  {"bg": f"{R}/assets/med-fundos/14-petroleo-malha.jpg", "escurecer": 0.05, "y": 360, "etiqueta": "CONFIANÇA",
   "titulo": "Credibilidade que não se compra.", "tam": 88, "itens": [
     "O selo Credenciais verificadas só aparece depois da confirmação por documento.",
     "Nenhum plano pago concede esse selo.",
     "Quem procura sabe com quem está a falar."]},
  {"bg": f"{R}/assets/med-fundos/15-petroleo-curvas.jpg", "escurecer": 0.05, "y": 420, "etiqueta": "SEM COMISSÃO",
   "titulo": "O valor da consulta é seu.", "tam": 90,
   "sub": "Registo grátis. Contacto direto com o paciente, sem intermediários."},
  {"titulo": "Registe-se grátis", "tam": 96, "y": 440, "sub": "O link está na bio: medportugal.pt",
   "botao": "Criar o meu perfil", "nota": "Procura um profissional? Encontre-o no mesmo link.\nEnvie este post a um colega de profissão."},
]

if __name__ == "__main__":
    fundos()
    render(lm, f"{R}/posts/2026-12-13/lisboamassagens-1", "LISBOAMASSAGEM.PT", LM)
    render(med, f"{R}/posts/2026-12-13/medportugal-1", "MEDPORTUGAL.PT", MED)
    print("ok")
