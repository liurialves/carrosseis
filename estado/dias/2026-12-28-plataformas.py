"""Plataformas Lisboa Massagem + MedPortugal (28/12/2026), dentro da rotina do Plano 100k.
LM: lisboamassagem.pt lido hoje com WebFetch: mais de 109 terapeutas (+109), +17 cidades, +16 especialidades; terapeutas verificados
(cada perfil conferido antes de ficar visível); contacto direto pelo WhatsApp; sem comissões; gratuito para o cliente; registo gratuito
sem cartão; filtros por distrito, categoria ou nome; atendimento ao domicílio mencionado.
Categorias usadas: só as da lista permitida (relaxante, descontraturante, drenagem linfática, reflexologia).
MED: medportugal.pt não abriu (WebFetch sem permissão e pesquisa sem resultados): sem números; só registo grátis, pesquisa por
especialidade e cidade e contacto direto, como nos posts anteriores.
Temas: LM A (massagem ao domicílio depois das festas: como pedir); MED B (a foto do perfil). Fundos novos: spa 65 a 67, med 59 a 61."""
import importlib.util
from PIL import ImageDraw, Image
R = "/home/claude/carrosseis"
def mod(n, p):
    s = importlib.util.spec_from_file_location(n, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
m = mod("molde", f"{R}/estado/dias/2026-12-02-institucionais.py")
g = mod("g14", f"{R}/estado/dias/2026-12-14-plataformas.py")
pr = mod("g15", f"{R}/estado/dias/2026-12-15-plataformas.py").prancha
LM, MED, render, grad, glow = m.LM, m.MED, m.render, g.grad, g.glow
S, D = f"{R}/assets/spa-fundos", f"{R}/assets/med-fundos"
L1 = ("62-etiquetas", "63-chaves", "64-bussola"); M1 = ("56-petroleo-etiquetas", "57-petroleo-chaves", "58-petroleo-bussola")

L1 = ("65-casa", "66-janela", "67-folhas"); M1 = ("59-petroleo-casa", "60-petroleo-janela", "61-petroleo-folhas")

def fundos():
    for pasta, ns, c1, c2, ac, li in [(S, L1, (50, 39, 29), (21, 16, 12), (201, 164, 134), (92, 72, 56)),
                                      (D, M1, (16, 50, 72), (9, 30, 46), (64, 182, 172), (36, 94, 108))]:
        im = glow(grad(c1, c2), (500, -300, 1500, 700), ac, 95, 190); d = ImageDraw.Draw(im)
        x, y = 820, 120
        d.polygon([(x, y + 90), (x + 110, y), (x + 220, y + 90)], outline=li)
        d.line([(x, y + 90), (x + 110, y), (x + 220, y + 90)], fill=li, width=4)
        d.rectangle((x + 25, y + 90, x + 195, y + 230), outline=li, width=4)
        d.rectangle((x + 90, y + 160, x + 130, y + 230), outline=li, width=3)
        im.save(f"{pasta}/{ns[0]}.jpg", quality=92)
        im = glow(grad(c2, c1), (-300, 900, 700, 1900), ac, 85, 180); d = ImageDraw.Draw(im)
        x, y = 800, 1050
        d.rectangle((x, y, x + 200, y + 220), outline=li, width=4)
        d.line([(x + 100, y), (x + 100, y + 220)], fill=li, width=3)
        d.line([(x, y + 110), (x + 200, y + 110)], fill=li, width=3)
        im.save(f"{pasta}/{ns[1]}.jpg", quality=92)
        im = glow(grad(c1, c2), (300, 900, 1400, 1900), ac, 90, 190); d = ImageDraw.Draw(im)
        for k in range(4):
            cx, cy = 820 + k * 55, 120 + k * 40
            d.ellipse((cx, cy, cx + 120, cy + 50), outline=li, width=3)
            d.line([(cx + 10, cy + 25), (cx + 110, cy + 25)], fill=li, width=2)
        im.save(f"{pasta}/{ns[2]}.jpg", quality=92)

lm = [
  {"bg": f"{S}/{L1[0]}.jpg", "escurecer": 0.1, "logo": f"{R}/assets/logos/lisboa-massagem.png", "logo_w": 440, "logo_y": 130,
   "y": 520, "etiqueta": "PARA QUEM PROCURA", "titulo": "Depois das festas, o corpo pede uma pausa.", "tam": 92,
   "sub": "E nem precisas de sair de casa para isso.", "arraste": True},
  {"titulo": "Como pedir ao domicílio", "tam": 80, "y": 300, "numerado": True, "itens": [
     "Escolhe o teu distrito.",
     "Escolhe a massagem: relaxante, descontraturante, drenagem linfática...",
     "Vê no perfil se o terapeuta vai a casa.",
     "Fala com ele pelo WhatsApp."]},
  {"bg": f"{S}/{L1[1]}.jpg", "escurecer": 0.1, "y": 360, "etiqueta": "NA MENSAGEM",
   "titulo": "Diz logo o essencial.", "tam": 92, "itens": [
     "A zona onde estás.",
     "O dia e a hora que preferes.",
     "A massagem que queres."]},
  {"bg": f"{S}/{L1[2]}.jpg", "escurecer": 0.1, "y": 440, "etiqueta": "EM CASA",
   "titulo": "Prepara um canto calmo.", "tam": 96,
   "sub": "Espaço livre, uma toalha e o telemóvel em silêncio. O resto fica com o terapeuta."},
  {"titulo": "Pede a tua massagem", "tam": 96, "y": 420, "sub": "O link está na bio: lisboamassagem.pt",
   "botao": "Encontrar terapeuta", "nota": "Mais de 109 terapeutas verificados.\nEnvia a quem passou as festas a correr."},
]
med = [
  {"bg": f"{D}/{M1[0]}.jpg", "escurecer": 0.0, "y": 420, "etiqueta": "PARA PROFISSIONAIS",
   "titulo": "Antes de o contactar, o paciente vê a sua foto.", "tam": 84,
   "sub": "O que ela diz sobre si?", "arraste": True},
  {"titulo": "Uma boa foto de perfil", "tam": 84, "y": 340, "numerado": True, "itens": [
     "Rosto visível, de frente.",
     "Luz natural, sem sombras fortes.",
     "Fundo simples e arrumado.",
     "Foto recente."]},
  {"bg": f"{D}/{M1[1]}.jpg", "escurecer": 0.0, "y": 340, "etiqueta": "EVITE",
   "titulo": "O que afasta o paciente.", "tam": 86, "itens": [
     "Logótipo no lugar do rosto.",
     "Foto cortada de um grupo.",
     "Óculos escuros ou imagem escura."]},
  {"bg": f"{D}/{M1[2]}.jpg", "escurecer": 0.0, "y": 420, "etiqueta": "NO PERFIL",
   "titulo": "Foto, especialidade e cidade.", "tam": 88,
   "sub": "É o que o paciente procura primeiro.",
   "nota": "Na MedPortugal, o contacto é direto, sem intermediários."},
  {"titulo": "Registe-se grátis", "tam": 96, "y": 440, "sub": "O link está na bio: medportugal.pt",
   "botao": "Criar o meu perfil", "nota": "Procura um profissional? Encontre-o no mesmo link.\nEnvie este post a um colega sem foto no perfil."},
]
if __name__ == "__main__":
    fundos()
    a, b = f"{R}/posts/2026-12-28/lisboamassagens-1", f"{R}/posts/2026-12-28/medportugal-1"
    render(lm, a, "LISBOAMASSAGEM.PT", LM); render(med, b, "MEDPORTUGAL.PT", MED)
    sh = Image.new("RGB", (2050, 1020)); sh.paste(pr(a), (0, 0)); sh.paste(pr(b), (0, 510)); sh.save("/home/claude/plat.jpg")
