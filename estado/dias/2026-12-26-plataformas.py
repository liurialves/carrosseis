"""Plataformas Lisboa Massagem + MedPortugal (26/12/2026), dentro da rotina do Plano 100k.
LM: lisboamassagem.pt relido hoje: +113 terapeutas, +17 cidades, +16 especialidades, 100% contacto direto, 4 passos
(pesquise por distrito/categoria/nome, escolha vendo perfis/fotos/avaliações, contacte por WhatsApp direto, agende dia/hora/local),
registo gratuito sem cartão, sem comissão. Categoria usada: massagem a casal (lista permitida do PLAYBOOK).
MED: medportugal.pt não abriu hoje (sem resultado na pesquisa e WebFetch sem permissão): sem números; só registo grátis e contacto direto.
Temas: LM A (massagem a casal para fechar o ano); MED B (mensagem de ausência e resposta a quem escreve fora de horas).
Fundos novos: spa 59 a 61, med 53 a 55."""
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
L1 = ("59-circulos-duplos", "60-grade", "61-gotas"); M1 = ("53-petroleo-circulos-duplos", "54-petroleo-grade", "55-petroleo-gotas")

def fundos():
    for pasta, ns, c1, c2, ac, li in [(S, L1, (50, 39, 29), (21, 16, 12), (201, 164, 134), (92, 72, 56)),
                                      (D, M1, (16, 50, 72), (9, 30, 46), (64, 182, 172), (36, 94, 108))]:
        im = glow(grad(c1, c2), (450, -350, 1450, 650), ac, 95, 190); d = ImageDraw.Draw(im)
        for k in range(4):
            cx = 760 + k * 85
            d.ellipse((cx - 38, 1110, cx + 38, 1186), outline=li, width=4)
            d.ellipse((cx - 20, 1128, cx + 20, 1168), outline=li, width=3)
        im.save(f"{pasta}/{ns[0]}.jpg", quality=92)
        im = glow(grad(c2, c1), (-300, 900, 700, 1900), ac, 85, 180); d = ImageDraw.Draw(im)
        for i in range(6):
            d.line([(700 + i * 60, 80), (700 + i * 60, 260)], fill=li, width=3)
        for k in range(4):
            d.line([(700, 80 + k * 60), (1000, 80 + k * 60)], fill=li, width=3)
        im.save(f"{pasta}/{ns[1]}.jpg", quality=92)
        im = glow(grad(c1, c2), (300, 900, 1400, 1900), ac, 90, 190); d = ImageDraw.Draw(im)
        for k in range(6):
            cx, cy = 720 + k * 60, 150 + (k % 2) * 40
            d.ellipse((cx - 16, cy, cx + 16, cy + 32), outline=li, width=4)
            d.polygon([(cx - 14, cy + 10), (cx, cy - 26), (cx + 14, cy + 10)], outline=li)
        im.save(f"{pasta}/{ns[2]}.jpg", quality=92)

lm = [
  {"bg": f"{S}/{L1[0]}.jpg", "escurecer": 0.1, "logo": f"{R}/assets/logos/lisboa-massagem.png", "logo_w": 440, "logo_y": 130,
   "y": 520, "etiqueta": "PARA QUEM PROCURA", "titulo": "Fecha o ano a dois.", "tam": 100,
   "sub": "Uma massagem a casal antes de 2027 começar. Vê como marcar em quatro passos.", "arraste": True},
  {"titulo": "Massagem a casal em 4 passos", "tam": 80, "y": 300, "numerado": True, "itens": [
     "Pesquisa pelo teu distrito e escolhe a categoria a casal.",
     "Vê os perfis, as fotos e as avaliações.",
     "Fala com o terapeuta diretamente pelo WhatsApp.",
     "Combina o dia, a hora e o local."]},
  {"bg": f"{S}/{L1[1]}.jpg", "escurecer": 0.1, "y": 360, "etiqueta": "ANTES DE ESCREVER",
   "titulo": "Diz logo o que querem.", "tam": 92, "itens": [
     "Que são duas pessoas.",
     "Se preferem relaxante ou descontraturante.",
     "Os dias em que estão livres."]},
  {"bg": f"{S}/{L1[2]}.jpg", "escurecer": 0.1, "y": 440, "etiqueta": "CONTACTO DIRETO",
   "titulo": "Sem intermediários.", "tam": 96,
   "sub": "Falas com o terapeuta e combinas tudo com ele. São +113 terapeutas em +17 cidades."},
  {"titulo": "Pede a tua massagem", "tam": 96, "y": 420, "sub": "O link está na bio: lisboamassagem.pt",
   "botao": "Encontrar terapeuta", "nota": "És terapeuta? Anuncia-te grátis e sem comissão.\nEnvia este post a quem vai fechar o ano contigo."},
]
med = [
  {"bg": f"{D}/{M1[0]}.jpg", "escurecer": 0.0, "y": 420, "etiqueta": "PARA PROFISSIONAIS",
   "titulo": "O paciente escreveu ao domingo. Respondeu na terça?", "tam": 88,
   "sub": "Três ajustes para quem escreve fora do horário.", "arraste": True},
  {"bg": f"{D}/{M1[1]}.jpg", "escurecer": 0.0, "y": 340, "etiqueta": "FORA DO HORÁRIO",
   "titulo": "Responda mesmo quando não está.", "tam": 86, "itens": [
     "Ative a mensagem de ausência no WhatsApp Business.",
     "Diga quando vai responder.",
     "Peça o que procura e em que cidade está."]},
  {"titulo": "Na manhã seguinte", "tam": 84, "y": 340, "numerado": True, "itens": [
     "Responda primeiro a quem pediu marcação.",
     "Proponha dois horários concretos.",
     "Confirme por escrito o dia e a hora."]},
  {"bg": f"{D}/{M1[2]}.jpg", "escurecer": 0.0, "y": 420, "etiqueta": "NA MENSAGEM AUTOMÁTICA",
   "titulo": "Nunca deixe a urgência sem resposta.", "tam": 88,
   "sub": "Escreva: em caso de urgência, ligue 112.",
   "nota": "Na MedPortugal, o paciente fala consigo diretamente."},
  {"titulo": "Registe-se grátis", "tam": 96, "y": 440, "sub": "O link está na bio: medportugal.pt",
   "botao": "Criar o meu perfil", "nota": "Procura um profissional? Encontre-o no mesmo link.\nEnvie este post a um colega que responde tarde."},
]
if __name__ == "__main__":
    fundos()
    a, b = f"{R}/posts/2026-12-26/lisboamassagens-1", f"{R}/posts/2026-12-26/medportugal-1"
    render(lm, a, "LISBOAMASSAGEM.PT", LM); render(med, b, "MEDPORTUGAL.PT", MED)
    sh = Image.new("RGB", (2050, 1020)); sh.paste(pr(a), (0, 0)); sh.paste(pr(b), (0, 510)); sh.save("/home/claude/plat.jpg")
