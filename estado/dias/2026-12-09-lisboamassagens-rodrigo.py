"""Pedido do dono no chat (09/12/2026): carrossel no @lisboamassagens sobre o terapeuta Rodrigo Andrade, publicar agora.
O site bloqueia esta sessão: sem cidade nem tipos de massagem (nada inventado). Fotos enviadas pelo dono no chat; ficaram de
fora as mais íntimas (close na coxa/glúteo e a colagem em luz baixa) para manter o tom do perfil."""
import importlib.util
R = "/home/claude/carrosseis"
spec = importlib.util.spec_from_file_location("molde", f"{R}/estado/dias/2026-12-02-institucionais.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
m.rodape = lambda d, marca, i, n, cor: d.text((m.W / 2, m.H - 70), marca, font=m.inter(26, "Medium"), fill=cor, anchor="ma")
F = "/tmp/claude-0/rodrigo"
slides = [
  {"foto": f"{F}/retrato.jpg", "foco": 0.3, "grad": 0.42, "y": 860, "etiqueta": "TERAPEUTA", "titulo": "Conhece o Rodrigo Andrade.", "tam": 92,
   "sub": "Terapeuta de massagem na Lisboa Massagem.", "arraste": True},
  {"foto": f"{F}/vela.jpg", "foco": 0.35, "grad": 0.45, "y": 900, "etiqueta": "MASSAGEM",
   "titulo": "Mãos firmes. Tempo sem pressa.", "tam": 84, "sub": "Um momento em que só tu importas."},
  {"foto": f"{F}/sala.jpg", "foco": 0.5, "grad": 0.45, "y": 900, "etiqueta": "AMBIENTE",
   "titulo": "Luz baixa, calor e silêncio.", "tam": 84, "sub": "Para desligares da semana."},
  {"titulo": "Como marcar com o Rodrigo", "tam": 84, "y": 360, "numerado": True, "itens": [
     "Abre lisboamassagem.pt e procura Rodrigo Andrade.",
     "Vê o perfil, as fotos e as massagens que ele faz.",
     "Carrega no WhatsApp e combina o dia e a hora."]},
  {"titulo": "lisboamassagem.pt", "tam": 100, "y": 470, "sub": "Procura o Rodrigo Andrade no site ou segue o link na bio.",
   "botao": "Marcar com o Rodrigo", "nota": "Envia este post a quem está a precisar de uma massagem."},
]
if __name__ == "__main__":
    import shutil
    out = f"{R}/posts/2026-12-09/lisboamassagens-rodrigo"; shutil.rmtree(out, ignore_errors=True)
    m.render(slides, out, "LISBOAMASSAGEM.PT", m.LM)
    print("ok")
