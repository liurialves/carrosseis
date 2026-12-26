"""Formato Kênia (caixas brancas estilo story sobre foto real do Liuri).
Uso: python3 scripts/render_formato_kenia.py spec.json
spec.json:
{
  "foto": "/caminho/foto.jpg",
  "saida": "posts/AAAA-MM-DD/kenia-1500",
  "cortes": {"largo": [x0, y0, largura], "medio": [...], "perto": [...]},   # recortes 4:5 em pixels da foto original; rosto em cima, caixas no peito
  "slides": [
    {"corte": "largo", "y": 640, "blocos": [{"caixa": "Texto com *destaque vermelho*", "tam": 56}]},
    {"corte": "medio", "y": 520, "blocos": [{"caixa": "..."}, {"enquete": ["Opção 1", "Opção 2"]}]},
    {"corte": "perto", "escurecer": 0.42, "y": 470, "blocos": [{"branco": "Texto branco com *destaque*"}, {"caixa": "Comente *CLIENTES* ..."}]}
  ]
}
As larguras das caixas são ajustadas sozinhas para não deixar palavra sozinha na última linha (use "fixo": true para forçar a largura).
Gera CAPA.jpg, fatia-1.jpg ... (1080x1350) e prancha.jpg para conferência.
"""
import sys, json, os
sys.path.insert(0, os.path.dirname(__file__))
from kenia_base import *

def ajustar(texto, size, weight, padrao):
    """Escolhe a largura (560-920) com menos linhas e sem palavra sozinha na última linha."""
    f = font(size, weight); best = None
    for w in range(560, 921, 10):
        ls = wrap(texto, f, w)
        if len(ls) == 1 or len(ls[-1]) >= 2:
            if best is None or len(ls) < best[1]:
                best = (w, len(ls))
    return best[0] if best else padrao

spec = json.load(open(sys.argv[1]))
out = spec["saida"]; os.makedirs(out, exist_ok=True)
nomes = []
for i, s in enumerate(spec["slides"]):
    im = bg(spec["foto"], spec["cortes"][s.get("corte", "largo")], darken=s.get("escurecer", 1.0))
    y = s.get("y", 600)
    for j, b in enumerate(s["blocos"]):
        gap = 0 if j == 0 else 24
        if "caixa" in b:
            tam = b.get("tam", 50)
            w = b["largura"] if b.get("fixo") else ajustar(b["caixa"], tam, 400, b.get("largura", 800))
            y = box(im, b["caixa"], y + gap, size=tam, maxw=w)
        elif "branco" in b:
            tam = b.get("tam", 52)
            w = b["largura"] if b.get("fixo") else ajustar(b["branco"], tam, 500, b.get("largura", 880))
            y = white_text(im, b["branco"], y + gap, size=tam, maxw=w) + 36
        elif "enquete" in b:
            y = poll(im, y + gap, b["enquete"])
    nome = "CAPA.jpg" if i == 0 else f"fatia-{i}.jpg"
    im.convert("RGB").save(f"{out}/{nome}", quality=92)
    nomes.append(nome)
ims = [Image.open(f"{out}/{n}") for n in nomes]
cols = 4; rows = (len(ims) + cols - 1) // cols
sheet = Image.new("RGB", (cols * 370 + 10, rows * 460 + 10), "white")
for k, s in enumerate(ims):
    sheet.paste(s.resize((360, 450)), (10 + (k % cols) * 370, 10 + (k // cols) * 460))
sheet.save(f"{out}/prancha.jpg", quality=85)
print("OK", out, nomes)
