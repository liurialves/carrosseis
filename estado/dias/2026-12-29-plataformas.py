"""Plataformas Lisboa Massagem + MedPortugal (29/12/2026), dentro da rotina do Plano 100k.
LM: lisboamassagem.pt lido hoje com WebFetch: +110 Terapeutas ("Mais de 110 terapeutas profissionais disponíveis em Portugal"),
+17 Cidades, +16 Especialidades; como funciona em 4 passos (Pesquise, Escolha, Contacte pelo WhatsApp, Agende); pesquisa e contacto
gratuitos para o cliente; plano Gratuito sem cartão; sem comissões.
Categorias usadas: só as da lista permitida (relaxante, terapêutica, desportiva, descontraturante, drenagem linfática, reflexologia).
MED: medportugal.pt/planos lido hoje: 30 dias grátis em qualquer plano antes da primeira cobrança; plano Gratuito 0,00 €/mês
(perfil público, contacto por WhatsApp, até 3 especialidades, 1 fotografia, presença na pesquisa); contactos por WhatsApp sem
comissão em todos os planos; sem fidelização nem multa por cancelamento.
Temas: LM C (como funciona em 4 passos); MED B (começar no plano Gratuito). Fundos novos: spa 68 a 70, med 62 a 64."""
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
L1 = ("68-arcos-duplos", "69-faixas", "70-diamantes"); M1 = ("62-petroleo-arcos-duplos", "63-petroleo-faixas", "64-petroleo-diamantes")

def fundos():
    for pasta, ns, c1, c2, ac, li in [(S, L1, (50, 39, 29), (21, 16, 12), (201, 164, 134), (92, 72, 56)),
                                      (D, M1, (16, 50, 72), (9, 30, 46), (64, 182, 172), (36, 94, 108))]:
        im = glow(grad(c1, c2), (500, -300, 1500, 700), ac, 95, 190); d = ImageDraw.Draw(im)
        for r in (90, 140, 190):
            d.arc((930 - r, 260 - r, 930 + r, 260 + r), 180, 360, fill=li, width=4)
        im.save(f"{pasta}/{ns[0]}.jpg", quality=92)
        im = glow(grad(c2, c1), (-300, 900, 700, 1900), ac, 85, 180); d = ImageDraw.Draw(im)
        for k in range(6):
            d.line([(760, 1080 + k * 34), (1010 - k * 30, 1080 + k * 34)], fill=li, width=3)
        im.save(f"{pasta}/{ns[1]}.jpg", quality=92)
        im = glow(grad(c1, c2), (300, 900, 1400, 1900), ac, 90, 190); d = ImageDraw.Draw(im)
        for k in range(3):
            cx, cy, r = 880 + k * 70, 180, 60
            d.polygon([(cx, cy - r), (cx + r, cy), (cx, cy + r), (cx - r, cy)], outline=li)
            d.line([(cx, cy - r), (cx + r, cy), (cx, cy + r), (cx - r, cy), (cx, cy - r)], fill=li, width=3)
        im.save(f"{pasta}/{ns[2]}.jpg", quality=92)

lm = [
  {"bg": f"{S}/{L1[0]}.jpg", "escurecer": 0.1, "logo": f"{R}/assets/logos/lisboa-massagem.png", "logo_w": 440, "logo_y": 130,
   "y": 520, "etiqueta": "COMO FUNCIONA", "titulo": "Quatro passos entre ti e a massagem certa.", "tam": 90,
   "sub": "Sem taxa para quem procura.", "arraste": True},
  {"titulo": "Do telemóvel à marquesa", "tam": 80, "y": 300, "numerado": True, "itens": [
     "Pesquisa por distrito, massagem ou nome.",
     "Escolhe: vê o perfil, as fotos e as massagens.",
     "Contacta o terapeuta pelo WhatsApp.",
     "Agenda o dia, a hora e o local com ele."]},
  {"bg": f"{S}/{L1[1]}.jpg", "escurecer": 0.1, "y": 360, "etiqueta": "O QUE PROCURAR",
   "titulo": "Escolhe pelo que precisas.", "tam": 90, "itens": [
     "Relaxante ou descontraturante.",
     "Terapêutica ou desportiva.",
     "Drenagem linfática ou reflexologia."]},
  {"bg": f"{S}/{L1[2]}.jpg", "escurecer": 0.1, "y": 440, "etiqueta": "EM PORTUGAL",
   "titulo": "Mais de 110 terapeutas.", "tam": 96,
   "sub": "Em mais de 17 cidades e mais de 16 especialidades. Falas diretamente com quem te vai atender."},
  {"titulo": "Pede a tua massagem", "tam": 96, "y": 420, "sub": "O link está na bio: lisboamassagem.pt",
   "botao": "Encontrar terapeuta", "nota": "És terapeuta? Anuncia-te grátis, sem cartão.\nEnvia este post a quem nunca sabe por onde começar."},
]
med = [
  {"bg": f"{D}/{M1[0]}.jpg", "escurecer": 0.0, "y": 420, "etiqueta": "PARA PROFISSIONAIS",
   "titulo": "Ter perfil na MedPortugal pode custar 0 €.", "tam": 84,
   "sub": "Veja o que o plano Gratuito já inclui.", "arraste": True},
  {"titulo": "No plano Gratuito", "tam": 84, "y": 340, "numerado": True, "itens": [
     "Perfil público.",
     "Contacto direto por WhatsApp.",
     "Até 3 especialidades e 1 fotografia.",
     "Presença na pesquisa."]},
  {"bg": f"{D}/{M1[1]}.jpg", "escurecer": 0.0, "y": 340, "etiqueta": "EM TODOS OS PLANOS",
   "titulo": "Sem comissão nos contactos.", "tam": 86, "itens": [
     "Sem fidelização.",
     "Sem multa por cancelamento.",
     "30 dias grátis antes da primeira cobrança num plano pago."]},
  {"bg": f"{D}/{M1[2]}.jpg", "escurecer": 0.0, "y": 420, "etiqueta": "COMECE ASSIM",
   "titulo": "Foto, especialidade e cidade.", "tam": 88,
   "sub": "Preencha o essencial hoje. Quando quiser mais fotos e destaque na pesquisa, escolha um plano pago.",
   "nota": "Os planos estão em medportugal.pt/planos."},
  {"titulo": "Registe-se grátis", "tam": 96, "y": 440, "sub": "O link está na bio: medportugal.pt",
   "botao": "Criar o meu perfil", "nota": "Procura um profissional? Encontre-o no mesmo link.\nEnvie este post a um colega que ainda não tem perfil."},
]
if __name__ == "__main__":
    fundos()
    a, b = f"{R}/posts/2026-12-29/lisboamassagens-1", f"{R}/posts/2026-12-29/medportugal-1"
    render(lm, a, "LISBOAMASSAGEM.PT", LM); render(med, b, "MEDPORTUGAL.PT", MED)
    sh = Image.new("RGB", (2050, 1020)); sh.paste(pr(a), (0, 0)); sh.paste(pr(b), (0, 510)); sh.save("/home/claude/plat.jpg")
