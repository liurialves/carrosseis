"""Plataformas Lisboa Massagem + MedPortugal (22/12/2026), dentro da rotina do Plano 100k.
LM: lisboamassagem.pt relido hoje: "+116 Terapeutas", "+16 Cidades", "5★ em 22 avaliações", 4 passos, "cada perfil passa por
conferência antes de ficar visível na plataforma", selos "Profissional Verificado" e "Elite", registo grátis sem cartão, sem comissão.
MED: medportugal.pt NÃO pôde ser relido (8.º dia); sem números, só fatos de 12/12 (registo grátis, sem comissão, contacto direto).
Temas: LM C (conferência dos perfis e o que ver antes de marcar); MED B (preparar o perfil para janeiro na semana entre Natal e Ano Novo).
Fundos novos: spa 46 a 48, med 40 a 42."""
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
L1 = ("46-pontos", "47-diagonais", "48-arcos"); M1 = ("40-petroleo-pontos", "41-petroleo-diagonais", "42-petroleo-arcos")

def fundos():
    for pasta, ns, c1, c2, ac, li in [(S, L1, (50, 39, 29), (21, 16, 12), (201, 164, 134), (92, 72, 56)),
                                      (D, M1, (16, 50, 72), (9, 30, 46), (64, 182, 172), (36, 94, 108))]:
        im = glow(grad(c1, c2), (450, -450, 1450, 450), ac, 95, 190); d = ImageDraw.Draw(im)
        for i in range(8):
            for k in range(5):
                x, y = 680 + i * 52, 60 + k * 52; d.ellipse((x - 5, y - 5, x + 5, y + 5), fill=li)
        im.save(f"{pasta}/{ns[0]}.jpg", quality=92)
        im = glow(grad(c2, c1), (-350, -350, 650, 550), ac, 85, 180); d = ImageDraw.Draw(im)
        for k in range(9):
            x = 640 + k * 50; d.line([(x, 40), (x + 180, 300)], fill=li, width=3)
        im.save(f"{pasta}/{ns[1]}.jpg", quality=92)
        im = glow(grad(c1, c2), (350, 950, 1450, 1850), ac, 90, 190); d = ImageDraw.Draw(im)
        for r in range(60, 300, 45):
            d.arc((1000 - r, 120 - r, 1000 + r, 120 + r), 90, 270, fill=li, width=3)
        im.save(f"{pasta}/{ns[2]}.jpg", quality=92)

lm = [
  {"bg": f"{S}/{L1[0]}.jpg", "escurecer": 0.1, "logo": f"{R}/assets/logos/lisboa-massagem.png", "logo_w": 440, "logo_y": 130,
   "y": 520, "etiqueta": "ANTES DE MARCAR", "titulo": "Vais marcar com alguém que nunca viste?", "tam": 98,
   "sub": "Vê o que conferimos antes de um perfil aparecer.", "arraste": True},
  {"bg": f"{S}/{L1[1]}.jpg", "escurecer": 0.1, "y": 460, "etiqueta": "+116 TERAPEUTAS · +16 CIDADES",
   "titulo": "Nenhum perfil entra sem conferência.", "tam": 100,
   "sub": "Cada perfil passa por conferência antes de ficar visível na plataforma."},
  {"titulo": "O que ver no perfil", "tam": 92, "y": 320, "numerado": True, "itens": [
     "O selo Profissional Verificado.",
     "As fotos e a descrição do terapeuta.",
     "As avaliações de quem já foi.",
     "O tipo de massagem que faz."]},
  {"bg": f"{S}/{L1[2]}.jpg", "escurecer": 0.1, "y": 380, "etiqueta": "CONTACTO DIRETO",
   "titulo": "Falas com o terapeuta, sem intermediários.", "tam": 88,
   "sub": "Contactas pelo WhatsApp e combinas dia, hora e local diretamente com ele.",
   "nota": "Relaxante, terapêutica, desportiva, descontraturante,\ndrenagem linfática, reflexologia e a casal."},
  {"titulo": "Pede a tua massagem", "tam": 96, "y": 440, "sub": "Escolhe com calma e fala direto com o terapeuta. O link está na bio: lisboamassagem.pt",
   "botao": "Encontrar terapeuta", "nota": "És terapeuta? Anuncia-te grátis e sem comissão.\nEnvia este post a quem precisa de descansar."},
]
med = [
  {"bg": f"{D}/{M1[0]}.jpg", "escurecer": 0.0, "y": 420, "etiqueta": "PARA PROFISSIONAIS DE SAÚDE",
   "titulo": "Janeiro começa a ser marcado agora.", "tam": 100,
   "sub": "Use a semana mais calma do ano para preparar o seu perfil.", "arraste": True},
  {"bg": f"{D}/{M1[1]}.jpg", "escurecer": 0.0, "y": 440, "etiqueta": "ENTRE O NATAL E O ANO NOVO",
   "titulo": "Quem procura em janeiro vê o perfil que lá estiver.", "tam": 92,
   "sub": "Um perfil desatualizado faz o paciente passar ao seguinte."},
  {"titulo": "20 minutos, 4 tarefas", "tam": 92, "y": 320, "numerado": True, "itens": [
     "Confirme o número de WhatsApp.",
     "Atualize a foto: rosto visível e boa luz.",
     "Indique os horários e as localidades onde atende.",
     "Diga, em palavras simples, em que pode ajudar."]},
  {"bg": f"{D}/{M1[2]}.jpg", "escurecer": 0.0, "y": 360, "etiqueta": "ANTES DE FECHAR",
   "titulo": "Teste o seu próprio contacto", "tam": 88,
   "sub": "Peça a alguém que encontre o seu perfil e lhe envie uma mensagem. Se a pessoa hesitar em algum passo, o paciente também vai hesitar.",
   "nota": "Não prometa resultados nem curas no perfil."},
  {"titulo": "Registe-se grátis", "tam": 96, "y": 440, "sub": "Sem comissão. Contactos diretos por WhatsApp. O link está na bio: medportugal.pt",
   "botao": "Criar o meu perfil", "nota": "Procura um profissional de saúde? Está no mesmo link.\nEnvie este post a um colega."},
]
if __name__ == "__main__":
    fundos()
    a, b = f"{R}/posts/2026-12-22/lisboamassagens-1", f"{R}/posts/2026-12-22/medportugal-1"
    render(lm, a, "LISBOAMASSAGEM.PT", LM); render(med, b, "MEDPORTUGAL.PT", MED)
    sh = Image.new("RGB", (2050, 1020)); sh.paste(pr(a), (0, 0)); sh.paste(pr(b), (0, 510)); sh.save("/tmp/claude-0/plat.jpg")
