"""Plataformas Lisboa Massagem + MedPortugal (16/12/2026), dentro da rotina do Plano 100k.
LM: lisboamassagem.pt por WebFetch (cópia guardada de 15/12 04:24): pesquisa por distrito/categoria/nome, perfis, avaliações, WhatsApp.
MED: medportugal.pt NÃO pôde ser relido (WebFetch sem permissão, pesquisa sem resultado); só fatos sem número confirmados em 12/12.
LM tema A (prenda de Natal). MED tema C (especialidades: quem procurar). Fundos novos: spa 28 a 30, med 22 a 24."""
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
    for pasta, ns, c1, c2, ac, li in [(S, ("28-fitas", "29-lua", "30-veu"), (48, 37, 28), (20, 15, 12), (201, 164, 134), (92, 72, 56)),
                                      (D, ("22-petroleo-fitas", "23-petroleo-lua", "24-petroleo-veu"), (17, 52, 74), (10, 32, 48), (64, 182, 172), (40, 100, 114))]:
        im = glow(grad(c1, c2), (300, -400, 1400, 600), ac, 95, 180); d = ImageDraw.Draw(im)
        for k in range(12): d.line([(W - 330 + k * 26 + 60 * math.sin(y / 210), y) for y in range(0, H + 10, 10)], fill=li, width=2)
        im.save(f"{pasta}/{ns[0]}.jpg", quality=92)
        im = glow(grad(c2, c1), (600, -200, 1300, 500), ac, 80, 120); d = ImageDraw.Draw(im)
        for k in range(8): d.ellipse((700 - k * 45, -120 - k * 45, 1200 + k * 45, 380 + k * 45), outline=li, width=2)
        im.save(f"{pasta}/{ns[1]}.jpg", quality=92)
        im = glow(grad(c1, c2), (-400, 800, 800, 1800), ac, 90, 190); d = ImageDraw.Draw(im)
        for k in range(16): d.line([(x, 60 + k * 14 + (40 + k * 5) * math.sin(x / 260 + k * .12)) for x in range(0, W + 10, 10)], fill=li, width=2)
        im.save(f"{pasta}/{ns[2]}.jpg", quality=92)

lm = [
  {"bg": f"{S}/28-fitas.jpg", "escurecer": 0.1, "logo": f"{R}/assets/logos/lisboa-massagem.png", "logo_w": 440, "logo_y": 130,
   "y": 520, "etiqueta": "PRENDA DE NATAL", "titulo": "Ainda sem prenda? Oferece descanso a quem não para.", "tam": 88,
   "sub": "Uma massagem não fica esquecida na gaveta.", "arraste": True},
  {"bg": f"{S}/29-lua.jpg", "escurecer": 0.1, "y": 400, "etiqueta": "PARA QUEM É?",
   "titulo": "Escolhe a pensar na pessoa.", "tam": 90, "itens": [
     "Anda sempre a correr? Massagem relaxante.",
     "Treina várias vezes por semana? Oferece uma massagem desportiva.",
     "Querem aproveitar juntos? Massagem a casal."]},
  {"titulo": "Trata da prenda em 4 passos", "tam": 82, "y": 320, "numerado": True, "itens": [
     "Pesquisa pelo distrito onde a pessoa vive.",
     "Vê os perfis, as fotos e as avaliações.",
     "Fala com a terapeuta no WhatsApp e diz que é uma prenda.",
     "Combina com ela o valor, o dia e o local da massagem."]},
  {"bg": f"{S}/30-veu.jpg", "escurecer": 0.1, "y": 420, "etiqueta": "COPIA E ENVIA",
   "titulo": "\"Olá! Quero oferecer uma massagem a uma pessoa especial.\"", "tam": 80,
   "sub": "\"Aceitas marcações para outra pessoa? Que dias tens livres em janeiro e qual é o valor?\""},
  {"titulo": "Encontra a tua terapeuta", "tam": 92, "y": 440, "sub": "O link está na bio: lisboamassagem.pt",
   "botao": "Pedir massagem agora", "nota": "És terapeuta? Anuncia-te grátis no mesmo link.\nEnvia este post a quem ainda não comprou a prenda."},
]
med = [
  {"bg": f"{D}/22-petroleo-fitas.jpg", "escurecer": 0.0, "y": 400, "etiqueta": "GUIA RÁPIDO",
   "titulo": "Não sabe que profissional de saúde procurar?", "tam": 88,
   "sub": "Guarde este guia para quando precisar.", "arraste": True},
  {"titulo": "Comece pelo que precisa", "tam": 84, "y": 320, "itens": [
     "Apoio emocional: psicologia.",
     "Alimentação e hábitos: nutrição.",
     "Movimento e reabilitação: fisioterapia.",
     "Dentes e gengivas: medicina dentária.",
     "Pele, cabelo e unhas: dermatologia."]},
  {"bg": f"{D}/23-petroleo-lua.jpg", "escurecer": 0.0, "y": 400, "etiqueta": "AINDA COM DÚVIDAS?",
   "titulo": "Pergunte antes de marcar.", "tam": 92,
   "sub": "Explique em duas linhas o que procura e pergunte se esse profissional é o indicado. O contacto é direto, por WhatsApp."},
  {"bg": f"{D}/24-petroleo-veu.jpg", "escurecer": 0.0, "y": 440, "etiqueta": "IMPORTANTE",
   "titulo": "Em caso de emergência, ligue 112.", "tam": 92,
   "sub": "Este guia não substitui uma avaliação clínica. Para aconselhamento de saúde, a linha SNS 24 é o 808 24 24 24."},
  {"titulo": "Encontre um profissional", "tam": 88, "y": 440, "sub": "Pesquise por distrito, categoria ou nome. O link está na bio: medportugal.pt",
   "botao": "Pesquisar agora", "nota": "É profissional de saúde? Registe-se grátis no mesmo link.\nEnvie este post a quem anda a adiar uma consulta."},
]
if __name__ == "__main__":
    fundos()
    a, b = f"{R}/posts/2026-12-16/lisboamassagens-1", f"{R}/posts/2026-12-16/medportugal-1"
    render(lm, a, "LISBOAMASSAGEM.PT", LM); render(med, b, "MEDPORTUGAL.PT", MED)
    sh = Image.new("RGB", (2050, 1020)); sh.paste(pr(a), (0, 0)); sh.paste(pr(b), (0, 510)); sh.save("/tmp/claude-0/plat.jpg")
