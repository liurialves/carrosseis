"""Plataformas Lisboa Massagem + MedPortugal (17/12/2026), dentro da rotina do Plano 100k.
LM: lisboamassagem.pt relido hoje (WebFetch): "+91 Terapeutas", "+16 Cidades", plano grátis sem cartão, sem comissão.
MED: medportugal.pt NÃO pôde ser relido (WebFetch sem permissão, pesquisa sem resultado); só fatos sem número confirmados em 12/12.
Tema B (profissionais) nas duas contas: LM a descrição do perfil; MED a primeira resposta a quem pergunta o preço.
Fundos novos: spa 31 a 33, med 25 a 27."""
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
    for pasta, ns, c1, c2, ac, li in [(S, ("31-leque", "32-losangos", "33-espiral"), (50, 39, 29), (21, 16, 12), (201, 164, 134), (92, 72, 56)),
                                      (D, ("25-petroleo-leque", "26-petroleo-losangos", "27-petroleo-espiral"), (16, 50, 72), (9, 30, 46), (64, 182, 172), (36, 94, 108))]:
        im = glow(grad(c1, c2), (500, -400, 1500, 500), ac, 95, 190); d = ImageDraw.Draw(im)
        for k in range(15): d.line((W, 0, W - 1000 * math.cos(k * .11), 1000 * math.sin(k * .11)), fill=li, width=2)
        im.save(f"{pasta}/{ns[0]}.jpg", quality=92)
        im = glow(grad(c2, c1), (-300, -400, 700, 500), ac, 85, 180); d = ImageDraw.Draw(im)
        for k in range(8):
            r = 90 + k * 55; cx, cy = 900, 180
            d.polygon([(cx, cy - r), (cx + r, cy), (cx, cy + r), (cx - r, cy)], outline=li)
        im.save(f"{pasta}/{ns[1]}.jpg", quality=92)
        im = glow(grad(c1, c2), (300, 900, 1400, 1800), ac, 90, 190); d = ImageDraw.Draw(im)
        d.line([(930 + t * 3.2 * math.cos(t * .16), 160 + t * 3.2 * math.sin(t * .16)) for t in range(0, 170)], fill=li, width=3, joint="curve")
        im.save(f"{pasta}/{ns[2]}.jpg", quality=92)

lm = [
  {"bg": f"{S}/31-leque.jpg", "escurecer": 0.1, "logo": f"{R}/assets/logos/lisboa-massagem.png", "logo_w": 440, "logo_y": 130,
   "y": 490, "etiqueta": "PARA TERAPEUTAS", "titulo": "\"Massagens de qualidade.\"\nÉ isto que diz o teu perfil?", "tam": 88,
   "sub": "Então dizes o mesmo que toda a gente.", "arraste": True},
  {"bg": f"{S}/32-losangos.jpg", "escurecer": 0.1, "y": 400, "etiqueta": "O QUE O CLIENTE PENSA",
   "titulo": "Ele lê e fica com três dúvidas.", "tam": 90, "itens": [
     "Que massagem fazes?",
     "É para alguém como eu?",
     "Onde é e como marco?"]},
  {"titulo": "Responde em três linhas", "tam": 86, "y": 320, "numerado": True, "itens": [
     "O que fazes: os tipos de massagem e a duração da sessão.",
     "Para quem: quem treina, quem passa o dia sentado, quem quer abrandar.",
     "Como se marca: a zona, os dias em que recebes e o WhatsApp."]},
  {"bg": f"{S}/33-espiral.jpg", "escurecer": 0.1, "y": 360, "etiqueta": "COPIA E ADAPTA",
   "titulo": "\"Massagem desportiva e relaxante em Almada. Sessões de uma hora.\"", "tam": 76,
   "sub": "\"Recebo quem treina e quem passa o dia ao computador. De terça a sábado. Escreve-me no WhatsApp e digo-te os horários livres.\""},
  {"titulo": "Anuncia-te grátis", "tam": 96, "y": 420, "sub": "Sem cartão e sem comissão.\nO link está na bio: lisboamassagem.pt",
   "botao": "Criar o meu perfil", "nota": "Procuras uma massagem? Pede a tua no mesmo link.\nEnvia este post a um colega terapeuta."},
]
med = [
  {"bg": f"{D}/25-petroleo-leque.jpg", "escurecer": 0.0, "y": 420, "etiqueta": "PARA PROFISSIONAIS",
   "titulo": "O paciente perguntou o preço.\nNão responda só o preço.", "tam": 82,
   "sub": "A primeira resposta pesa na decisão.", "arraste": True},
  {"bg": f"{D}/26-petroleo-losangos.jpg", "escurecer": 0.0, "y": 420, "etiqueta": "O QUE ACONTECE",
   "titulo": "Envia um número e a conversa acaba ali.", "tam": 90,
   "sub": "Ele fica sem saber o que está incluído, onde é a consulta e quando pode ir."},
  {"titulo": "Responda em três partes", "tam": 84, "y": 320, "numerado": True, "itens": [
     "Cumprimente e pergunte, em poucas palavras, o que a pessoa procura.",
     "Diga o valor e o que inclui: duração, local e tipo de consulta.",
     "Proponha dois horários concretos."]},
  {"bg": f"{D}/27-petroleo-espiral.jpg", "escurecer": 0.0, "y": 340, "etiqueta": "COPIE E ADAPTE",
   "titulo": "\"A consulta custa [valor], dura [tempo] e é em [local].\"", "tam": 80,
   "sub": "\"Tenho vaga na terça às 18h ou na quinta às 10h. Qual prefere?\"\nDeixe os detalhes clínicos para a consulta."},
  {"titulo": "Registe-se grátis", "tam": 96, "y": 440, "sub": "Os pacientes falam consigo por WhatsApp. O link está na bio: medportugal.pt",
   "botao": "Criar o meu perfil", "nota": "Procura um profissional de saúde? Está no mesmo link.\nEnvie este post a um colega."},
]
if __name__ == "__main__":
    fundos()
    a, b = f"{R}/posts/2026-12-17/lisboamassagens-1", f"{R}/posts/2026-12-17/medportugal-1"
    render(lm, a, "LISBOAMASSAGEM.PT", LM); render(med, b, "MEDPORTUGAL.PT", MED)
    sh = Image.new("RGB", (2050, 1020)); sh.paste(pr(a), (0, 0)); sh.paste(pr(b), (0, 510)); sh.save("/tmp/claude-0/plat.jpg")
