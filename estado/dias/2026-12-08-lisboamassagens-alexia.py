"""Pedido do dono no chat (08/12/2026): carrossel no @lisboamassagens sobre a Alexia (lisboamassagem.pt/terapeuta/alexia),
"só relaxante". O perfil tem categorias sensuais: NENHUMA entra. Fatos do site lidos em 08/12: atende em Leiria, local
confirmado pelo WhatsApp, perfil verificado. Sem foto dela (o site bloqueia o acesso desta sessão; sem acesso ao admin):
fundos da marca.
v2 (pedido do dono): foto enviada por ele no chat na capa. A v1 sem foto foi publicada por engano."""
import importlib.util
R = "/home/claude/carrosseis"
spec = importlib.util.spec_from_file_location("molde", f"{R}/estado/dias/2026-12-02-institucionais.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
m.rodape = lambda d, marca, i, n, cor: d.text((m.W / 2, m.H - 70), marca, font=m.inter(26, "Medium"), fill=cor, anchor="ma")
B = f"{R}/assets/spa-fundos"
slides = [
  {"foto": "/tmp/claude-0/alexia/alexia-foto.jpg", "foco": 0.35, "grad": 0.42, "y": 860, "etiqueta": "LEIRIA", "titulo": "Massagem de relaxamento em Leiria, com a Alexia.", "tam": 84,
   "sub": "Perfil verificado na Lisboa Massagem.", "arraste": True},
  {"bg": f"{B}/02-linho.jpg", "escurecer": 0.5, "y": 430, "etiqueta": "RELAXAMENTO",
   "titulo": "Um momento só para ti, longe da pressa da semana.", "tam": 80,
   "sub": "Massagem de relaxamento com a Alexia, em Leiria."},
  {"bg": f"{B}/07-arco.jpg", "escurecer": 0.55, "y": 360, "etiqueta": "MARCAÇÃO",
   "titulo": "Falas direto com a Alexia no WhatsApp.", "tam": 80, "itens": [
     "Abre o perfil dela em lisboamassagem.pt.",
     "Carrega no botão de WhatsApp.",
     "Combina o dia, a hora e confirma o local em Leiria."]},
  {"titulo": "lisboamassagem.pt", "tam": 100, "y": 470, "sub": "Procura a Alexia no site ou segue o link na bio.",
   "botao": "Marcar com a Alexia", "nota": "Envia este post a quem está em Leiria e precisa de uma pausa."},
]
if __name__ == "__main__":
    import shutil
    out = f"{R}/posts/2026-12-08/lisboamassagens-alexia-v2"; shutil.rmtree(out, ignore_errors=True)
    m.render(slides, out, "LISBOAMASSAGEM.PT", m.LM)
    print("ok")
