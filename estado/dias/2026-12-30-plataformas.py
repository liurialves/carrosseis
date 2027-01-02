"""Plataformas Lisboa Massagem + MedPortugal (30/12/2026), dentro da rotina do Plano 100k.
LM: lisboamassagem.pt lido hoje (WebFetch): +110 terapeutas, +17 cidades, +16 especialidades; pesquisa por distrito, categoria
ou nome; funcionalidade "Atendimento ao domicílio"; perfil com localização, categorias, fotos, massagens, avaliações e WhatsApp;
registo gratuito sem cartão; o profissional "recebe 100% do que combinar", "nunca cobra comissão".
MED: medportugal.pt/profissionais lido hoje: pesquisa por especialidade ou profissional, localidade e tipo de serviço; contacto
direto sem intermediários (WhatsApp); registo grátis. Números do site (+3 profissionais) não usados.
Temas: LM B (onde atendes: distrito, domicílio, zonas); MED A (o que perguntar na primeira mensagem). Fundos novos: spa 71 a 73, med 65 a 67."""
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
L1 = ("71-pinos", "72-curvas", "73-triangulos"); M1 = ("65-petroleo-pinos", "66-petroleo-curvas", "67-petroleo-triangulos")

def fundos():
    for pasta, ns, c1, c2, ac, li in [(S, L1, (50, 39, 29), (21, 16, 12), (201, 164, 134), (92, 72, 56)),
                                      (D, M1, (16, 50, 72), (9, 30, 46), (64, 182, 172), (36, 94, 108))]:
        im = glow(grad(c1, c2), (500, -300, 1500, 700), ac, 95, 190); d = ImageDraw.Draw(im)
        for k in range(3):
            cx = 820 + k * 90; d.ellipse((cx - 26, 960, cx + 26, 1012), outline=li, width=4); d.line([(cx, 1012), (cx, 1090)], fill=li, width=4)
        im.save(f"{pasta}/{ns[0]}.jpg", quality=92)
        im = glow(grad(c2, c1), (-300, 900, 700, 1900), ac, 85, 180); d = ImageDraw.Draw(im)
        for k in range(4):
            d.arc((700 + k * 40, 1050 + k * 40, 1180 - k * 40, 1530 - k * 40), 200, 340, fill=li, width=3)
        im.save(f"{pasta}/{ns[1]}.jpg", quality=92)
        im = glow(grad(c1, c2), (300, 900, 1400, 1900), ac, 90, 190); d = ImageDraw.Draw(im)
        for k in range(3):
            x = 840 + k * 70; d.line([(x, 250), (x + 30, 190), (x + 60, 250), (x, 250)], fill=li, width=3)
        im.save(f"{pasta}/{ns[2]}.jpg", quality=92)

lm = [
  {"bg": f"{S}/{L1[0]}.jpg", "escurecer": 0.1, "logo": f"{R}/assets/logos/lisboa-massagem.png", "logo_w": 440, "logo_y": 130,
   "y": 500, "etiqueta": "PARA TERAPEUTAS", "titulo": "O cliente procura por distrito. O teu perfil diz onde atendes?", "tam": 80,
   "sub": "Três ajustes para apareceres a quem está perto.", "arraste": True},
  {"titulo": "Onde atendes", "tam": 84, "y": 320, "numerado": True, "itens": [
     "Escolhe a localização certa: é por distrito que o cliente pesquisa.",
     "Atendes ao domicílio? Diz isso no perfil.",
     "Escreve as zonas onde vais, para o cliente não ter de perguntar."]},
  {"bg": f"{S}/{L1[1]}.jpg", "escurecer": 0.1, "y": 360, "etiqueta": "NO TEU PERFIL",
   "titulo": "O cliente decide antes de te escrever.", "tam": 84, "itens": [
     "Fotos tuas e do espaço.",
     "As massagens que fazes, com o nome certo.",
     "WhatsApp pronto a responder."]},
  {"bg": f"{S}/{L1[2]}.jpg", "escurecer": 0.1, "y": 440, "etiqueta": "SEM COMISSÃO",
   "titulo": "Recebes 100% do que combinares.", "tam": 90,
   "sub": "O registo é grátis e sem cartão. O cliente fala contigo diretamente pelo WhatsApp."},
  {"titulo": "Anuncia-te grátis", "tam": 96, "y": 420, "sub": "O link está na bio: lisboamassagem.pt",
   "botao": "Criar o meu perfil", "nota": "Procuras massagem? Pede a tua no mesmo link.\nEnvia este post a um terapeuta que atende ao domicílio."},
]
med = [
  {"bg": f"{D}/{M1[0]}.jpg", "escurecer": 0.0, "y": 420, "etiqueta": "PARA QUEM PROCURA",
   "titulo": "Vai marcar pelo WhatsApp? Pergunte isto antes.", "tam": 84,
   "sub": "Uma boa primeira mensagem poupa dias de espera.", "arraste": True},
  {"titulo": "Na primeira mensagem", "tam": 80, "y": 320, "numerado": True, "itens": [
     "Diga, numa frase, o motivo da consulta.",
     "Pergunte a disponibilidade desta semana.",
     "Pergunte o valor da consulta.",
     "Confirme o local de atendimento."]},
  {"bg": f"{D}/{M1[1]}.jpg", "escurecer": 0.0, "y": 360, "etiqueta": "ANTES DE ESCREVER",
   "titulo": "Escolha pelo perfil.", "tam": 90, "itens": [
     "A especialidade de que precisa.",
     "A localidade mais perto de si.",
     "O tipo de serviço."]},
  {"bg": f"{D}/{M1[2]}.jpg", "escurecer": 0.0, "y": 440, "etiqueta": "CONTACTO DIRETO",
   "titulo": "Sem intermediários.", "tam": 96,
   "sub": "Na MedPortugal fala diretamente com o profissional pelo WhatsApp."},
  {"titulo": "Encontre um profissional", "tam": 90, "y": 440, "sub": "O link está na bio: medportugal.pt",
   "botao": "Pesquisar agora", "nota": "É profissional de saúde? Registe-se grátis no mesmo link.\nEnvie este post a quem vai marcar consulta em janeiro."},
]
if __name__ == "__main__":
    fundos()
    a, b = f"{R}/posts/2026-12-30/lisboamassagens-1", f"{R}/posts/2026-12-30/medportugal-1"
    render(lm, a, "LISBOAMASSAGEM.PT", LM); render(med, b, "MEDPORTUGAL.PT", MED)
    sh = Image.new("RGB", (2050, 1020)); sh.paste(pr(a), (0, 0)); sh.paste(pr(b), (0, 510)); sh.save("/home/claude/plat.jpg")
