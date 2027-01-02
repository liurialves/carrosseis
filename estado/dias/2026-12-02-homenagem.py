"""Pedido do dono no chat (02/12/2026): carrossel de homenagem a Warren Buffett (1930-2026), postar agora.
Morte confirmada: ABC News (02/12/2026), CNBC/Time/Fox Business (01-02/12/2026), anunciada pela Berkshire Hathaway.
Sem foto do Buffett (regra: nada de foto de figura pública da web). Capa com o rosto do Liuri. Sem CTA de venda."""
import json, subprocess
R = "/home/claude/carrosseis"
cfg = {"slides": [
  {"tipo": "foto", "foto": "/tmp/d02/img0069.jpg", "foco_y": 0.25, "grande": True, "arraste": True,
   "faixa": "WARREN BUFFETT · 1930–2026",
   "texto": "O INVESTIDOR MAIS ADMIRADO DO MUNDO MORREU AOS 96 ANOS. A LIÇÃO DELE QUE EU MAIS USO CABE NUMA FRASE."},
  {"tipo": "foto", "foto": "/tmp/px03/pexels-16194592.jpg", "foco_y": 0.45, "faixa": "1965",
   "texto": "ELE ASSUMIU UMA FÁBRICA TÊXTIL QUE ESTAVA QUEBRANDO.",
   "destaque": "VIROU A BERKSHIRE HATHAWAY, COM QUASE 200 EMPRESAS."},
  {"tipo": "foto", "foto": "/tmp/px03/pexels-14604033.jpg", "foco_y": 0.45, "faixa": "A FRASE",
   "texto": "\"PREÇO É O QUE VOCÊ PAGA. VALOR É O QUE VOCÊ LEVA.\"",
   "destaque": "CARTA AOS ACIONISTAS DA BERKSHIRE, 2008."},
  {"tipo": "foto", "foto": "/tmp/px03/pexels-37100693.jpg", "foco_y": 0.45, "faixa": "O QUE ELE FEZ COM A FORTUNA",
   "texto": "PROMETEU DOAR QUASE TUDO.", "destaque": "MAIS DE US$ 76 BILHÕES EM AÇÕES JÁ FORAM DOADOS."},
  {"tipo": "branco", "blocos": [
   ["h", "O QUE EU LEVO DELE PARA O SEU NEGÓCIO."], ["esp", 8],
   ["n", "O seu cliente não paga pelo seu preço. Ele paga pelo que leva para casa: o treino que deu resultado, a dor que passou, o corte que ficou bom."],
   ["n", "Antes de baixar o preço, pergunte o que o seu cliente leva. Se for pouco, o problema não é o preço."],
   ["h", "OBRIGADO, WARREN."]]},
]}
json.dump(cfg, open("/tmp/d02/cfg-homenagem.json", "w"), ensure_ascii=False)
subprocess.run(["python3", f"{R}/scripts/render_faixa.py", "/tmp/d02/cfg-homenagem.json", f"{R}/posts/2026-12-02/liurialves-8"], check=True)
