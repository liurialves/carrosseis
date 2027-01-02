"""Plataformas Lisboa Massagem + MedPortugal (23/12/2026), dentro da rotina do Plano 100k.
LM e MED: lisboamassagem.pt e medportugal.pt NÃO puderam ser relidos hoje (WebFetch sem permissão; pesquisa sem resultado).
Por isso, sem números: só fatos já confirmados nos sites (registo grátis, sem comissão, contacto direto pelo WhatsApp, categorias permitidas).
Temas: LM A (que massagem escolher entre o Natal e o Ano Novo, pelo que a pessoa sente); MED A (resolução de saúde de 2027 com data marcada).
Fundos novos: spa 49 a 51, med 43 a 45."""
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
L1 = ("49-ondas-finas", "50-quadrantes", "51-estrelas"); M1 = ("43-petroleo-ondas-finas", "44-petroleo-quadrantes", "45-petroleo-estrelas")

def fundos():
    for pasta, ns, c1, c2, ac, li in [(S, L1, (50, 39, 29), (21, 16, 12), (201, 164, 134), (92, 72, 56)),
                                      (D, M1, (16, 50, 72), (9, 30, 46), (64, 182, 172), (36, 94, 108))]:
        im = glow(grad(c1, c2), (500, -400, 1500, 500), ac, 95, 190); d = ImageDraw.Draw(im)
        for k in range(7):
            pts = [(x, 90 + k * 34 + 18 * math.sin(x / 60)) for x in range(620, 1060, 8)]
            d.line(pts, fill=li, width=3)
        im.save(f"{pasta}/{ns[0]}.jpg", quality=92)
        im = glow(grad(c2, c1), (-300, -300, 700, 600), ac, 85, 180); d = ImageDraw.Draw(im)
        for r in range(50, 330, 40):
            d.arc((1080 - r, -r, 1080 + r, r), 90, 180, fill=li, width=3)
        im.save(f"{pasta}/{ns[1]}.jpg", quality=92)
        im = glow(grad(c1, c2), (300, 900, 1400, 1800), ac, 90, 190); d = ImageDraw.Draw(im)
        for i in range(6):
            for k in range(4):
                x, y = 700 + i * 60 + (k % 2) * 30, 70 + k * 60
                d.line([(x - 9, y), (x + 9, y)], fill=li, width=3); d.line([(x, y - 9), (x, y + 9)], fill=li, width=3)
        im.save(f"{pasta}/{ns[2]}.jpg", quality=92)

lm = [
  {"bg": f"{S}/{L1[0]}.jpg", "escurecer": 0.1, "logo": f"{R}/assets/logos/lisboa-massagem.png", "logo_w": 440, "logo_y": 130,
   "y": 520, "etiqueta": "ÉPOCA DE FESTAS", "titulo": "Que massagem escolher entre o Natal e o Ano Novo?", "tam": 98,
   "sub": "Um guia rápido para não marcares à sorte.", "arraste": True},
  {"bg": f"{S}/{L1[1]}.jpg", "escurecer": 0.1, "y": 460, "etiqueta": "ANTES DE MARCAR",
   "titulo": "Começa pelo que sentes.", "tam": 100,
   "sub": "Viagens, mesa cheia e noites curtas. Diz ao terapeuta como te sentes e escolhem juntos."},
  {"titulo": "Um guia simples", "tam": 92, "y": 300, "itens": [
     "Muito stress? Relaxante.",
     "Ombros e pescoço presos? Descontraturante.",
     "Voltaste ao treino? Desportiva.",
     "Pernas cansadas? Drenagem linfática.",
     "Pés cansados? Reflexologia."]},
  {"bg": f"{S}/{L1[2]}.jpg", "escurecer": 0.1, "y": 400, "etiqueta": "PARA DOIS",
   "titulo": "Querem descansar juntos?", "tam": 92,
   "sub": "A massagem a casal é para partilhar o descanso. Falas com o terapeuta pelo WhatsApp e combinas tudo diretamente.",
   "nota": "Relaxante, terapêutica, desportiva, descontraturante,\ndrenagem linfática, reflexologia e a casal."},
  {"titulo": "Pede a tua massagem", "tam": 96, "y": 440, "sub": "Escolhe pelo que sentes e fala direto com o terapeuta. O link está na bio: lisboamassagem.pt",
   "botao": "Encontrar terapeuta", "nota": "És terapeuta? Anuncia-te grátis e sem comissão.\nEnvia este post a quem anda sem energia nestas festas."},
]
med = [
  {"bg": f"{D}/{M1[0]}.jpg", "escurecer": 0.0, "y": 420, "etiqueta": "RESOLUÇÕES DE 2027",
   "titulo": "A sua resolução de saúde precisa de uma data.", "tam": 96,
   "sub": "Sem consulta marcada, fica para fevereiro. Depois para março.", "arraste": True},
  {"bg": f"{D}/{M1[1]}.jpg", "escurecer": 0.0, "y": 440, "etiqueta": "O ERRO MAIS COMUM",
   "titulo": "Querer mudar tudo sozinho, de uma vez, em janeiro.", "tam": 88,
   "sub": "Antes de mudar a alimentação ou o treino, peça orientação a um profissional de saúde."},
  {"titulo": "3 passos para começar", "tam": 92, "y": 320, "numerado": True, "itens": [
     "Escolha uma área: alimentação, movimento ou bem-estar emocional.",
     "Procure o profissional dessa área na MedPortugal.",
     "Fale diretamente com ele e marque a primeira consulta."]},
  {"bg": f"{D}/{M1[2]}.jpg", "escurecer": 0.0, "y": 380, "etiqueta": "ESTA SEMANA",
   "titulo": "Uma mensagem vale mais do que uma lista.", "tam": 88,
   "sub": "Escreva hoje ao profissional e combine a data. A lista de resoluções pode esperar. A consulta não.",
   "nota": "A avaliação e o acompanhamento são feitos pelo profissional."},
  {"titulo": "Encontre um profissional", "tam": 92, "y": 440, "sub": "Contacto direto, sem intermediários. O link está na bio: medportugal.pt",
   "botao": "Encontrar profissional", "nota": "É profissional de saúde? Registe-se grátis.\nEnvie este post a quem prometeu cuidar-se em 2027."},
]
if __name__ == "__main__":
    fundos()
    a, b = f"{R}/posts/2026-12-23/lisboamassagens-1", f"{R}/posts/2026-12-23/medportugal-1"
    render(lm, a, "LISBOAMASSAGEM.PT", LM); render(med, b, "MEDPORTUGAL.PT", MED)
    sh = Image.new("RGB", (2050, 1020)); sh.paste(pr(a), (0, 0)); sh.paste(pr(b), (0, 510)); sh.save("/tmp/claude-0/plat.jpg")
