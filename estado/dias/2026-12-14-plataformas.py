"""Plataformas Lisboa Massagem + MedPortugal (14/12/2026), dentro da rotina do Plano 100k.
LM: fatos de lisboamassagem.pt (cópia de 13/12 12:29 UTC devolvida pelo WebFetch hoje): "Mais de 80 terapeutas", "+16 Cidades",
4 passos (pesquise, escolha, contacte, agende), contacto direto por WhatsApp, "nunca cobra comissão".
MED: medportugal.pt NÃO pôde ser relido hoje (WebFetch sem permissão e sem resultado de pesquisa); só fatos sem número já
confirmados em 12/12 e 13/12: pesquisa por distrito/categoria/nome, contacto direto por WhatsApp, selo "Credenciais verificadas"
só após confirmação documental e nunca por plano pago, registo grátis.
@lisboamassagens: tema A (quem procura): primeira marcação, o que perguntar no WhatsApp. @medportugal.pt: tema A (quem procura):
escolher com critério. Fundos novos (spa 22 a 24, med 16 a 18): todos os anteriores foram usados nos últimos 14 dias."""
import importlib.util, os, random
from PIL import Image, ImageDraw, ImageFilter
R = "/home/claude/carrosseis"
spec = importlib.util.spec_from_file_location("molde", f"{R}/estado/dias/2026-12-02-institucionais.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
LM, MED, render = m.LM, m.MED, m.render
W, H = 1080, 1350

def grad(c1, c2):
    im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im)
    for y in range(H):
        t = y / H; d.line((0, y, W, y), fill=tuple(int(c1[k] + (c2[k] - c1[k]) * t) for k in range(3)))
    return im

def glow(im, box, cor, a, blur):
    lay = Image.new("L", (W, H), 0); ImageDraw.Draw(lay).ellipse(box, fill=a)
    im.paste(Image.new("RGB", (W, H), cor), (0, 0), lay.filter(ImageFilter.GaussianBlur(blur))); return im

def fundos():
    random.seed(14)
    im = glow(grad((48, 37, 28), (22, 17, 13)), (-300, 200, 700, 1200), (201, 164, 134), 100, 190)
    d = ImageDraw.Draw(im)
    for k in range(9): d.arc((200 - k * 60, -400 - k * 60, 1400 + k * 60, 900 + k * 60), 100, 200, fill=(98, 76, 60), width=2)
    im.save(f"{R}/assets/spa-fundos/22-ondas-largas.jpg", quality=92)
    im = grad((40, 31, 24), (20, 15, 11)); d = ImageDraw.Draw(im)
    for _ in range(90):
        x, y, r = random.randint(0, W), random.randint(0, H), random.randint(2, 6); d.ellipse((x - r, y - r, x + r, y + r), fill=(120, 94, 74))
    glow(im, (500, 800, 1500, 1800), (201, 164, 134), 90, 170).filter(ImageFilter.GaussianBlur(1)).save(f"{R}/assets/spa-fundos/23-areia-fina.jpg", quality=92)
    im = grad((30, 23, 18), (56, 43, 33)); d = ImageDraw.Draw(im)
    for y in range(60, H, 70): d.line((80, y, W - 80, y + 20), fill=(90, 70, 55), width=1)
    glow(im, (300, -300, 1300, 500), (201, 164, 134), 80, 160).save(f"{R}/assets/spa-fundos/24-pautas.jpg", quality=92)
    im = glow(grad((12, 34, 52), (6, 18, 30)), (500, -300, 1500, 700), (64, 182, 172), 80, 170)
    d = ImageDraw.Draw(im)
    for k in range(12): d.line((0, 300 + k * 70, W, 500 + k * 70), fill=(22, 58, 74), width=2)
    im.save(f"{R}/assets/med-fundos/16-petroleo-feixes.jpg", quality=92)
    im = grad((10, 30, 46), (12, 38, 56)); d = ImageDraw.Draw(im)
    for x in range(0, W, 120): d.rectangle((x + 20, 0, x + 24, H), fill=(24, 62, 78))
    glow(im, (-300, 800, 700, 1800), (64, 182, 172), 90, 170).save(f"{R}/assets/med-fundos/17-petroleo-colunas.jpg", quality=92)
    im = grad((8, 22, 36), (14, 40, 58)); d = ImageDraw.Draw(im)
    for r in range(100, 1300, 90): d.arc((W - r, -r, W + r, r), 90, 180, fill=(28, 80, 92), width=2)
    im.save(f"{R}/assets/med-fundos/18-petroleo-radar.jpg", quality=92)

lm = [
  {"bg": f"{R}/assets/spa-fundos/22-ondas-largas.jpg", "escurecer": 0.1, "logo": f"{R}/assets/logos/lisboa-massagem.png", "logo_w": 440, "logo_y": 130,
   "y": 520, "etiqueta": "PRIMEIRA MASSAGEM", "titulo": "Antes de marcar, pergunta isto.", "tam": 86,
   "sub": "Três perguntas que evitam surpresas no dia.", "arraste": True},
  {"bg": f"{R}/assets/spa-fundos/23-areia-fina.jpg", "escurecer": 0.2, "y": 340, "etiqueta": "PASSO 1",
   "titulo": "Vê o perfil com calma.", "tam": 86, "itens": [
     "Fotos, massagens e avaliações.",
     "Relaxante, terapêutica, desportiva, descontraturante, drenagem linfática, reflexologia ou a casal.",
     "Escolhe quem faz o tipo que procuras."]},
  {"titulo": "No WhatsApp, pergunta:", "tam": 80, "y": 330, "numerado": True, "itens": [
     "Que massagem me recomendas?",
     "Quanto tempo dura e qual é o valor?",
     "Onde é o atendimento e quando tens vaga?"]},
  {"bg": f"{R}/assets/spa-fundos/24-pautas.jpg", "escurecer": 0.15, "y": 420, "etiqueta": "CONTACTO DIRETO",
   "titulo": "Falas com a terapeuta. Sem intermediários.", "tam": 82,
   "sub": "Mais de 80 terapeutas em +16 cidades. Combinas dia, hora e local diretamente."},
  {"titulo": "Pede a tua massagem", "tam": 92, "y": 460, "sub": "O link está na bio: lisboamassagem.pt",
   "botao": "Pedir massagem agora", "nota": "És terapeuta? Anuncia-te grátis no mesmo link.\nEnvia este post a quem precisa de uma massagem."},
]

med = [
  {"bg": f"{R}/assets/med-fundos/16-petroleo-feixes.jpg", "escurecer": 0.0, "y": 420, "etiqueta": "PARA QUEM PROCURA",
   "titulo": "Escolher um profissional de saúde não pode ser um palpite.", "tam": 78,
   "sub": "Três critérios antes de marcar.", "arraste": True},
  {"titulo": "1. Pesquise com critério", "tam": 80, "y": 380, "itens": [
     "Filtre pelo seu distrito.",
     "Escolha a categoria que procura.",
     "Tem uma recomendação? Pesquise o nome."]},
  {"bg": f"{R}/assets/med-fundos/17-petroleo-colunas.jpg", "escurecer": 0.05, "y": 380, "etiqueta": "2. CONFIRME",
   "titulo": "Procure o selo Credenciais verificadas.", "tam": 82, "itens": [
     "Só aparece após confirmação documental.",
     "Nenhum plano pago concede esse selo."]},
  {"bg": f"{R}/assets/med-fundos/18-petroleo-radar.jpg", "escurecer": 0.05, "y": 400, "etiqueta": "3. FALE ANTES",
   "titulo": "Esclareça as suas dúvidas antes da marcação.", "tam": 80,
   "sub": "Contacto direto por WhatsApp: serviço, horários e local combinados consigo."},
  {"titulo": "Encontre um profissional", "tam": 88, "y": 440, "sub": "O link está na bio: medportugal.pt",
   "botao": "Pesquisar agora", "nota": "É profissional de saúde? Registe-se grátis no mesmo link.\nEnvie este post a quem está à procura."},
]

if __name__ == "__main__":
    fundos()
    render(lm, f"{R}/posts/2026-12-14/lisboamassagens-1", "LISBOAMASSAGEM.PT", LM)
    render(med, f"{R}/posts/2026-12-14/medportugal-1", "MEDPORTUGAL.PT", MED)
    print("ok")
