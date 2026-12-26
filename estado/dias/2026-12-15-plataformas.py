"""Plataformas Lisboa Massagem + MedPortugal (15/12/2026), dentro da rotina do Plano 100k.
LM: lisboamassagem.pt relido hoje (WebFetch): "86+" terapeutas, 16 cidades, registo grátis sem cartão, sem comissão sobre o
atendimento, "Minha Área" com visualizações e cliques no WhatsApp.
MED: medportugal.pt NÃO pôde ser relido (WebFetch sem permissão, pesquisa sem resultado); só fatos sem número já confirmados em
12/12: pesquisa por distrito/categoria/nome, WhatsApp direto, selo só após confirmação documental e nunca por plano pago, registo grátis.
Tema B (profissionais) nas duas contas. Fundos novos: spa 25 a 27, med 19 a 21."""
import importlib.util, math
from PIL import Image, ImageDraw, ImageFilter
R = "/home/claude/carrosseis"
def mod(n, p):
    s = importlib.util.spec_from_file_location(n, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
m = mod("molde", f"{R}/estado/dias/2026-12-02-institucionais.py")
g = mod("ontem", f"{R}/estado/dias/2026-12-14-plataformas.py")
LM, MED, render, grad, glow = m.LM, m.MED, m.render, g.grad, g.glow
W, H = 1080, 1350
S, D = f"{R}/assets/spa-fundos", f"{R}/assets/med-fundos"

def fundos():
    def onda(im, cor, n, y0, passo, amp, per):
        d = ImageDraw.Draw(im)
        for k in range(n):
            d.line([(x, y0 + k * passo + amp * math.sin(x / per + k * .35)) for x in range(0, W + 10, 10)], fill=cor, width=2)
        return im
    onda(glow(grad((46, 35, 27), (20, 15, 12)), (400, -300, 1500, 700), (201, 164, 134), 95, 180), (92, 72, 56), 10, 820, 46, 34, 170).save(f"{S}/25-colinas.jpg", quality=92)
    im = glow(grad((34, 26, 20), (50, 38, 29)), (-400, 700, 700, 1700), (201, 164, 134), 95, 180); d = ImageDraw.Draw(im)
    for k in range(7): d.rounded_rectangle((600 + k * 45, 60 + k * 45, 1300 + k * 45, 700 + k * 45), 60, outline=(84, 66, 51), width=2)
    im.save(f"{S}/26-molduras.jpg", quality=92)
    im = glow(grad((28, 21, 16), (44, 34, 26)), (200, 900, 1300, 1800), (201, 164, 134), 90, 180); d = ImageDraw.Draw(im)
    for k in range(14): d.line((W - 60 * k, 0, W, 60 * k), fill=(82, 64, 50), width=2)
    im.save(f"{S}/27-canto.jpg", quality=92)
    onda(glow(grad((10, 32, 48), (6, 20, 32)), (-300, -300, 700, 600), (64, 182, 172), 85, 170), (24, 70, 84), 10, 860, 44, 30, 150).save(f"{D}/19-petroleo-colinas.jpg", quality=92)
    im = glow(grad((8, 26, 42), (13, 40, 58)), (500, 800, 1500, 1700), (64, 182, 172), 85, 170); d = ImageDraw.Draw(im)
    for k in range(7): d.rounded_rectangle((640 + k * 45, -60 + k * 45, 1340 + k * 45, 560 + k * 45), 60, outline=(24, 70, 84), width=2)
    im.save(f"{D}/20-petroleo-molduras.jpg", quality=92)
    im = glow(grad((12, 38, 56), (7, 22, 36)), (-400, 600, 600, 1600), (64, 182, 172), 85, 170); d = ImageDraw.Draw(im)
    for k in range(14): d.line((W - 60 * k, 0, W, 60 * k), fill=(26, 74, 88), width=2)
    im.save(f"{D}/21-petroleo-canto.jpg", quality=92)

lm = [
  {"bg": f"{S}/25-colinas.jpg", "escurecer": 0.1, "logo": f"{R}/assets/logos/lisboa-massagem.png", "logo_w": 440, "logo_y": 130,
   "y": 500, "etiqueta": "PARA TERAPEUTAS", "titulo": "Sabes quantas pessoas viram o teu perfil esta semana?", "tam": 82,
   "sub": "Se não sabes, estás a trabalhar às cegas.", "arraste": True},
  {"bg": f"{S}/26-molduras.jpg", "escurecer": 0.15, "y": 380, "etiqueta": "MINHA ÁREA",
   "titulo": "Dois números para acompanhar todas as semanas.", "tam": 86, "itens": [
     "Visualizações: quem abriu o teu perfil.",
     "Cliques no WhatsApp: quantas vezes quiseram falar contigo."]},
  {"titulo": "O que fazer com eles", "tam": 88, "y": 320, "numerado": True, "itens": [
     "Poucas visualizações? Confirma o distrito e as massagens que indicaste.",
     "Muitas visualizações e poucos cliques? Troca as fotos e melhora a descrição.",
     "Muitos cliques e poucas marcações? Responde depressa e propõe um horário."]},
  {"bg": f"{S}/27-canto.jpg", "escurecer": 0.1, "y": 420, "etiqueta": "SEM COMISSÃO",
   "titulo": "86+ terapeutas em 16 cidades já estão na Lisboa Massagem.", "tam": 80,
   "sub": "Registo grátis, sem cartão. A plataforma não cobra comissão sobre o atendimento."},
  {"titulo": "Anuncia-te grátis", "tam": 96, "y": 460, "sub": "O link está na bio: lisboamassagem.pt",
   "botao": "Criar o meu perfil", "nota": "Procuras uma massagem? Pede a tua no mesmo link.\nEnvia este post a um colega terapeuta."},
]
med = [
  {"bg": f"{D}/19-petroleo-colinas.jpg", "y": 400, "etiqueta": "PARA PROFISSIONAIS",
   "titulo": "O paciente tem quatro dúvidas antes de marcar.", "tam": 88,
   "sub": "O seu perfil responde a todas?", "arraste": True},
  {"titulo": "O que ele quer saber", "tam": 84, "y": 360, "numerado": True, "itens": [
     "Este profissional trata do que eu preciso?",
     "Atende perto de mim?",
     "Posso confiar nas credenciais?",
     "Como falo com ele?"]},
  {"bg": f"{D}/20-petroleo-molduras.jpg", "y": 340, "etiqueta": "NO SEU PERFIL",
   "titulo": "Responda antes que perguntem.", "tam": 86, "itens": [
     "Descreva os serviços com palavras que o paciente usa.",
     "Indique o distrito e o local onde atende.",
     "Escolha uma fotografia atual e profissional."]},
  {"bg": f"{D}/21-petroleo-canto.jpg", "y": 400, "etiqueta": "CONFIANÇA",
   "titulo": "Mostre que as suas credenciais foram confirmadas.", "tam": 80,
   "sub": "O selo Credenciais verificadas só aparece após confirmação documental. Nenhum plano pago dá direito a ele."},
  {"titulo": "Registe-se grátis", "tam": 96, "y": 440, "sub": "O link está na bio: medportugal.pt",
   "botao": "Criar o meu perfil", "nota": "Procura um profissional de saúde? Está no mesmo link.\nEnvie este post a um colega."},
]
def prancha(p):
    ns = ["CAPA.jpg"] + [f"fatia-{i}.jpg" for i in range(1, 5)]
    sh = Image.new("RGB", (5 * 410, 510), "white")
    for k, n in enumerate(ns): sh.paste(Image.open(f"{p}/{n}").resize((400, 500)), (5 + k * 410, 5))
    return sh
if __name__ == "__main__":
    fundos()
    a, b = f"{R}/posts/2026-12-15/lisboamassagens-1", f"{R}/posts/2026-12-15/medportugal-1"
    render(lm, a, "LISBOAMASSAGEM.PT", LM); render(med, b, "MEDPORTUGAL.PT", MED)
    sh = Image.new("RGB", (2050, 1020)); sh.paste(prancha(a), (0, 0)); sh.paste(prancha(b), (0, 510)); sh.save("/tmp/claude-0/plat.jpg")
