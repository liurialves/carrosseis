"""Plataformas Lisboa Massagem + MedPortugal (27/12/2026), dentro da rotina do Plano 100k.
LM: lisboamassagem.pt lido hoje (cópia de 26/12 04:27 UTC devolvida pelo WebFetch): +113 terapeutas, +17 cidades,
+16 especialidades, 100% contacto direto, pesquisa por distrito, categoria ou nome; registo gratuito sem cartão; sem comissão.
Categorias usadas: só as da lista permitida do PLAYBOOK (relaxante, terapêutica, desportiva, descontraturante, drenagem linfática,
reflexologia, a casal).
MED: medportugal.pt não abriu (pesquisa sem resultados): sem números; só registo grátis, pesquisa por especialidade e cidade
e contacto direto, como nos posts anteriores.
Temas: LM B (categorias do perfil: o cliente pesquisa por categoria); MED A (fora de casa nas festas: encontrar um profissional
na cidade onde está). Fundos novos: spa 62 a 64, med 56 a 58."""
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

def fundos():
    for pasta, ns, c1, c2, ac, li in [(S, L1, (50, 39, 29), (21, 16, 12), (201, 164, 134), (92, 72, 56)),
                                      (D, M1, (16, 50, 72), (9, 30, 46), (64, 182, 172), (36, 94, 108))]:
        im = glow(grad(c1, c2), (500, -300, 1500, 700), ac, 95, 190); d = ImageDraw.Draw(im)
        for k in range(4):
            x, y = 700 + k * 90, 1100 + (k % 2) * 30
            d.rounded_rectangle((x, y, x + 70, y + 40), radius=10, outline=li, width=4)
            d.ellipse((x + 8, y + 15, x + 18, y + 25), outline=li, width=3)
        im.save(f"{pasta}/{ns[0]}.jpg", quality=92)
        im = glow(grad(c2, c1), (-300, 900, 700, 1900), ac, 85, 180); d = ImageDraw.Draw(im)
        for k in range(5):
            x = 720 + k * 60
            d.line([(x, 90), (x + 40, 90), (x + 40, 250), (x, 250)], fill=li, width=3)
            d.line([(x + 40, 170), (x + 55, 170)], fill=li, width=3)
        im.save(f"{pasta}/{ns[1]}.jpg", quality=92)
        im = glow(grad(c1, c2), (300, 900, 1400, 1900), ac, 90, 190); d = ImageDraw.Draw(im)
        cx, cy = 880, 190
        for r in (40, 80, 120):
            d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=li, width=3)
        d.polygon([(cx, cy - 110), (cx + 18, cy), (cx, cy + 110), (cx - 18, cy)], outline=li)
        im.save(f"{pasta}/{ns[2]}.jpg", quality=92)

lm = [
  {"bg": f"{S}/{L1[0]}.jpg", "escurecer": 0.1, "logo": f"{R}/assets/logos/lisboa-massagem.png", "logo_w": 440, "logo_y": 130,
   "y": 520, "etiqueta": "PARA TERAPEUTAS", "titulo": "Fazes reflexologia. O teu perfil sabe disso?", "tam": 92,
   "sub": "O cliente pesquisa pela massagem que quer. Se não a marcaste, não apareces.", "arraste": True},
  {"titulo": "Como o cliente te encontra", "tam": 80, "y": 300, "numerado": True, "itens": [
     "Escolhe o distrito.",
     "Escolhe a categoria: relaxante, desportiva, drenagem linfática...",
     "Vê os perfis que aparecem.",
     "Fala contigo pelo WhatsApp."]},
  {"bg": f"{S}/{L1[1]}.jpg", "escurecer": 0.1, "y": 360, "etiqueta": "NO TEU PERFIL",
   "titulo": "Marca tudo o que fazes.", "tam": 92, "itens": [
     "Cada massagem marcada é mais uma pesquisa.",
     "Marca só o que fazes de verdade.",
     "Diz para quem é cada uma."]},
  {"bg": f"{S}/{L1[2]}.jpg", "escurecer": 0.1, "y": 440, "etiqueta": "ONDE ATENDES",
   "titulo": "O distrito também conta.", "tam": 96,
   "sub": "Indica onde atendes e se vais a casa do cliente. São +113 terapeutas em +17 cidades."},
  {"titulo": "Anuncia-te grátis", "tam": 96, "y": 420, "sub": "O link está na bio: lisboamassagem.pt",
   "botao": "Criar o meu perfil", "nota": "Sem cartão e sem comissão.\nEnvia a um terapeuta que faz mais do que mostra."},
]
med = [
  {"bg": f"{D}/{M1[0]}.jpg", "escurecer": 0.0, "y": 420, "etiqueta": "PARA QUEM PROCURA",
   "titulo": "Está fora de casa nas festas e precisa de um profissional de saúde?", "tam": 84,
   "sub": "Encontre um na cidade onde está agora.", "arraste": True},
  {"titulo": "Onde estiver", "tam": 84, "y": 340, "numerado": True, "itens": [
     "Escolha a especialidade.",
     "Pesquise pela cidade onde está agora.",
     "Leia o perfil do profissional.",
     "Fale diretamente com ele."]},
  {"bg": f"{D}/{M1[1]}.jpg", "escurecer": 0.0, "y": 340, "etiqueta": "AO CONTACTAR",
   "titulo": "Diga logo o essencial.", "tam": 86, "itens": [
     "O que procura.",
     "Que está de passagem e até quando.",
     "Os dias em que pode ir."]},
  {"bg": f"{D}/{M1[2]}.jpg", "escurecer": 0.0, "y": 420, "etiqueta": "IMPORTANTE",
   "titulo": "Urgência não espera por resposta.", "tam": 88,
   "sub": "Em caso de urgência, ligue 112.",
   "nota": "Na MedPortugal, o contacto é direto, sem intermediários."},
  {"titulo": "Encontre um profissional", "tam": 90, "y": 440, "sub": "O link está na bio: medportugal.pt",
   "botao": "Pesquisar agora", "nota": "É profissional de saúde? Registe-se grátis.\nEnvie este post a quem vai viajar nas festas."},
]
if __name__ == "__main__":
    fundos()
    a, b = f"{R}/posts/2026-12-27/lisboamassagens-1", f"{R}/posts/2026-12-27/medportugal-1"
    render(lm, a, "LISBOAMASSAGEM.PT", LM); render(med, b, "MEDPORTUGAL.PT", MED)
    sh = Image.new("RGB", (2050, 1020)); sh.paste(pr(a), (0, 0)); sh.paste(pr(b), (0, 510)); sh.save("/home/claude/plat.jpg")
