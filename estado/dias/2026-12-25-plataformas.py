"""Plataformas Lisboa Massagem + MedPortugal (25/12/2026), dentro da rotina do Plano 100k.
LM: lisboamassagem.pt relido hoje: +112 terapeutas, +16 cidades, registo gratuito sem cartão, plano Gratuito publica o perfil,
pagos com banner, vídeo e destaque na pesquisa, Elite com destaque máximo, prioridade na pesquisa e perfil completo, sem comissão.
MED: medportugal.pt não abriu hoje (pesquisa sem resultado): sem números; só registo grátis e contacto direto (já confirmados).
Temas: LM B (planos e destaque na pesquisa + completar o perfil); MED C (como encontrar um profissional depois das festas).
Fundos novos: spa 55 a 57, med 49 a 51."""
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
L1 = ("55-cruzes", "56-meias-luas", "57-escada"); M1 = ("49-petroleo-cruzes", "50-petroleo-meias-luas", "51-petroleo-escada")

def fundos():
    for pasta, ns, c1, c2, ac, li in [(S, L1, (50, 39, 29), (21, 16, 12), (201, 164, 134), (92, 72, 56)),
                                      (D, M1, (16, 50, 72), (9, 30, 46), (64, 182, 172), (36, 94, 108))]:
        im = glow(grad(c1, c2), (500, -300, 1500, 600), ac, 95, 190); d = ImageDraw.Draw(im)
        for i in range(5):
            for k in range(3):
                x, y = 720 + i * 70, 90 + k * 70
                d.line([(x - 14, y), (x + 14, y)], fill=li, width=4); d.line([(x, y - 14), (x, y + 14)], fill=li, width=4)
        im.save(f"{pasta}/{ns[0]}.jpg", quality=92)
        im = glow(grad(c2, c1), (-250, 950, 750, 1850), ac, 85, 180); d = ImageDraw.Draw(im)
        for k in range(5):
            cx = 700 + k * 75
            d.arc((cx - 30, 120, cx + 30, 180), 180, 360, fill=li, width=4)
        im.save(f"{pasta}/{ns[1]}.jpg", quality=92)
        im = glow(grad(c1, c2), (250, 950, 1350, 1850), ac, 90, 190); d = ImageDraw.Draw(im)
        x, y = 680, 300
        for k in range(7):
            d.line([(x, y), (x + 50, y)], fill=li, width=4); d.line([(x + 50, y), (x + 50, y - 34)], fill=li, width=4)
            x, y = x + 50, y - 34
        im.save(f"{pasta}/{ns[2]}.jpg", quality=92)

lm = [
  {"bg": f"{S}/{L1[0]}.jpg", "escurecer": 0.1, "logo": f"{R}/assets/logos/lisboa-massagem.png", "logo_w": 440, "logo_y": 130,
   "y": 520, "etiqueta": "PARA TERAPEUTAS", "titulo": "O cliente pesquisou. E tu apareceste onde?", "tam": 92,
   "sub": "Na pesquisa da Lisboa Massagem, há perfis que aparecem primeiro.", "arraste": True},
  {"bg": f"{S}/{L1[1]}.jpg", "escurecer": 0.1, "y": 360, "etiqueta": "O QUE MUDA",
   "titulo": "Três formas de estar na plataforma.", "tam": 88, "itens": [
     "Gratuito: o teu perfil fica publicado.",
     "Planos pagos: banner, vídeo e destaque na pesquisa.",
     "Elite: destaque máximo, prioridade na pesquisa e perfil completo."]},
  {"titulo": "Antes de mudar de plano", "tam": 80, "y": 300, "numerado": True, "itens": [
     "Completa o perfil: fotos, massagens que fazes e zona onde atendes.",
     "Diz numa frase para quem é a tua massagem.",
     "Pede aos clientes satisfeitos que deixem uma avaliação."]},
  {"bg": f"{S}/{L1[2]}.jpg", "escurecer": 0.1, "y": 440, "etiqueta": "SEM COMISSÃO",
   "titulo": "O que ganhas na massagem fica contigo.", "tam": 92,
   "sub": "A Lisboa Massagem não cobra comissão sobre o atendimento. O cliente fala contigo diretamente."},
  {"titulo": "Anuncia-te grátis", "tam": 96, "y": 420, "sub": "Já são +112 terapeutas em +16 cidades. Registo gratuito e sem cartão. O link está na bio: lisboamassagem.pt",
   "botao": "Criar o meu perfil", "nota": "Procuras massagem? Pede a tua no mesmo link.\nEnvia este post a um terapeuta que ainda não está na plataforma."},
]
med = [
  {"bg": f"{D}/{M1[0]}.jpg", "escurecer": 0.0, "y": 420, "etiqueta": "COMO FUNCIONA",
   "titulo": "As festas acabam. A consulta que adiou continua à espera.", "tam": 88,
   "sub": "Veja como encontrar um profissional sem intermediários.", "arraste": True},
  {"titulo": "Do primeiro clique à marcação", "tam": 84, "y": 340, "numerado": True, "itens": [
     "Pesquise pela especialidade e pela sua cidade.",
     "Leia o perfil: serviços, formação e forma de contacto.",
     "Fale diretamente com o profissional.",
     "Combine o dia e a hora com ele."]},
  {"bg": f"{D}/{M1[1]}.jpg", "escurecer": 0.0, "y": 360, "etiqueta": "ANTES DE CONTACTAR",
   "titulo": "Tenha três respostas prontas.", "tam": 90, "itens": [
     "O que procura ou o que sente.",
     "Desde quando.",
     "Em que dias está disponível."]},
  {"bg": f"{D}/{M1[2]}.jpg", "escurecer": 0.0, "y": 420, "etiqueta": "PARA PROFISSIONAIS",
   "titulo": "Ainda não está na MedPortugal?", "tam": 90,
   "sub": "O registo é gratuito e os pacientes falam consigo diretamente.",
   "nota": "Em caso de urgência, ligue 112."},
  {"titulo": "Encontre um profissional", "tam": 92, "y": 440, "sub": "O link está na bio: medportugal.pt",
   "botao": "Pesquisar agora", "nota": "É profissional de saúde? Registe-se grátis.\nEnvie este post a quem adiou uma consulta."},
]
if __name__ == "__main__":
    fundos()
    a, b = f"{R}/posts/2026-12-25/lisboamassagens-1", f"{R}/posts/2026-12-25/medportugal-1"
    render(lm, a, "LISBOAMASSAGEM.PT", LM); render(med, b, "MEDPORTUGAL.PT", MED)
    sh = Image.new("RGB", (2050, 1020)); sh.paste(pr(a), (0, 0)); sh.paste(pr(b), (0, 510)); sh.save("/tmp/claude-0/plat.jpg")
