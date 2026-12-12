"""Pedido do dono no chat (06/12/2026): post no @lisboamassagens com o perfil https://lisboamassagem.pt/terapeuta/kelly/
(autorizado). Nome no perfil: Flora. Só as categorias permitidas (Relaxante, Desportiva, Casais), decisão do dono no chat.
Versão 2: texto por cima das fotos dela (enviadas pelo dono no chat, marca d'água Lisboa Massagem). Fora: as 2 fotos com
logotipo de marca de luxo visível (YSL, Chanel)."""
import importlib.util
R = "/home/claude/carrosseis"
spec = importlib.util.spec_from_file_location("molde", f"{R}/estado/dias/2026-12-02-institucionais.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
m.rodape = lambda d, marca, i, n, cor: d.text((m.W / 2, m.H - 70), marca, font=m.inter(26, "Medium"), fill=cor, anchor="ma")
F = "/tmp/claude-0/flora"
slides = [
  {"foto": f"{F}/b3ffe8a8.jpg", "foco": 0.3, "grad": 0.48, "y": 900, "etiqueta": "DESTAQUE ELITE",
   "titulo": "Massagem em Campo Pequeno, todos os dias até às 20:00.", "tam": 72, "sub": "Com a Flora, em português ou em inglês.", "arraste": True},
  {"foto": f"{F}/63da64ca.jpg", "foco": 0.3, "grad": 0.5, "y": 960, "etiqueta": "MASSAGENS",
   "titulo": "Relaxante, desportiva e para casais.", "tam": 72, "sub": "Atende em português e em inglês."},
  {"foto": f"{F}/def85ada.jpg", "foco": 0.3, "grad": 0.5, "y": 960, "etiqueta": "HORÁRIO",
   "titulo": "Segunda a sexta, das 11:00 às 20:00.", "tam": 72, "sub": "Sábado e domingo, das 13:00 às 20:00."},
  {"foto": f"{F}/efd8121b.jpg", "foco": 0.3, "grad": 0.5, "y": 880, "etiqueta": "MARCAÇÃO",
   "titulo": "Falas direto com a Flora por WhatsApp.", "tam": 72, "sub": "Sem intermediários. O contacto é gratuito."},
  {"foto": f"{F}/6615f142.jpg", "foco": 0.3, "grad": 0.5, "y": 920, "titulo": "lisboamassagem.pt", "tam": 84,
   "sub": "Procura a Flora no site ou segue o link na bio.", "nota": "Envia este post a quem precisa de uma massagem esta semana."},
]
if __name__ == "__main__":
    import shutil, os
    out = f"{R}/posts/2026-12-06/lisboamassagens-flora-v3"; shutil.rmtree(out, ignore_errors=True)
    m.render(slides, out, "LISBOAMASSAGEM.PT", m.LM)
    print("ok")
