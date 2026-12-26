"""Rotina diária Lisboa Massagem + MedPortugal (06/12/2026).
Sites não puderam ser relidos hoje (WebFetch sem permissão a tempo, shell sem acesso aos sites): usados só fatos lidos em
02/12/2026 (ver 2026-12-02-institucionais.py), sem números (terapeutas, cidades, especialidades ficaram de fora).
Semana 30/11 a 06/12: faltava 1 post para profissionais no LM (3.º) e 2 no MED; hoje os dois são tema B.
@lisboamassagens: tema B, sem comissão e o caminho para teres o teu perfil (4 passos).
@medportugal.pt: tema B, checklist de um perfil que transmite confiança ao paciente.
Pexels sem chave: fundos desenhados novos (spa 13 a 15, med 07 a 09), gerados aqui."""
import importlib.util, math, os, random
from PIL import Image, ImageDraw, ImageFilter
R = "/home/claude/carrosseis"
spec = importlib.util.spec_from_file_location("molde", f"{R}/estado/dias/2026-12-02-institucionais.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
LM, MED, render = m.LM, m.MED, m.render
W, H = 1080, 1350


def grad(c1, c2):
    im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im)
    for y in range(H):
        t = y / H
        d.line((0, y, W, y), fill=tuple(int(c1[k] + (c2[k] - c1[k]) * t) for k in range(3)))
    return im


def fundos():
    os.makedirs(f"{R}/assets/spa-fundos", exist_ok=True); os.makedirs(f"{R}/assets/med-fundos", exist_ok=True)
    random.seed(6)
    # spa 13: seda (curvas suaves areia sobre café)
    im = grad((52, 38, 29), (24, 18, 14)); lay = Image.new("RGB", (W, H), (0, 0, 0)); d = ImageDraw.Draw(lay)
    for k in range(14):
        pts = [(x, 380 + k * 38 + 120 * math.sin(x / 210 + k * 0.35)) for x in range(-20, W + 40, 20)]
        d.line(pts, fill=(201, 164, 134), width=3)
    lay = lay.filter(ImageFilter.GaussianBlur(2))
    Image.blend(im, Image.composite(lay, im, lay.convert("L")), 0.35).save(f"{R}/assets/spa-fundos/13-seda.jpg", quality=92)
    # spa 14: meia-lua (círculo de luz areia no canto)
    im = grad((40, 30, 23), (22, 17, 13)); lay = Image.new("L", (W, H), 0); d = ImageDraw.Draw(lay)
    d.ellipse((560, -260, 1460, 640), fill=150); lay = lay.filter(ImageFilter.GaussianBlur(120))
    im.paste(Image.new("RGB", (W, H), (201, 164, 134)), (0, 0), lay)
    d2 = ImageDraw.Draw(im); d2.arc((610, -210, 1410, 590), 100, 250, fill=(220, 190, 160), width=2)
    im.save(f"{R}/assets/spa-fundos/14-meia-lua.jpg", quality=92)
    # spa 15: grão de areia (textura com pontos)
    im = grad((60, 45, 34), (30, 23, 18)); d = ImageDraw.Draw(im)
    for _ in range(9000):
        x, y = random.randint(0, W), random.randint(0, H); c = random.randint(70, 120)
        d.point((x, y), fill=(c + 40, c + 20, c))
    im = im.filter(ImageFilter.GaussianBlur(0.6)); im.save(f"{R}/assets/spa-fundos/15-grao.jpg", quality=92)
    # med 07: arcos concêntricos verde-água
    im = grad((12, 36, 54), (8, 24, 38)); d = ImageDraw.Draw(im)
    for r in range(120, 1400, 70):
        d.ellipse((-r + 80, H - r - 80, r + 80, H + r - 80), outline=(30, 80, 92), width=2)
    im.save(f"{R}/assets/med-fundos/07-petroleo-arcos.jpg", quality=92)
    # med 08: malha de pontos
    im = grad((14, 42, 60), (10, 28, 42)); d = ImageDraw.Draw(im)
    for x in range(30, W, 54):
        for y in range(30, H, 54):
            d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=(38, 92, 104))
    lay = Image.new("L", (W, H), 0); ImageDraw.Draw(lay).ellipse((-300, -300, 700, 600), fill=110)
    im.paste(Image.new("RGB", (W, H), (64, 182, 172)), (0, 0), lay.filter(ImageFilter.GaussianBlur(160)))
    im.save(f"{R}/assets/med-fundos/08-petroleo-pontos.jpg", quality=92)
    # med 09: faixas horizontais suaves
    im = grad((10, 30, 46), (16, 48, 66)); d = ImageDraw.Draw(im)
    for k, y in enumerate(range(140, H, 150)):
        d.rectangle((0, y, W, y + 2 + (k % 3)), fill=(20, 54, 70))
    im.filter(ImageFilter.GaussianBlur(1)).save(f"{R}/assets/med-fundos/09-petroleo-faixas.jpg", quality=92)


lm = [
  {"bg": f"{R}/assets/spa-fundos/14-meia-lua.jpg", "escurecer": 0.1, "logo": f"{R}/assets/logos/lisboa-massagem.png", "logo_w": 440, "logo_y": 130,
   "y": 520, "etiqueta": "PARA TERAPEUTAS", "titulo": "Quanto do que cobras fica mesmo contigo?", "tam": 96,
   "sub": "Na Lisboa Massagem, fica tudo.", "arraste": True},
  {"bg": f"{R}/assets/spa-fundos/13-seda.jpg", "escurecer": 0.25, "y": 300, "etiqueta": "A CONTA QUE NINGUÉM FAZ",
   "titulo": "Fazes a massagem. Outro fica com parte.", "tam": 84, "itens": [
     "Espaço de outro: pagas percentagem ou renda.",
     "Agenda de outro: atendes quando te mandam.",
     "Cliente de outro: se sais, ele fica lá."]},
  {"titulo": "Sem comissão", "tam": 100, "y": 400, "sub": "O que combinas com o cliente é 100% teu.", "itens": [
     "O cliente fala contigo direto no WhatsApp.",
     "Tu combinas o dia, a hora, o local e o valor.",
     "O contacto fica teu para as próximas marcações."]},
  {"bg": f"{R}/assets/spa-fundos/15-grao.jpg", "escurecer": 0.2, "y": 300, "etiqueta": "COMO COMEÇAR",
   "titulo": "4 passos. Sem cartão.", "tam": 92, "numerado": True, "itens": [
     "Regista-te grátis, sem cartão de crédito.",
     "Preenche o perfil: fotos reais, massagens, distrito e WhatsApp.",
     "O plano grátis já publica o teu perfil.",
     "Queres aparecer primeiro? O Elite dá prioridade na pesquisa."]},
  {"titulo": "Anuncia-te grátis", "tam": 100, "y": 460, "sub": "O link está na bio: lisboamassagem.pt",
   "botao": "Criar o meu perfil", "nota": "Procuras massagem? Pede a tua no mesmo link.\nEnvia este post a um terapeuta que ainda paga comissão."},
]

med = [
  {"bg": f"{R}/assets/med-fundos/08-petroleo-pontos.jpg", "escurecer": 0.0, "y": 420, "etiqueta": "PARA PROFISSIONAIS",
   "titulo": "O seu perfil transmite confiança a quem o encontra?", "tam": 88,
   "sub": "O paciente decide em poucos segundos.", "arraste": True},
  {"titulo": "O que o paciente procura", "tam": 84, "y": 420, "numerado": True, "itens": [
     "A especialidade clara, logo no início.",
     "O selo de credencial verificada.",
     "Os serviços que faz e o distrito onde atende."]},
  {"bg": f"{R}/assets/med-fundos/07-petroleo-arcos.jpg", "escurecer": 0.05, "y": 340, "etiqueta": "O QUE O FAZ CONTACTAR",
   "titulo": "Um perfil completo responde antes de perguntarem.", "tam": 78, "itens": [
     "Fotos reais suas e do espaço.",
     "Uma apresentação curta: para quem é o seu trabalho.",
     "WhatsApp ativo. O contacto chega diretamente a si.",
     "Avaliações de quem já foi atendido."]},
  {"bg": f"{R}/assets/med-fundos/09-petroleo-faixas.jpg", "escurecer": 0.05, "y": 380, "etiqueta": "NA MEDPORTUGAL",
   "titulo": "Registar-se não custa nada.", "tam": 88, "itens": [
     "Registo grátis, sem cartão.",
     "Sem comissão nas consultas.",
     "Plano Elite com prioridade na pesquisa."]},
  {"titulo": "Registe-se grátis", "tam": 100, "y": 440, "sub": "O link está na bio: medportugal.pt",
   "botao": "Criar o meu perfil", "nota": "Procura um profissional? Encontre-o no mesmo link.\nEnvie este post a um colega de profissão."},
]

if __name__ == "__main__":
    fundos()
    render(lm, f"{R}/posts/2026-12-06/lisboamassagens-1", "LISBOAMASSAGEM.PT", LM)
    render(med, f"{R}/posts/2026-12-06/medportugal-1", "MEDPORTUGAL.PT", MED)
    print("ok")
