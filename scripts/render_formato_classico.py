"""Formato Clássico (@liurialves): o molde do carrossel "Eu não entrei na Aeronáutica por patriotismo" (08/12/2026, 2,1 mil
visualizações). Foto em cima escurecendo até o preto, capa em letra condensada maiúscula com trecho em amarelo, fatias com
foto no topo e texto branco (negrito + normal + frase em amarelo).
Pedido do dono (12/12/2026): a marca aparece SÓ na capa, entre os dois tracinhos (logo LA + LIURI ALVES). Nas fatias, nada no topo.
Uso: python3 scripts/render_formato_classico.py spec.json
spec.json: {"saida": "posts/AAAA-MM-DD/classico-1500", "hook": "...", "hook_hl": "trecho amarelo",
            "slides": [["negrito", "normal", "amarelo"], ...]  (7 a 8 fatias),
            "images": {"cover": "/foto.jpg", "2": "/foto.jpg", ...}}   # chave = nº do slide (capa = 1)
Gera CAPA.jpg, fatia-1.jpg ... (1080x1350, JPEG) e prancha.jpg."""
import sys, json, os, glob
sys.path.insert(0, glob.glob("/root/.claude/skills/synced/*/um-clique-darkgram/references")[0])
import render as R
_orig = R._logo_variants
R._logo_variants = lambda p, mode="branco": (_orig(p, mode)[0], None)   # logo só entre os tracinhos da capa
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
spec = json.load(open(sys.argv[1]))
out = os.path.join(ROOT, spec["saida"]); os.makedirs(out, exist_ok=True)
def s(a, b, hl): return f"<strong>{a}</strong><br><br>{b}<br><br><span class='hl'>{hl}</span>"
imgs = {("cover" if k == "cover" else int(k)): v for k, v in spec.get("images", {}).items()}
cfg = {"hook": spec["hook"], "hook_hl": spec.get("hook_hl"), "logo_png": os.path.join(ROOT, "assets/logos/liuri-alves.png"),
       "slides": [s(*x) for x in spec["slides"]], "images": imgs}
R.build_carousel(cfg, out_dir=out)
nomes = []
for png in sorted(glob.glob(f"{out}/*.png")):
    jpg = png[:-4] + ".jpg"; Image.open(png).convert("RGB").save(jpg, quality=92); os.remove(png); nomes.append(jpg)
ordem = [f"{out}/CAPA.jpg"] + [f"{out}/fatia-{i}.jpg" for i in range(1, 20) if os.path.exists(f"{out}/fatia-{i}.jpg")]
ims = [Image.open(n).resize((360, 450)) for n in ordem]
rows = (len(ims) + 3) // 4; sh = Image.new("RGB", (4 * 370 + 10, rows * 460 + 10), "white")
for k, im in enumerate(ims): sh.paste(im, (10 + (k % 4) * 370, 10 + (k // 4) * 460))
sh.save(f"{out}/prancha.jpg", quality=85); print("OK", out, [os.path.basename(x) for x in ordem])
