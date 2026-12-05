"""Rotina diária Lisboa Massagem + MedPortugal (05/12/2026).
Sites não puderam ser relidos hoje (WebFetch sem permissão a tempo, shell bloqueado pelo proxy): usados só fatos lidos em
02/12/2026 (ver 2026-12-02-institucionais.py), sem números (terapeutas, cidades, especialidades ficaram de fora).
@lisboamassagens: tema B (terapeutas) como o cliente te encontra e como recebes mais contactos.
@medportugal.pt: tema A (quem procura) por que falar direto por WhatsApp e o que perguntar antes de marcar.
Pexels sem chave hoje (401): MED com fundos desenhados novos (04, 05, 06). Spa com fundos novos 10, 11, 12."""
import importlib.util
R = "/home/claude/carrosseis"
spec = importlib.util.spec_from_file_location("molde", f"{R}/estado/dias/2026-12-02-institucionais.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
LM, MED, render = m.LM, m.MED, m.render

lm = [
  {"bg": f"{R}/assets/spa-fundos/12-janela.jpg", "escurecer": 0.15, "logo": f"{R}/assets/logos/lisboa-massagem.png", "logo_w": 440, "logo_y": 130,
   "y": 500, "etiqueta": "PARA TERAPEUTAS", "titulo": "Há gente a procurar massagem no teu distrito. Encontram-te?", "tam": 88,
   "sub": "Como o cliente chega até ti na Lisboa Massagem.", "arraste": True},
  {"titulo": "Como o cliente te encontra", "tam": 84, "y": 420, "numerado": True, "itens": [
     "Pesquisa por distrito. O teu tem de estar no perfil.",
     "Filtra pelo tipo de massagem. Marca todas as que fazes.",
     "Procura pelo nome. Quem já te conhece encontra-te num segundo."]},
  {"bg": f"{R}/assets/spa-fundos/11-dunas.jpg", "escurecer": 0.35, "y": 260, "etiqueta": "DEPOIS DE TE ENCONTRAR",
   "titulo": "O contacto vem direto para ti.", "itens": [
     "O cliente fala contigo no WhatsApp. Sem intermediários.",
     "Combinas o dia, a hora, o local e o valor.",
     "Vais ao domicílio? Diz isso no perfil.",
     "Sem comissão: recebes 100% do que combinas."]},
  {"bg": f"{R}/assets/spa-fundos/10-ramos.jpg", "escurecer": 0.3, "y": 380, "etiqueta": "QUANTO CUSTA",
   "titulo": "Começar é grátis.", "tam": 96, "itens": [
     "Registo grátis, sem cartão de crédito.",
     "O plano grátis já publica o teu perfil.",
     "Queres aparecer primeiro? O plano Elite dá destaque máximo e prioridade na pesquisa."]},
  {"titulo": "Anuncia-te grátis", "tam": 100, "y": 460, "sub": "O link está na bio: lisboamassagem.pt",
   "botao": "Criar o meu perfil", "nota": "Procuras massagem? Pede a tua no mesmo link.\nEnvia este post a um colega terapeuta."},
]

med = [
  {"bg": f"{R}/assets/med-fundos/05-petroleo-ondas-circ.jpg", "escurecer": 0.05, "y": 420, "etiqueta": "ANTES DE MARCAR",
   "titulo": "Fale diretamente com o profissional antes de marcar.", "tam": 90,
   "sub": "Sem intermediários. Por WhatsApp.", "arraste": True},
  {"titulo": "Porquê por WhatsApp", "tam": 92, "y": 440, "numerado": True, "itens": [
     "Tira as dúvidas antes de decidir.",
     "Combina o dia, a hora e o local com quem o vai atender.",
     "Fica com o contacto guardado para a próxima vez."]},
  {"bg": f"{R}/assets/med-fundos/04-petroleo-grelha.jpg", "escurecer": 0.05, "y": 340, "etiqueta": "O QUE PERGUNTAR",
   "titulo": "Antes de marcar, pergunte:", "itens": [
     "Tem disponibilidade esta semana?",
     "Quanto tempo dura a sessão?",
     "Qual é a morada onde atende?",
     "Qual é o valor?",
     "Preciso de levar alguma coisa?"]},
  {"bg": f"{R}/assets/med-fundos/06-petroleo-diagonal.jpg", "escurecer": 0.15, "y": 380, "etiqueta": "NA MEDPORTUGAL",
   "titulo": "Encontre e contacte no mesmo lugar.", "tam": 84, "itens": [
     "Pesquise por distrito, especialidade ou nome.",
     "Cada perfil é verificado antes de ser publicado.",
     "Pesquisar e contactar é gratuito."]},
  {"titulo": "Encontre um profissional", "tam": 92, "y": 440, "sub": "O link está na bio: medportugal.pt",
   "botao": "Encontrar profissionais", "nota": "Profissional de saúde? Registe-se grátis.\nEnvie este post a quem anda a adiar a consulta."},
]

if __name__ == "__main__":
    render(lm, f"{R}/posts/2026-12-05/lisboamassagens-1", "LISBOAMASSAGEM.PT", LM)
    render(med, f"{R}/posts/2026-12-05/medportugal-1", "MEDPORTUGAL.PT", MED)
    print("ok")
