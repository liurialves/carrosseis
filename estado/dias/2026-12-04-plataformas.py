"""Rotina diária Lisboa Massagem + MedPortugal (04/12/2026).
Sites não puderam ser relidos hoje (WebFetch sem permissão a tempo, shell bloqueado pelo proxy): usados só fatos lidos em
02/12/2026 (ver 2026-12-02-institucionais.py), sem números (terapeutas, cidades, especialidades ficaram de fora).
@lisboamassagens: tema A (quem procura) o que esperar de cada tipo de massagem (só categorias permitidas).
@medportugal.pt: tema B (profissionais) registo, perfil completo, sem comissão, Elite.
Fundos novos do spa gerados hoje com PIL na paleta: 07-arco, 08-pedras, 09-feixe (os 01 a 06 foram usados em 02 e 03/12).
MED com Pexels (baixadas para a scratchpad da sessão com scripts/buscar_pexels.py): 4989169, 15319037, 5793918."""
import importlib.util
R = "/home/claude/carrosseis"
PX = "/tmp/claude-0/-home-claude-carrosseis/687a06d6-c592-591c-87c3-f6c7d10505c1/scratchpad/pex"
spec = importlib.util.spec_from_file_location("molde", f"{R}/estado/dias/2026-12-02-institucionais.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
LM, MED, render = m.LM, m.MED, m.render

lm = [
  {"bg": f"{R}/assets/spa-fundos/09-feixe.jpg", "escurecer": 0.15, "logo": f"{R}/assets/logos/lisboa-massagem.png", "logo_w": 440, "logo_y": 130,
   "y": 500, "etiqueta": "ANTES DE MARCAR", "titulo": "Relaxante, desportiva ou drenagem? Escolhe a massagem certa.", "tam": 92,
   "sub": "Guia rápido para não marcares a errada.", "arraste": True},
  {"titulo": "Queres desligar", "tam": 92, "y": 470, "numerado": True, "itens": [
     "Relaxante: ritmo lento e pressão suave. Para descansar o corpo e a cabeça.",
     "A casal: a mesma massagem, lado a lado, ao mesmo tempo.",
     "Reflexologia: o trabalho é feito nos pés, com pressão em pontos específicos."]},
  {"bg": f"{R}/assets/spa-fundos/08-pedras.jpg", "escurecer": 0.25, "y": 400, "etiqueta": "O CORPO PEDE MAIS",
   "titulo": "Quando a tensão não sai sozinha.", "itens": [
     "Descontraturante: pressão mais firme nas zonas tensas, como pescoço e costas.",
     "Desportiva: para quem treina. Antes ou depois do esforço.",
     "Terapêutica: focada num incómodo concreto. Diz ao terapeuta onde sentes.",
     "Drenagem linfática: movimentos leves, lentos e ritmados."]},
  {"bg": f"{R}/assets/spa-fundos/07-arco.jpg", "escurecer": 0.2, "y": 430, "etiqueta": "NA LISBOA MASSAGEM",
   "titulo": "Pesquisa pela massagem que queres.", "itens": [
     "Filtra por distrito, tipo de massagem ou nome do terapeuta.",
     "Vê no perfil as massagens que cada um faz.",
     "Fala direto no WhatsApp: duração, local e valor.",
     "Há terapeutas que vão ao domicílio."]},
  {"titulo": "Pede a tua massagem", "tam": 100, "y": 500, "sub": "O link está na bio: lisboamassagem.pt",
   "botao": "Encontrar terapeuta", "nota": "És terapeuta? Anuncia-te grátis no mesmo link.\nEnvia este post a quem nunca sabe que massagem marcar."},
]

med = [
  {"foto": f"{PX}/pexels-4989169.jpg", "foco": 0.2, "grad": 0.36, "y": 740, "etiqueta": "PARA PROFISSIONAIS DE SAÚDE",
   "titulo": "Novos clientes a contactá-lo no WhatsApp. Sem comissão.", "tam": 80,
   "sub": "Como funciona o registo na MedPortugal.", "arraste": True},
  {"titulo": "Em 4 passos", "tam": 96, "y": 440, "numerado": True, "itens": [
     "Crie o seu perfil grátis, sem cartão de crédito.",
     "O perfil é verificado antes de ser publicado.",
     "Quem procura encontra-o por distrito, especialidade ou nome.",
     "O contacto chega diretamente ao seu WhatsApp."]},
  {"foto": f"{PX}/pexels-15319037.jpg", "foco": 0.3, "grad": 0.3, "escurecer": 0.15, "y": 640, "etiqueta": "PERFIL QUE É ESCOLHIDO",
   "titulo": "Um perfil completo inspira confiança.", "tam": 76, "itens": [
     "Fotos reais suas e do seu espaço.",
     "Serviços e distrito onde atende.",
     "Selo de credencial verificada.",
     "Avaliações de quem já foi atendido."]},
  {"foto": f"{PX}/pexels-5793918.jpg", "foco": 0.4, "grad": 0.3, "escurecer": 0.15, "y": 700, "etiqueta": "SEM COMISSÃO",
   "titulo": "O valor da consulta fica consigo.", "tam": 76, "itens": [
     "A MedPortugal não cobra comissão nas consultas.",
     "Registo grátis, perfil publicado em minutos.",
     "Plano Elite: prioridade na pesquisa."]},
  {"titulo": "Registe-se grátis", "tam": 100, "y": 500, "sub": "O link está na bio: medportugal.pt",
   "botao": "Criar o meu perfil", "nota": "Procura um profissional? Encontre-o no mesmo link.\nEnvie este post a um colega que quer mais clientes."},
]

if __name__ == "__main__":
    render(lm, f"{R}/posts/2026-12-04/lisboamassagens-1", "LISBOAMASSAGEM.PT", LM)
    render(med, f"{R}/posts/2026-12-04/medportugal-1", "MEDPORTUGAL.PT", MED)
    print("ok")
