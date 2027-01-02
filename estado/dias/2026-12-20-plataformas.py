"""Plataformas Lisboa Massagem + MedPortugal (20/12/2026), dentro da rotina do Plano 100k.
Nenhum dos dois sites abriu hoje no WebFetch (sem permissão) nem na pesquisa: posts SEM números, só fatos estáveis já confirmados.
Temas: LM A (preparar-se para a massagem); MED A (pais e Natal: a última consulta). Fundos novos: spa 40 a 42, med 34 a 36."""
import importlib.util, math
from PIL import Image, ImageDraw
R = "/home/claude/carrosseis"
def mod(n, p):
    s = importlib.util.spec_from_file_location(n, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
m = mod("molde", f"{R}/estado/dias/2026-12-02-institucionais.py")
g = mod("g14", f"{R}/estado/dias/2026-12-14-plataformas.py")
pr = mod("g15", f"{R}/estado/dias/2026-12-15-plataformas.py").prancha
LM, MED, render, grad, glow = m.LM, m.MED, m.render, g.grad, g.glow
S, D = f"{R}/assets/spa-fundos", f"{R}/assets/med-fundos"
L1 = ("40-orbitas", "41-escamas", "42-triangulos"); M1 = ("34-petroleo-orbitas", "35-petroleo-escamas", "36-petroleo-triangulos")

def fundos():
    for pasta, ns, c1, c2, ac, li in [(S, L1, (50, 39, 29), (21, 16, 12), (201, 164, 134), (92, 72, 56)),
                                      (D, M1, (16, 50, 72), (9, 30, 46), (64, 182, 172), (36, 94, 108))]:
        im = glow(grad(c1, c2), (500, -400, 1500, 500), ac, 100, 190); d = ImageDraw.Draw(im)
        for k in range(5):
            r = 110 + k * 62; d.ellipse((960 - r, 130 - r, 960 + r, 130 + r), outline=li, width=2)
            a = math.radians(120 + k * 22); x, y = 960 + r * math.cos(a), 130 + r * math.sin(a); d.ellipse((x - 9, y - 9, x + 9, y + 9), fill=li)
        im.save(f"{pasta}/{ns[0]}.jpg", quality=92)
        im = glow(grad(c2, c1), (-300, -400, 700, 500), ac, 85, 180); d = ImageDraw.Draw(im)
        for l in range(5):
            for k in range(6 - l):
                x = 1080 - k * 92 - (46 if l % 2 else 0); y = l * 50 - 20; d.arc((x - 46, y - 46, x + 46, y + 46), 0, 180, fill=li, width=2)
        im.save(f"{pasta}/{ns[1]}.jpg", quality=92)
        im = glow(grad(c1, c2), (300, 900, 1400, 1800), ac, 90, 190); d = ImageDraw.Draw(im)
        for k in range(6):
            t = 130 + k * 55; d.line((1080 - t, 0, 1080, t), fill=li, width=2)
        im.save(f"{pasta}/{ns[2]}.jpg", quality=92)

lm = [
  {"bg": f"{S}/{L1[0]}.jpg", "escurecer": 0.1, "logo": f"{R}/assets/logos/lisboa-massagem.png", "logo_w": 440, "logo_y": 130,
   "y": 520, "etiqueta": "ANTES DA MASSAGEM", "titulo": "Chegas a correr e queres relaxar em cinco minutos?", "tam": 98,
   "sub": "Vê o que fazer antes de te deitares.", "arraste": True},
  {"bg": f"{S}/{L1[1]}.jpg", "escurecer": 0.1, "y": 460, "etiqueta": "A HORA É TUA",
   "titulo": "A sessão começa antes da marquesa.", "tam": 100,
   "sub": "Se entras atrasado e a responder a mensagens, perdes parte do tempo que pagaste."},
  {"titulo": "Antes de entrar", "tam": 92, "y": 320, "numerado": True, "itens": [
     "Chega dez minutos mais cedo.",
     "Põe o telemóvel em silêncio.",
     "Evita uma refeição pesada mesmo antes.",
     "Tira o relógio, os anéis e os colares."]},
  {"bg": f"{S}/{L1[2]}.jpg", "escurecer": 0.1, "y": 300, "etiqueta": "DIZ ISTO AO TERAPEUTA",
   "titulo": "O que ele precisa de saber", "tam": 84, "itens": [
     "Gravidez, lesões ou tratamentos.",
     "Alergias a óleos ou cremes.",
     "Zonas em que preferes não ser tocado.",
     "Se a pressão está forte ou fraca."],
   "nota": "Em caso de dúvida, fala primeiro com o teu médico."},
  {"titulo": "Pede a tua massagem", "tam": 96, "y": 440, "sub": "Escolhe o terapeuta e fala diretamente com ele. O link está na bio: lisboamassagem.pt",
   "botao": "Encontrar terapeuta", "nota": "És terapeuta? Anuncia-te grátis no mesmo link.\nEnvia este post a quem anda sempre a correr."},
]
med = [
  {"bg": f"{D}/{M1[0]}.jpg", "escurecer": 0.0, "y": 420, "etiqueta": "NATAL EM FAMÍLIA",
   "titulo": "Vai estar com os seus pais no Natal. Quando foi a última consulta deles?", "tam": 90,
   "sub": "Quatro perguntas para fazer com calma.", "arraste": True},
  {"bg": f"{D}/{M1[1]}.jpg", "escurecer": 0.0, "y": 440, "etiqueta": "O QUE NÃO SE DIZ AO TELEFONE",
   "titulo": "Ao telefone, está sempre tudo bem.", "tam": 100,
   "sub": "Ao vivo é mais fácil perguntar e ajudar a marcar."},
  {"titulo": "Pergunte sem pressa", "tam": 92, "y": 320, "numerado": True, "itens": [
     "Quando foi a última consulta, e com quem?",
     "Há alguma consulta ou exame por marcar?",
     "As receitas e os medicamentos estão organizados?",
     "Precisa de companhia para ir?"]},
  {"bg": f"{D}/{M1[2]}.jpg", "escurecer": 0.0, "y": 330, "etiqueta": "AJUDE NA PRÁTICA",
   "titulo": "Antes de voltar para casa", "tam": 84, "itens": [
     "Marquem juntos a consulta que falta.",
     "Escreva a data num sítio visível.",
     "Combine quem acompanha no dia."],
   "nota": "Emergência: 112. Aconselhamento: SNS 24, 808 24 24 24."},
  {"titulo": "Encontre um profissional", "tam": 96, "y": 420, "sub": "Pesquise por especialidade e fale diretamente com o profissional. O link está na bio: medportugal.pt",
   "botao": "Ver profissionais", "nota": "É profissional de saúde? Registe-se grátis no mesmo link.\nEnvie este post aos seus irmãos."},
]
if __name__ == "__main__":
    fundos()
    a, b = f"{R}/posts/2026-12-20/lisboamassagens-1", f"{R}/posts/2026-12-20/medportugal-1"
    render(lm, a, "LISBOAMASSAGEM.PT", LM); render(med, b, "MEDPORTUGAL.PT", MED)
    sh = Image.new("RGB", (2050, 1020)); sh.paste(pr(a), (0, 0)); sh.paste(pr(b), (0, 510)); sh.save("/tmp/claude-0/plat.jpg")
