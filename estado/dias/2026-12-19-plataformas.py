"""Plataformas Lisboa Massagem + MedPortugal (19/12/2026), dentro da rotina do Plano 100k.
LM: lisboamassagem.pt relido hoje: "+103 terapeutas", "+17 cidades", plano gratuito sem cartão, sem comissões.
MED: medportugal.pt NÃO pôde ser relido (sem permissão no WebFetch, pesquisa sem resultado); sem números, só fatos de 12/12.
Temas: LM B (a primeira foto do perfil); MED B (confirmar a consulta na véspera). Fundos novos: spa 37 a 39, med 31 a 33."""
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
L1 = ("37-raios", "38-degraus", "39-petalas"); M1 = ("31-petroleo-raios", "32-petroleo-degraus", "33-petroleo-petalas")

def fundos():
    for pasta, ns, c1, c2, ac, li in [(S, L1, (50, 39, 29), (21, 16, 12), (201, 164, 134), (92, 72, 56)),
                                      (D, M1, (16, 50, 72), (9, 30, 46), (64, 182, 172), (36, 94, 108))]:
        im = glow(grad(c1, c2), (600, -500, 1600, 400), ac, 100, 190); d = ImageDraw.Draw(im)
        for k in range(15):
            a = math.radians(92 + k * 6.2); d.line((1080 + 190 * math.cos(a), 190 * math.sin(a), 1080 + (430 + 60 * (k % 2)) * math.cos(a), (430 + 60 * (k % 2)) * math.sin(a)), fill=li, width=2)
        im.save(f"{pasta}/{ns[0]}.jpg", quality=92)
        im = glow(grad(c2, c1), (-300, -400, 700, 500), ac, 85, 180); d = ImageDraw.Draw(im)
        for k in range(6):
            x, y = 640 + k * 76, 60 + k * 58; d.line((x, y, x + 76, y, x + 76, y + 58), fill=li, width=3)
            d.line((x + 60, y - 40, x + 136, y - 40, x + 136, y + 18), fill=li, width=1)
        im.save(f"{pasta}/{ns[1]}.jpg", quality=92)
        im = glow(grad(c1, c2), (300, 900, 1400, 1800), ac, 90, 190); d = ImageDraw.Draw(im)
        for k in range(8):
            a = math.pi / 4 * k; cx, cy = 900 + 80 * math.cos(a), 200 + 80 * math.sin(a); d.ellipse((cx - 80, cy - 80, cx + 80, cy + 80), outline=li, width=2)
        im.save(f"{pasta}/{ns[2]}.jpg", quality=92)

lm = [
  {"bg": f"{S}/{L1[0]}.jpg", "escurecer": 0.1, "logo": f"{R}/assets/logos/lisboa-massagem.png", "logo_w": 440, "logo_y": 130,
   "y": 520, "etiqueta": "PARA TERAPEUTAS", "titulo": "A tua primeira foto está a mandar clientes embora?", "tam": 98,
   "sub": "Vê o que trocar hoje, com o telemóvel.", "arraste": True},
  {"bg": f"{S}/{L1[1]}.jpg", "escurecer": 0.1, "y": 480, "etiqueta": "+103 TERAPEUTAS NO SITE",
   "titulo": "Antes de ler, o cliente olha.", "tam": 100,
   "sub": "Se a foto está escura ou desfocada, ele abre o perfil seguinte."},
  {"titulo": "Troca isto hoje", "tam": 92, "y": 320, "numerado": True, "itens": [
     "Luz: fotografa de dia, ao pé de uma janela.",
     "Rosto: olha para a câmara, sem óculos de sol.",
     "Fundo: arruma a sala e tira tudo o que distrai.",
     "Roupa: usa a que vestes para trabalhar."]},
  {"bg": f"{S}/{L1[2]}.jpg", "escurecer": 0.1, "y": 330, "etiqueta": "AS TRÊS FOTOS QUE FALTAM",
   "titulo": "O que mostrar\nno teu perfil", "tam": 84, "itens": [
     "Tu, de frente e com boa luz.",
     "A sala pronta, com a marquesa feita.",
     "Um pormenor do trabalho: as mãos, os óleos, as toalhas."]},
  {"titulo": "Anuncia-te grátis", "tam": 96, "y": 440, "sub": "Sem cartão e sem comissão. O link está na bio: lisboamassagem.pt",
   "botao": "Criar o meu perfil", "nota": "Procuras uma massagem? Pede a tua no mesmo link.\nEnvia este post a um colega terapeuta."},
]
med = [
  {"bg": f"{D}/{M1[0]}.jpg", "escurecer": 0.0, "y": 440, "etiqueta": "PARA PROFISSIONAIS DE SAÚDE",
   "titulo": "O paciente faltou. Alguém lhe lembrou a consulta?", "tam": 94,
   "sub": "Uma mensagem na véspera evita esquecimentos.", "arraste": True},
  {"bg": f"{D}/{M1[1]}.jpg", "escurecer": 0.0, "y": 440, "etiqueta": "A HORA QUE SE PERDE",
   "titulo": "Quem desmarca a tempo liberta a vaga para outro.", "tam": 92,
   "sub": "Quem se esquece deixa a cadeira vazia e o horário por ocupar."},
  {"titulo": "Como confirmar", "tam": 92, "y": 320, "numerado": True, "itens": [
     "Escreva na véspera, de manhã.",
     "Indique o dia, a hora e a morada.",
     "Peça uma resposta simples: sim ou não.",
     "Se não puder vir, proponha logo outro horário."]},
  {"bg": f"{D}/{M1[2]}.jpg", "escurecer": 0.0, "y": 400, "etiqueta": "COPIE ESTA MENSAGEM",
   "titulo": "Pronta a enviar", "tam": 84,
   "sub": "\"Bom dia, [nome]. Lembro a sua consulta de amanhã, às [hora], em [morada]. Consegue confirmar com sim ou não? Se precisar de mudar, digo-lhe já outro horário.\"",
   "nota": "Não inclua o motivo da consulta nem dados clínicos."},
  {"titulo": "Registe-se grátis", "tam": 96, "y": 440, "sub": "Receba contactos diretos por WhatsApp. O link está na bio: medportugal.pt",
   "botao": "Criar o meu perfil", "nota": "Procura um profissional de saúde? Está no mesmo link.\nEnvie este post a um colega."},
]
if __name__ == "__main__":
    fundos()
    a, b = f"{R}/posts/2026-12-19/lisboamassagens-1", f"{R}/posts/2026-12-19/medportugal-1"
    render(lm, a, "LISBOAMASSAGEM.PT", LM); render(med, b, "MEDPORTUGAL.PT", MED)
    sh = Image.new("RGB", (2050, 1020)); sh.paste(pr(a), (0, 0)); sh.paste(pr(b), (0, 510)); sh.save("/tmp/claude-0/plat.jpg")
