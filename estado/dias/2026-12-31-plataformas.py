"""Plataformas Lisboa Massagem + MedPortugal (31/12/2026), dentro da rotina do Plano 100k.
LM: lisboamassagem.pt lido hoje (WebFetch): +111 terapeutas, +19 cidades, +16 especialidades, 100% contacto direto; 4 passos;
registo gratuito sem cartão; plano gratuito já publica o perfil; planos pagos com banner, vídeo e destaque; sem comissões;
cada perfil é conferido antes de ficar visível; selos "Profissional Verificado" e "Elite".
MED: medportugal.pt/en lido hoje: cada perfil é revisto antes de ficar visível; o selo "Credenciais verificadas" só aparece depois
de um administrador documentar a verificação da credencial, nunca só por ter plano pago; sem taxas para clientes; contacto direto
por WhatsApp; registo grátis sem cartão e sem comissão. Números do site (+3 profissionais) não usados.
Temas: LM B (perfil pronto para 2027: lista de 5 pontos); MED C (verificação de perfis e credenciais). Fundos novos: spa 74 a 76, med 68 a 70."""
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
L1 = ("74-estrelas", "75-calendario", "76-selo"); M1 = ("68-petroleo-estrelas", "69-petroleo-calendario", "70-petroleo-selo")

def estrela(d, cx, cy, r, cor, w):
    d.line([(cx - r, cy), (cx + r, cy)], fill=cor, width=w); d.line([(cx, cy - r), (cx, cy + r)], fill=cor, width=w)
    q = int(r * 0.45); d.line([(cx - q, cy - q), (cx + q, cy + q)], fill=cor, width=max(1, w - 1)); d.line([(cx - q, cy + q), (cx + q, cy - q)], fill=cor, width=max(1, w - 1))

def fundos():
    for pasta, ns, c1, c2, ac, li in [(S, L1, (50, 39, 29), (21, 16, 12), (201, 164, 134), (92, 72, 56)),
                                      (D, M1, (16, 50, 72), (9, 30, 46), (64, 182, 172), (36, 94, 108))]:
        im = glow(grad(c1, c2), (500, -300, 1500, 700), ac, 95, 190); d = ImageDraw.Draw(im)
        for (cx, cy, r) in [(860, 1040, 34), (960, 1120, 20), (820, 1150, 14), (1000, 990, 12)]:
            estrela(d, cx, cy, r, li, 4)
        im.save(f"{pasta}/{ns[0]}.jpg", quality=92)
        im = glow(grad(c2, c1), (-300, 900, 700, 1900), ac, 85, 180); d = ImageDraw.Draw(im)
        d.rectangle((820, 1040, 1010, 1220), outline=li, width=4); d.line([(820, 1090), (1010, 1090)], fill=li, width=4)
        for k in range(3):
            d.line([(860 + k * 55, 1020), (860 + k * 55, 1060)], fill=li, width=4)
        im.save(f"{pasta}/{ns[1]}.jpg", quality=92)
        im = glow(grad(c1, c2), (300, 900, 1400, 1900), ac, 90, 190); d = ImageDraw.Draw(im)
        d.ellipse((850, 170, 1010, 330), outline=li, width=4); d.line([(895, 250), (920, 278), (968, 222)], fill=li, width=5)
        im.save(f"{pasta}/{ns[2]}.jpg", quality=92)

lm = [
  {"bg": f"{S}/{L1[0]}.jpg", "escurecer": 0.1, "logo": f"{R}/assets/logos/lisboa-massagem.png", "logo_w": 440, "logo_y": 130,
   "y": 500, "etiqueta": "PARA TERAPEUTAS", "titulo": "2027 começa amanhã. O teu perfil está pronto?", "tam": 84,
   "sub": "Cinco pontos para rever antes da primeira semana de janeiro.", "arraste": True},
  {"titulo": "Revê hoje", "tam": 90, "y": 300, "numerado": True, "itens": [
     "Uma foto tua, com boa luz e o rosto visível.",
     "Uma descrição curta: o que fazes e para quem.",
     "As categorias certas: relaxante, terapêutica, desportiva...",
     "A localização e se atendes ao domicílio.",
     "O WhatsApp com resposta rápida."]},
  {"bg": f"{S}/{L1[1]}.jpg", "escurecer": 0.1, "y": 380, "etiqueta": "JANEIRO",
   "titulo": "Quem procura em janeiro vê primeiro um perfil completo.", "tam": 80,
   "sub": "Cada perfil é conferido antes de ficar visível. Um perfil cuidado passa confiança antes da primeira mensagem."},
  {"bg": f"{S}/{L1[2]}.jpg", "escurecer": 0.1, "y": 440, "etiqueta": "SEM COMISSÃO",
   "titulo": "Registo grátis, sem cartão.", "tam": 90,
   "sub": "O plano gratuito já publica o teu perfil. Os planos pagos juntam banner, vídeo e destaque na pesquisa."},
  {"titulo": "Anuncia-te grátis", "tam": 96, "y": 420, "sub": "O link está na bio: lisboamassagem.pt",
   "botao": "Criar o meu perfil", "nota": "Procuras massagem? Pede a tua no mesmo link.\nEnvia este post a um terapeuta que quer começar 2027 com mais clientes."},
]
med = [
  {"bg": f"{D}/{M1[0]}.jpg", "escurecer": 0.0, "y": 420, "etiqueta": "COMO FUNCIONA",
   "titulo": "Como sabe que o profissional foi verificado?", "tam": 84,
   "sub": "O que a MedPortugal confirma antes de um perfil aparecer.", "arraste": True},
  {"titulo": "Antes de ficar visível", "tam": 80, "y": 320, "numerado": True, "itens": [
     "Cada perfil é revisto antes de ser publicado.",
     "O selo \"Credenciais verificadas\" só aparece depois de um administrador confirmar a credencial.",
     "O selo nunca é dado só por ter um plano pago."]},
  {"bg": f"{D}/{M1[1]}.jpg", "escurecer": 0.0, "y": 360, "etiqueta": "NO PERFIL, VEJA",
   "titulo": "Antes de escrever.", "tam": 90, "itens": [
     "O selo de credenciais.",
     "A especialidade e os serviços.",
     "As fotos e as avaliações."]},
  {"bg": f"{D}/{M1[2]}.jpg", "escurecer": 0.0, "y": 440, "etiqueta": "SEM TAXAS",
   "titulo": "Para quem procura, não há taxas.", "tam": 86,
   "sub": "Fala diretamente com o profissional pelo WhatsApp e combina tudo com ele."},
  {"titulo": "Encontre um profissional", "tam": 90, "y": 440, "sub": "O link está na bio",
   "botao": "Pesquisar agora", "nota": "É profissional de saúde? Registe-se grátis, sem cartão.\nEnvie este post a quem vai marcar consulta em janeiro."},
]
if __name__ == "__main__":
    fundos()
    a, b = f"{R}/posts/2026-12-31/lisboamassagens-1", f"{R}/posts/2026-12-31/medportugal-1"
    render(lm, a, "LISBOAMASSAGEM.PT", LM); render(med, b, "MEDPORTUGAL.PT", MED)
    sh = Image.new("RGB", (2050, 1020)); sh.paste(pr(a), (0, 0)); sh.paste(pr(b), (0, 510)); sh.save("/home/claude/plat.jpg")
