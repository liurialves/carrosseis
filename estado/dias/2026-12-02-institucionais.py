"""Pedido do dono no chat (02/12/2026): 1 post institucional para @lisboamassagens e 1 para @medportugal.pt,
com foco em fazer crescer a plataforma (clientes + profissionais). Fatos só dos sites (lidos em 02/12/2026):
lisboamassagem.pt: "Mais de 73 terapeutas", "+14 Cidades", 4 passos, cadastro grátis sem cartão, sem comissão (100% ao
terapeuta), Elite com destaque. medportugal.pt: perfis verificados antes de publicar, 20 tipos de serviço, 4 passos,
registo grátis sem cartão, sem comissão, selo de credencial verificada, Elite.
Categorias sensuais do site da Lisboa Massagem NUNCA entram. Spa sem Pexels (regra do playbook)."""
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageFilter

R = "/home/claude/carrosseis"
W, H = 1080, 1350
INTER = f"{R}/assets/fonts/Inter.ttf"
SERIF = f"{R}/assets/fonts/InstrumentSerif-Regular.ttf"


def inter(t, peso="Regular"):
    f = ImageFont.truetype(INTER, t)
    try: f.set_variation_by_name(peso)
    except Exception: pass
    return f


def wrap(d, txt, f, maxw):
    out = []
    for par in txt.split("\n"):
        linha = ""
        for w in par.split():
            t = (linha + " " + w).strip()
            if d.textlength(t, font=f) <= maxw: linha = t
            else: out.append(linha); linha = w
        out.append(linha)
    return out


def texto(d, xy, txt, f, cor, maxw, esp=1.25, centro=False):
    x, y = xy
    for l in wrap(d, txt, f, maxw):
        if centro: d.text((W / 2, y), l, font=f, fill=cor, anchor="ma")
        else: d.text((x, y), l, font=f, fill=cor)
        y += int(f.size * esp)
    return y


def fundo(path, escurecer=0.0, foco=0.4):
    im = Image.open(path).convert("RGB")
    im = ImageOps.fit(im, (W, H), centering=(0.5, foco))
    if escurecer:
        im = Image.blend(im, Image.new("RGB", (W, H), (0, 0, 0)), escurecer)
    return im


def gradiente(im, cor, de=0.45):
    g = Image.new("L", (1, H))
    for y in range(H):
        g.putpixel((0, y), int(255 * max(0, (y / H - de) / (1 - de)) ** 0.8))
    g = g.resize((W, H))
    im.paste(Image.new("RGB", (W, H), cor), (0, 0), g)
    return im


def rodape(d, marca, i, n, cor):
    d.text((W / 2, H - 70), f"{marca}  •  {i:02d}/{n:02d}", font=inter(26, "Medium"), fill=cor, anchor="ma")


def render(slides, out, marca, pal):
    os.makedirs(out, exist_ok=True)
    n = len(slides)
    for i, s in enumerate(slides, 1):
        if s.get("foto"):
            im = fundo(s["foto"], s.get("escurecer", 0), s.get("foco", 0.4))
            im = gradiente(im, pal["escuro"], s.get("grad", 0.42))
            claro = False
        elif s.get("bg"):
            im = fundo(s["bg"], s.get("escurecer", 0.55))
            claro = False
        else:
            im = Image.new("RGB", (W, H), pal["claro"]); claro = True
        d = ImageDraw.Draw(im)
        tinta = pal["tinta"] if claro else (255, 255, 255)
        ac = pal["acento"]
        M = 90
        if s.get("logo"):
            lg = Image.open(s["logo"]).convert("RGBA"); lg.thumbnail((s.get("logo_w", 420), 300))
            im.paste(lg, ((W - lg.width) // 2, s.get("logo_y", 120)), lg)
        y = s.get("y", 760 if s.get("foto") else 200)
        if s.get("etiqueta"):
            f = inter(30, "Bold"); tw = d.textlength(s["etiqueta"], font=f)
            d.rounded_rectangle((M, y, M + tw + 44, y + 58), 29, fill=ac)
            d.text((M + 22, y + 12), s["etiqueta"], font=f, fill=pal["escuro"]); y += 96
        if s.get("titulo"):
            y = texto(d, (M, y), s["titulo"], ImageFont.truetype(SERIF, s.get("tam", 86)), tinta, W - 2 * M, 1.08) + 24
        if s.get("sub"):
            y = texto(d, (M, y), s["sub"], inter(38, "Medium"), ac if not claro else pal["tinta2"], W - 2 * M, 1.3) + 20
        for k, it in enumerate(s.get("itens", [])):
            if s.get("numerado"):
                d.ellipse((M, y, M + 64, y + 64), fill=ac)
                d.text((M + 32, y + 32), str(k + 1), font=inter(32, "Bold"), fill=pal["escuro"], anchor="mm")
            else:
                d.ellipse((M + 18, y + 18, M + 40, y + 40), fill=ac)
            ty = texto(d, (M + 96, y + 6), it, inter(36, "Regular"), tinta, W - 2 * M - 96, 1.3)
            y = max(ty, y + 64) + 26
        if s.get("botao"):
            f = inter(36, "Bold"); tw = d.textlength(s["botao"], font=f)
            y += 10
            d.rounded_rectangle(((W - tw) / 2 - 50, y, (W + tw) / 2 + 50, y + 92), 46, fill=ac)
            d.text((W / 2, y + 46), s["botao"], font=f, fill=pal["escuro"], anchor="mm"); y += 130
        if s.get("nota"):
            texto(d, (M, y), s["nota"], inter(32, "Medium"), pal["tinta2"] if claro else (230, 230, 230), W - 2 * M, 1.3, centro=True)
        if s.get("arraste"):
            d.text((W - M, H - 130), "DESLIZA →" if marca.startswith("LISBOA") else "DESLIZE →", font=inter(28, "Bold"), fill=ac, anchor="ra")
        rodape(d, marca, i, n, pal["tinta2"] if claro else (200, 200, 200))
        nome = "CAPA.jpg" if i == 1 else f"fatia-{i - 1}.jpg"
        im.save(f"{out}/{nome}", quality=92, subsampling=0)


LM = {"escuro": (30, 23, 18), "claro": (244, 237, 228), "acento": (201, 164, 134), "tinta": (30, 23, 18), "tinta2": (138, 100, 72)}
lm = [
  {"bg": f"{R}/assets/spa-fundos/06-vela.jpg", "escurecer": 0.2, "logo": f"{R}/assets/logos/lisboa-massagem.png", "logo_w": 520, "logo_y": 150,
   "y": 560, "etiqueta": "LISBOAMASSAGEM.PT", "titulo": "Terapeutas de massagem verificados, com contacto direto.",
   "sub": "Mais de 73 terapeutas em +14 cidades de Portugal.", "arraste": True},
  {"bg": f"{R}/assets/spa-fundos/05-oliva.jpg", "escurecer": 0.45, "y": 420, "etiqueta": "O QUE É",
   "titulo": "Encontras o teu terapeuta e falas com ele no WhatsApp.", "sub": "Sem intermediários. Relaxante, terapêutica, desportiva, drenagem, reflexologia e a casal."},
  {"titulo": "Como funciona", "tam": 96, "y": 380, "numerado": True, "itens": [
     "Pesquisa por distrito, tipo de massagem ou nome do terapeuta.",
     "Escolhe: vê o perfil, as fotos, as massagens e as avaliações.",
     "Contacta o terapeuta direto no WhatsApp.",
     "Marca o dia, a hora e o local com ele."]},
  {"bg": f"{R}/assets/spa-fundos/04-ripado.jpg", "escurecer": 0.62, "y": 190, "etiqueta": "PARA TERAPEUTAS",
   "titulo": "És terapeuta? Anuncia-te grátis.", "itens": [
     "Registo grátis, sem cartão de crédito. O plano grátis já publica o teu perfil.",
     "Sem comissão: recebes 100% do que combinas com o cliente.",
     "Plano Elite: destaque máximo e prioridade na pesquisa.",
     "Os clientes falam contigo direto no WhatsApp."]},
  {"titulo": "lisboamassagem.pt", "tam": 100, "y": 470, "sub": "Procuras uma massagem ou és terapeuta? O link está na bio.",
   "botao": "Pedir massagem agora", "nota": "Terapeuta? Anuncia-te grátis.\nEnvia este post a quem trabalha com massagem."},
]

MED = {"escuro": (12, 36, 54), "claro": (243, 247, 248), "acento": (64, 182, 172), "tinta": (12, 36, 54), "tinta2": (40, 110, 120)}
med = [
  {"foto": "/tmp/px04/pexels-7578811.jpg", "foco": 0.25, "grad": 0.38, "y": 720, "etiqueta": "MEDPORTUGAL.PT",
   "titulo": "Profissionais de saúde e bem-estar em quem pode confiar.", "sub": "Cada perfil é verificado antes de ser publicado.", "arraste": True},
  {"foto": "/tmp/px04/pexels-20860583.jpg", "foco": 0.3, "grad": 0.36, "y": 760, "etiqueta": "20 ESPECIALIDADES",
   "titulo": "Num só lugar, em todo Portugal.", "sub": "Fisioterapia, osteopatia, nutrição, psicologia, medicina dentária, personal training, pilates, yoga e mais."},
  {"titulo": "Como funciona", "tam": 96, "y": 380, "numerado": True, "itens": [
     "Pesquise por distrito, especialidade ou nome.",
     "Escolha o profissional: perfil, fotos, serviços e avaliações.",
     "Contacte-o diretamente por WhatsApp.",
     "Combine o dia, a hora e o local com ele."],
   "nota": "Pesquisar e contactar é gratuito."},
  {"foto": "/tmp/px04/pexels-15391542.jpg", "foco": 0.3, "grad": 0.15, "escurecer": 0.3, "y": 600, "etiqueta": "PARA PROFISSIONAIS",
   "titulo": "É profissional de saúde? Registe-se grátis.", "tam": 70, "itens": [
     "Registo grátis, sem cartão. Perfil publicado em minutos.",
     "Sem comissão nas consultas.",
     "Selo de credencial verificada e plano Elite com prioridade na pesquisa."]},
  {"titulo": "medportugal.pt", "tam": 100, "y": 470, "sub": "Procura um profissional ou quer receber mais pacientes? O link está na bio.",
   "botao": "Encontrar profissionais", "nota": "Profissional de saúde? Registe-se grátis.\nEnvie este post a um colega."},
]

if __name__ == "__main__":
    render(lm, f"{R}/posts/2026-12-02/lisboamassagens-1", "LISBOAMASSAGEM.PT", LM)
    render(med, f"{R}/posts/2026-12-02/medportugal-1", "MEDPORTUGAL.PT", MED)
    print("ok")
