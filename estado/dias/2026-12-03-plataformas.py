"""Rotina diária Lisboa Massagem + MedPortugal (03/12/2026).
Sites não puderam ser relidos hoje (WebFetch sem permissão, shell sem acesso): usados só fatos lidos em 02/12/2026
(ver 2026-12-02-institucionais.py), sem números (73 terapeutas, cidades, 20 especialidades ficaram de fora).
@lisboamassagens: tema B (terapeutas) checklist de perfil. @medportugal.pt: tema A (quem procura) o que verificar num perfil.
MED sem Pexels hoje (sem chave): fundos desenhados em assets/med-fundos."""
import importlib.util, sys
R = "/home/claude/carrosseis"
spec = importlib.util.spec_from_file_location("molde", f"{R}/estado/dias/2026-12-02-institucionais.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
LM, MED, render = m.LM, m.MED, m.render

lm = [
  {"bg": f"{R}/assets/spa-fundos/01-luz-quente.jpg", "escurecer": 0.5, "logo": f"{R}/assets/logos/lisboa-massagem.png", "logo_w": 440, "logo_y": 130,
   "y": 520, "etiqueta": "PARA TERAPEUTAS", "titulo": "O teu perfil está a afastar clientes?", "tam": 96,
   "sub": "O que o cliente vê antes de te mandar mensagem.", "arraste": True},
  {"titulo": "O que o cliente vê primeiro", "tam": 84, "y": 420, "numerado": True, "itens": [
     "Fotos reais: tu, o teu espaço, a tua marquesa. Nada de imagem de banco.",
     "As massagens que fazes, com a duração e o que inclui cada uma.",
     "Onde atendes: o teu distrito e se vais ao domicílio."]},
  {"bg": f"{R}/assets/spa-fundos/02-linho.jpg", "escurecer": 0.62, "y": 330, "etiqueta": "O QUE FAZ O CLIENTE ESCREVER",
   "titulo": "Perfil bonito não chega.", "itens": [
     "Uma descrição curta: quem és e para quem é a tua massagem.",
     "O WhatsApp certo e ativo. O cliente fala contigo direto.",
     "Responde no mesmo dia. Quem demora perde a marcação.",
     "Pede a cada cliente que te avalie no perfil."]},
  {"bg": f"{R}/assets/spa-fundos/03-ondas.jpg", "escurecer": 0.6, "y": 400, "etiqueta": "NA LISBOA MASSAGEM",
   "titulo": "Anunciar não te custa nada.", "itens": [
     "Registo grátis, sem cartão de crédito.",
     "Sem comissão: recebes 100% do que combinas com o cliente.",
     "Plano Elite: destaque máximo e prioridade na pesquisa."]},
  {"titulo": "Anuncia-te grátis", "tam": 100, "y": 440, "sub": "O link está na bio: lisboamassagem.pt",
   "botao": "Criar o meu perfil", "nota": "Procuras massagem? Pede a tua no mesmo link.\nEnvia este post a um terapeuta que quer mais clientes."},
]

med = [
  {"bg": f"{R}/assets/med-fundos/01-petroleo-luz.jpg", "escurecer": 0.05, "y": 380, "etiqueta": "ANTES DE MARCAR",
   "titulo": "5 coisas a verificar no perfil de um profissional de saúde.", "tam": 92,
   "sub": "Leva 2 minutos. Poupa uma consulta errada.", "arraste": True},
  {"titulo": "O que verificar", "tam": 96, "y": 440, "numerado": True, "itens": [
     "A especialidade certa para o que procura.",
     "O selo de credencial verificada.",
     "Os serviços que faz e o distrito onde atende."]},
  {"bg": f"{R}/assets/med-fundos/02-petroleo-agua.jpg", "escurecer": 0.1, "y": 380, "etiqueta": "E AINDA",
   "titulo": "O resto do perfil também conta.", "itens": [
     "As avaliações de outros clientes.",
     "As fotos do profissional e do espaço.",
     "Dúvidas? Pergunte por WhatsApp antes de marcar: disponibilidade, duração e valor."]},
  {"bg": f"{R}/assets/med-fundos/03-petroleo-fundo.jpg", "escurecer": 0.05, "y": 380, "etiqueta": "NA MEDPORTUGAL",
   "titulo": "Cada perfil é verificado antes de ser publicado.", "tam": 80, "itens": [
     "Pesquise por distrito, especialidade ou nome.",
     "Contacte o profissional diretamente por WhatsApp.",
     "Pesquisar e contactar é gratuito."]},
  {"titulo": "medportugal.pt", "tam": 100, "y": 440, "sub": "Encontre um profissional pelo link na bio.",
   "botao": "Encontrar profissionais", "nota": "Profissional de saúde? Registe-se grátis.\nEnvie este post a quem procura um profissional."},
]

if __name__ == "__main__":
    render(lm, f"{R}/posts/2026-12-03/lisboamassagens-1", "LISBOAMASSAGEM.PT", LM)
    render(med, f"{R}/posts/2026-12-03/medportugal-1", "MEDPORTUGAL.PT", MED)
    print("ok")
