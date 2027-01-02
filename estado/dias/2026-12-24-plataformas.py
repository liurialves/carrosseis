"""Plataformas Lisboa Massagem + MedPortugal (24/12/2026), dentro da rotina do Plano 100k.
LM: lisboamassagem.pt relido hoje (via pesquisa): +112 terapeutas, +16 cidades, registo gratuito sem cartão, plano gratuito já publica o perfil, sem comissão.
MED: medportugal.pt não abriu hoje (pesquisa sem resultado): sem números, só fatos já confirmados (registo grátis, contacto direto).
Temas: LM B (responder depressa: mensagem pronta, horários e WhatsApp certo); MED B (fecho nas festas: mensagem de ausência e vagas de janeiro).
Fundos novos: spa 52 a 54, med 46 a 48."""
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
L1 = ("52-barras", "53-quadrados", "54-pontilhado"); M1 = ("46-petroleo-barras", "47-petroleo-quadrados", "48-petroleo-pontilhado")

def fundos():
    for pasta, ns, c1, c2, ac, li in [(S, L1, (50, 39, 29), (21, 16, 12), (201, 164, 134), (92, 72, 56)),
                                      (D, M1, (16, 50, 72), (9, 30, 46), (64, 182, 172), (36, 94, 108))]:
        im = glow(grad(c1, c2), (450, -350, 1450, 550), ac, 95, 190); d = ImageDraw.Draw(im)
        for k in range(9):
            x = 700 + k * 40; d.line([(x, 60), (x, 60 + 60 + (k % 3) * 60)], fill=li, width=4)
        im.save(f"{pasta}/{ns[0]}.jpg", quality=92)
        im = glow(grad(c2, c1), (-300, 900, 700, 1800), ac, 85, 180); d = ImageDraw.Draw(im)
        for r in range(40, 280, 48):
            d.rectangle((900 - r, 180 - r, 900 + r, 180 + r), outline=li, width=3)
        im.save(f"{pasta}/{ns[1]}.jpg", quality=92)
        im = glow(grad(c1, c2), (300, 900, 1400, 1800), ac, 90, 190); d = ImageDraw.Draw(im)
        for i in range(12):
            for k in range(6):
                x, y = 640 + i * 34, 50 + k * 34
                d.ellipse((x - 4, y - 4, x + 4, y + 4), fill=li)
        im.save(f"{pasta}/{ns[2]}.jpg", quality=92)

lm = [
  {"bg": f"{S}/{L1[0]}.jpg", "escurecer": 0.1, "logo": f"{R}/assets/logos/lisboa-massagem.png", "logo_w": 440, "logo_y": 130,
   "y": 520, "etiqueta": "PARA TERAPEUTAS", "titulo": "O cliente escreveu às 21h. Respondeste no dia seguinte?", "tam": 92,
   "sub": "Quem procura massagem fala com mais do que um terapeuta.", "arraste": True},
  {"bg": f"{S}/{L1[1]}.jpg", "escurecer": 0.1, "y": 460, "etiqueta": "A VERDADE",
   "titulo": "Muitas vezes, marca quem responde primeiro.", "tam": 96,
   "sub": "Não é o mais barato nem o mais perto. É quem respondeu enquanto ele ainda estava a decidir."},
  {"titulo": "3 coisas para responder depressa", "tam": 82, "y": 300, "numerado": True, "itens": [
     "Tem uma mensagem pronta: tipo de massagem, duração, zona e como marcar.",
     "Põe no perfil os dias e horários em que atendes.",
     "Confirma que o WhatsApp do perfil é o número que usas todos os dias."]},
  {"bg": f"{S}/{L1[2]}.jpg", "escurecer": 0.1, "y": 400, "etiqueta": "EXEMPLO",
   "titulo": "\"Olá! Tenho vaga amanhã às 18h. Preferes relaxante ou descontraturante?\"", "tam": 78,
   "sub": "Uma resposta com data e uma pergunta simples ajuda o cliente a decidir.",
   "nota": "Na Lisboa Massagem o cliente fala contigo diretamente, sem intermediários."},
  {"titulo": "Anuncia-te grátis", "tam": 96, "y": 420, "sub": "Já são +112 terapeutas em +16 cidades. Registo gratuito, sem cartão e sem comissão. O link está na bio: lisboamassagem.pt",
   "botao": "Criar o meu perfil", "nota": "Procuras massagem? Pede a tua no mesmo link.\nEnvia este post a um terapeuta que demora a responder."},
]
med = [
  {"bg": f"{D}/{M1[0]}.jpg", "escurecer": 0.0, "y": 420, "etiqueta": "PARA PROFISSIONAIS DE SAÚDE",
   "titulo": "Vai fechar nas festas? Diga-o antes que o paciente pergunte.", "tam": 90,
   "sub": "Uma mensagem sem resposta parece um consultório que já não atende.", "arraste": True},
  {"bg": f"{D}/{M1[1]}.jpg", "escurecer": 0.0, "y": 440, "etiqueta": "O QUE ACONTECE",
   "titulo": "O paciente escreve, espera e procura outro profissional.", "tam": 88,
   "sub": "Não por falta de confiança. Por falta de informação."},
  {"titulo": "3 passos antes de fechar", "tam": 92, "y": 320, "numerado": True, "itens": [
     "Ative uma mensagem de ausência com a data em que volta.",
     "Indique no perfil os dias de janeiro em que já tem vagas.",
     "No primeiro dia útil, responda a todas as mensagens das festas."]},
  {"bg": f"{D}/{M1[2]}.jpg", "escurecer": 0.0, "y": 380, "etiqueta": "EXEMPLO DE MENSAGEM",
   "titulo": "\"Olá! Estamos fechados até 2 de janeiro. Respondo a partir dessa data.\"", "tam": 80,
   "sub": "Acrescente sempre: urgência, ligue 112.",
   "nota": "Ajuste as datas ao seu horário real."},
  {"titulo": "Registe-se grátis", "tam": 96, "y": 440, "sub": "Os pacientes falam consigo diretamente, sem intermediários. O link está na bio: medportugal.pt",
   "botao": "Criar o meu perfil", "nota": "Procura um profissional? Encontre-o no mesmo link.\nEnvie este post a um colega que vai fechar nas festas."},
]
if __name__ == "__main__":
    fundos()
    a, b = f"{R}/posts/2026-12-24/lisboamassagens-1", f"{R}/posts/2026-12-24/medportugal-1"
    render(lm, a, "LISBOAMASSAGEM.PT", LM); render(med, b, "MEDPORTUGAL.PT", MED)
    sh = Image.new("RGB", (2050, 1020)); sh.paste(pr(a), (0, 0)); sh.paste(pr(b), (0, 510)); sh.save("/tmp/claude-0/plat.jpg")
