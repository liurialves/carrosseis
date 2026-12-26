"""Plataformas Lisboa Massagem + MedPortugal (21/12/2026), dentro da rotina do Plano 100k.
LM: lisboamassagem.pt relido hoje: "+104 terapeutas", "+17 cidades", perfil com fotos e avaliações, registo grátis sem cartão, sem comissão.
MED: medportugal.pt NÃO pôde ser relido (7.º dia); sem números, só fatos de 12/12.
Temas: LM B (pedir avaliação ao cliente); MED B (perfil escrito nas palavras do paciente). Fundos novos: spa 43 a 45, med 37 a 39."""
import importlib.util, math, os
from PIL import Image, ImageDraw
R = "/home/claude/carrosseis"
def mod(n, p):
    s = importlib.util.spec_from_file_location(n, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
m = mod("molde", f"{R}/estado/dias/2026-12-02-institucionais.py")
g = mod("g14", f"{R}/estado/dias/2026-12-14-plataformas.py")
pr = mod("g15", f"{R}/estado/dias/2026-12-15-plataformas.py").prancha
LM, MED, render, grad, glow = m.LM, m.MED, m.render, g.grad, g.glow
S, D = f"{R}/assets/spa-fundos", f"{R}/assets/med-fundos"
L1 = ("43-ziguezague", "44-aneis", "45-tranca"); M1 = ("37-petroleo-ziguezague", "38-petroleo-aneis", "39-petroleo-tranca")

def fundos():
    for pasta, ns, c1, c2, ac, li in [(S, L1, (50, 39, 29), (21, 16, 12), (201, 164, 134), (92, 72, 56)),
                                      (D, M1, (16, 50, 72), (9, 30, 46), (64, 182, 172), (36, 94, 108))]:
        im = glow(grad(c1, c2), (500, -400, 1500, 500), ac, 100, 190); d = ImageDraw.Draw(im)
        for k in range(6):
            pts = [(640 + i * 55, 40 + k * 44 + (28 if i % 2 else 0)) for i in range(10)]; d.line(pts, fill=li, width=2)
        im.save(f"{pasta}/{ns[0]}.jpg", quality=92)
        im = glow(grad(c2, c1), (-300, -400, 700, 500), ac, 85, 180); d = ImageDraw.Draw(im)
        for k in range(5):
            x = 720 + k * 85; d.ellipse((x - 75, 90, x + 75, 240), outline=li, width=2)
        im.save(f"{pasta}/{ns[1]}.jpg", quality=92)
        im = glow(grad(c1, c2), (300, 900, 1400, 1800), ac, 90, 190); d = ImageDraw.Draw(im)
        for f in range(3):
            d.line([(x, 130 + 60 * math.sin(x / 70 + f * 2 * math.pi / 3)) for x in range(620, 1081, 6)], fill=li, width=3)
        im.save(f"{pasta}/{ns[2]}.jpg", quality=92)

lm = [
  {"bg": f"{S}/{L1[0]}.jpg", "escurecer": 0.1, "logo": f"{R}/assets/logos/lisboa-massagem.png", "logo_w": 440, "logo_y": 130,
   "y": 520, "etiqueta": "PARA TERAPEUTAS", "titulo": "O cliente adorou a massagem. E ninguém ficou a saber.", "tam": 96,
   "sub": "Vê como pedir a avaliação sem vergonha.", "arraste": True},
  {"bg": f"{S}/{L1[1]}.jpg", "escurecer": 0.1, "y": 460, "etiqueta": "+104 TERAPEUTAS NO SITE",
   "titulo": "Quem não te conhece lê a opinião dos outros.", "tam": 98,
   "sub": "Se o teu perfil não tem nenhuma avaliação, a dúvida fica do teu lado."},
  {"titulo": "Pede assim", "tam": 92, "y": 320, "numerado": True, "itens": [
     "Pede no próprio dia, enquanto ele se lembra.",
     "Fala primeiro, escreve depois.",
     "Envia o link do teu perfil. Não o faças procurar.",
     "Agradece sempre, seja qual for a nota."]},
  {"bg": f"{S}/{L1[2]}.jpg", "escurecer": 0.1, "y": 380, "etiqueta": "COPIA ESTA MENSAGEM",
   "titulo": "Pronta a enviar", "tam": 84,
   "sub": "\"Olá, [nome]. Obrigado por teres vindo hoje. Podes contar em duas linhas como foi a tua experiência? Ajuda quem ainda não me conhece. O link é este: [link].\"",
   "nota": "Pede só a quem atendeste. Uma avaliação inventada destrói a confiança."},
  {"titulo": "Anuncia-te grátis", "tam": 96, "y": 440, "sub": "Sem cartão e sem comissão. O link está na bio: lisboamassagem.pt",
   "botao": "Criar o meu perfil", "nota": "Procuras uma massagem? Pede a tua no mesmo link.\nEnvia este post a um colega terapeuta."},
]
med = [
  {"bg": f"{D}/{M1[0]}.jpg", "escurecer": 0.0, "y": 420, "etiqueta": "PARA PROFISSIONAIS DE SAÚDE",
   "titulo": "O paciente procura \"dor no joelho\". O seu perfil diz \"patologia osteoarticular\".", "tam": 86,
   "sub": "Escreva com as palavras de quem o procura.", "arraste": True},
  {"bg": f"{D}/{M1[1]}.jpg", "escurecer": 0.0, "y": 440, "etiqueta": "O PERFIL QUE NINGUÉM ENTENDE",
   "titulo": "Se o paciente não percebe, não marca.", "tam": 104,
   "sub": "O termo técnico impressiona os colegas. O paciente quer saber se está no sítio certo."},
  {"titulo": "Troque hoje", "tam": 92, "y": 320, "itens": [
     "\"Cefaleias\" por \"dores de cabeça\".",
     "\"Lombalgia\" por \"dor no fundo das costas\".",
     "\"Perturbações do sono\" por \"dormir mal\".",
     "\"Avaliação inicial\" por \"o que acontece na primeira consulta\"."]},
  {"bg": f"{D}/{M1[2]}.jpg", "escurecer": 0.0, "y": 330, "etiqueta": "TESTE DE UM MINUTO",
   "titulo": "Dê o perfil a ler a\nalguém fora da área", "tam": 84, "numerado": True, "itens": [
     "A pessoa percebe quem atende?",
     "Percebe em que pode ajudar?",
     "Sabe como marcar?"],
   "nota": "Mantenha o termo técnico entre parênteses, se for útil. Não prometa resultados."},
  {"titulo": "Registe-se grátis", "tam": 96, "y": 440, "sub": "Receba contactos diretos por WhatsApp. O link está na bio: medportugal.pt",
   "botao": "Criar o meu perfil", "nota": "Procura um profissional de saúde? Está no mesmo link.\nEnvie este post a um colega."},
]
if __name__ == "__main__":
    fundos()
    a, b = f"{R}/posts/2026-12-21/lisboamassagens-1", f"{R}/posts/2026-12-21/medportugal-1"
    render(lm, a, "LISBOAMASSAGEM.PT", LM); render(med, b, "MEDPORTUGAL.PT", MED)
    sh = Image.new("RGB", (2050, 1020)); sh.paste(pr(a), (0, 0)); sh.paste(pr(b), (0, 510)); sh.save("/tmp/claude-0/plat.jpg")
