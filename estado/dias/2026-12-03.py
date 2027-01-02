"""Plano 100 mil, semana 3 recomeçada (29/11 a 05/12), dia 5: 03/12/2026, quinta-feira.
Grade do topo do PLAYBOOK (diagnóstico de 29/11, 7 posts). Testes do dia: T4 (10:30) + T1 (22:15; T6 pedia fotos novas e não há).
10:30 T4 pergunta de comentário fácil (atendimentos de novembro) · 12:40 vencedor: farda, cama e barba (item 10, gancho
livre hoje; molde @twobrainbusiness "Golden Hour") · 14:20 vencedor REMODELADO do 01/12 14:20 ("Os meus filhos estão no
Brasil", 77 de alcance e 185 views, o melhor carrossel da semana): mesma estrutura (rosto na capa + fatos de vida + conta
mínima), trecho novo (item 17, o clube a 60 € por noite, livre hoje), exemplo novo (barbearia), CTA envio ·
17:40 valor híbrido: perfil no Google (molde WebPT, Matt Berger) · 19:10 legenda: desconto (molde AFPA, 5 respostas ao
pedido de desconto) · 20:30 CONEXÃO (quinta): o conselho do meu pai (item 6, trecho do pai; o 13º só como apoio) ·
22:15 T1 "Segue" (3ª vez).
Sem material novo no Drive (prova-social, clonar-ia, referencias-99hud, repost-modocaverna): sem repost, sem IA.
Indicação: 0 de 7 posts. Mentoria pelo nome: nenhum post do feed (só o roteiro 5).
CTA: 10:30 comentário · 12:40 salvar · 14:20 envio · 17:40 salvar · 19:10 comentário · 20:30 envio · 22:15 comentário.
"""
import json, os, subprocess, shutil, sys
R = "/home/claude/carrosseis"
S = "/tmp/claude-0/-home-claude-carrosseis/b7643d53-ecc6-5b61-b106-1300229132f1/scratchpad"
DIA = "2026-12-03"
D = lambda x: f"/tmp/d03/{x}.jpg"
P = lambda x: f"/tmp/px03/pexels-{x}.jpg"
FL = lambda x: f"{R}/assets/fotos-liuri/{x}"

# 1) 10:30 T4, valor pilar 4 (saber o próprio número), CTA = COMENTÁRIO + CLIENTES
t4 = {"slides": [
  {"tipo": "foto", "foto": D("img0246"), "foco_y": 0.5, "grande": True, "arraste": True,
   "faixa": "RESPONDA SÓ O NÚMERO", "texto": "QUANTOS ATENDIMENTOS O SEU NEGÓCIO FEZ EM NOVEMBRO?"},
  {"tipo": "foto", "foto": D("h47"), "foco_y": 0.2, "faixa": "EU COMEÇO",
   "texto": "OUTUBRO, NA MASSAGEM: 39 ATENDIMENTOS.", "destaque": "6.965 € NO MÊS."},
  {"tipo": "branco", "blocos": [["h", "COMENTE O NÚMERO E A PALAVRA CLIENTES."], ["esp", 8],
   ["n", "Exemplo: \"42 CLIENTES\". Eu respondo cada comentário e te chamo no direct."],
   ["n", "Se você não sabe esse número de cabeça, é por ele que dezembro começa."]]},
]}

# 2) 12:40 VENCEDOR, farda, cama e barba (item 10), conexão pilar 6 + lição pilar 1, CTA = SALVAR + CLIENTES
farda = {"slides": [
  {"tipo": "foto", "foto": D("img5032-crop"), "foco_y": 0.02, "grande": True, "arraste": True,
   "faixa": "O QUE A FARDA ME ENSINOU",
   "texto": "NA AERONÁUTICA EU FAZIA A CAMA E A BARBA TODO DIA. NO NEGÓCIO PARADO, NINGUÉM FAZ A PARTE CHATA."},
  {"tipo": "foto", "foto": D("h11"), "foco_y": 0.15, "faixa": "AOS 18 ANOS",
   "texto": "ENTREI NA AERONÁUTICA.", "destaque": "MUITO GRITO, MUITA CORRERIA E TROCA DE FARDA."},
  {"tipo": "foto", "foto": P("32895225"), "foco_y": 0.5, "faixa": "TODO DIA",
   "texto": "A CAMA PERFEITA.", "destaque": "SEM EXCEÇÃO."},
  {"tipo": "foto", "foto": P("6336662"), "foco_y": 0.45, "faixa": "TODO DIA",
   "texto": "ENGRAXAR A BOTA E FAZER A BARBA.", "destaque": "FOI ALI QUE EU APRENDI A SER DISCIPLINADO."},
  {"tipo": "foto", "foto": D("h41"), "foco_y": 0.3, "faixa": "O QUE EU ENTENDI DEPOIS",
   "texto": "DISCIPLINA É A TAREFA CHATA, REPETIDA.", "destaque": "NO NEGÓCIO, A TAREFA CHATA É A QUE TRAZ CLIENTE."},
  {"tipo": "branco", "blocos": [
   ["h", "UMA TAREFA DE VENDA POR DIA, ANTES DO PRIMEIRO CLIENTE."], ["esp", 8],
   ["n", "Segunda: 5 mensagens para quem sumiu. Terça: 1 post com o preço e o que inclui. Quarta: responder todo o direct. Quinta: pedir 2 avaliações. Sexta: contar quantos clientes novos entraram."],
   ["n", "Exemplo ilustrativo de um personal: 15 minutos às 6h, antes do primeiro aluno, todos os dias da semana que vem."]]},
  {"tipo": "foto", "foto": D("img9513"), "foco_y": 0.3, "faixa": "SALVE E COMECE SEGUNDA",
   "texto": "A TAREFA DE SEXTA É A QUE QUASE NINGUÉM FAZ.", "destaque": "COMENTE CLIENTES QUE EU TE CHAMO NO DIRECT."},
]}

# 3) 14:20 VENCEDOR REMODELADO (01/12 14:20), o clube (item 17 + item 18 de apoio), conexão pilar 5 + lição pilar 4,
#    CTA = ENVIO + CLIENTES
clube = {"slides": [
  {"tipo": "foto", "foto": D("img9571-crop"), "foco_y": 0.35, "grande": True, "arraste": True,
   "faixa": "LISBOA, FIM DE SEMANA",
   "texto": "EU SAÍA DO RESTAURANTE À MEIA-NOITE E TRABALHAVA NUM CLUBE ATÉ AS 8 DA MANHÃ. 60 € POR NOITE."},
  {"tipo": "foto", "foto": D("h73"), "foco_y": 0.35, "faixa": "LISBOA, MEIA-NOITE",
   "texto": "12 HORAS NO RESTAURANTE.", "destaque": "NO FIM DE SEMANA, O DIA AINDA NÃO TINHA ACABADO."},
  {"tipo": "foto", "foto": P("29557951"), "foco_y": 0.45, "faixa": "A CONTA DO MÊS",
   "texto": "EU PRECISAVA DE 800 A 900 € PARA VIVER.", "destaque": "O RESTAURANTE ME PAGAVA 700 €."},
  {"tipo": "foto", "foto": P("3253734"), "foco_y": 0.5, "faixa": "O EXTRA",
   "texto": "UM CLUBE, DA MEIA-NOITE ÀS 8 DA MANHÃ.", "destaque": "60 € POR NOITE."},
  {"tipo": "foto", "foto": D("h72"), "foco_y": 0.45, "faixa": "O QUE EU TINHA",
   "texto": "EU SABIA EXATAMENTE QUANTO FALTAVA.", "destaque": "O DONO PARADO QUASE NUNCA SABE."},
  {"tipo": "branco", "blocos": [
   ["h", "DESCUBRA HOJE O SEU NÚMERO MÍNIMO."], ["esp", 8],
   ["n", "Some o que a casa e o negócio custam por mês. Divida pelo que sobra de cada cliente. O resultado é quantos clientes você precisa só para a conta fechar."],
   ["n", "Exemplo ilustrativo de uma barbearia: 3.000 € de custos ÷ 15 € que sobram por corte = 200 cortes no mês. Quase 8 por dia, em 26 dias."]]},
  {"tipo": "foto", "foto": D("img0252"), "foco_y": 0.5, "faixa": "ENVIE PARA QUEM TRABALHA DOBRADO",
   "texto": "E AINDA NÃO SABE O PRÓPRIO NÚMERO.", "destaque": "COMENTE CLIENTES QUE EU TE CHAMO NO DIRECT."},
]}

# 4) 17:40 VALOR HÍBRIDO, pilar 1, CTA = SALVAR + CLIENTES (molde WebPT, "10 Google My Business tips", Matt Berger)
google = {"slides": [
  {"tipo": "foto", "foto": D("img0116"), "foco_y": 0.55, "grande": True, "arraste": True,
   "faixa": "PERSONAL, FISIO, BARBEARIA",
   "texto": "PROCURE \"FISIOTERAPEUTA PERTO DE MIM\". SE VOCÊ NÃO APARECE, O CLIENTE MARCA COM OUTRO."},
  {"tipo": "foto", "foto": P("9795002"), "foco_y": 0.45, "faixa": "O QUE EU VEJO",
   "texto": "EU CRIO SITES PARA CLIENTES. MUITO NEGÓCIO BOM NÃO TEM NEM O HORÁRIO NO GOOGLE.",
   "destaque": "QUEM PROCURA NO MAPA NÃO ABRE O SEU INSTAGRAM PRIMEIRO."},
  {"tipo": "branco", "blocos": [["t", "PASSO 1"], ["h", "CRIE OU REIVINDIQUE O PERFIL"], ["esp", 8],
   ["n", "Entre em business.google.com com o e-mail do negócio. É gratuito."],
   ["n", "Escolha 1 categoria principal certa: \"Fisioterapeuta\", \"Personal trainer\", \"Barbearia\"."]]},
  {"tipo": "branco", "blocos": [["t", "PASSO 2"], ["h", "HORÁRIO, TELEFONE E WHATSAPP"], ["esp", 8],
   ["n", "Preencha o horário de dezembro, com os feriados."],
   ["n", "Nome, morada e telefone iguais aos do Instagram e do site."]]},
  {"tipo": "branco", "blocos": [["t", "PASSO 3"], ["h", "10 FOTOS REAIS"], ["esp", 8],
   ["n", "Fachada, recepção, você atendendo e o espaço por dentro."],
   ["n", "Exemplo ilustrativo de uma academia: a entrada, a área de pesos às 7h e o professor corrigindo um aluno (com autorização)."]]},
  {"tipo": "branco", "blocos": [["t", "PASSO 4"], ["h", "PEÇA 2 AVALIAÇÕES POR SEMANA"], ["esp", 8],
   ["n", "Copie: \"Oi, [nome]! Posso te pedir um favor de 1 minuto? Conta no Google como foi a sua sessão: [link]. Ajuda quem está procurando.\""],
   ["n", "Responda todas, inclusive a ruim."]]},
  {"tipo": "foto", "foto": FL("selfie-sem-camisa-serio.jpg"), "foco_y": 0.3, "faixa": "SALVE PARA FAZER HOJE",
   "texto": "LEVA MENOS DE 1 HORA.", "destaque": "COMENTE CLIENTES QUE EU OLHO O SEU PERFIL NO GOOGLE."},
]}

# 5) 19:10 LEGENDA, bandeira falada, pilar 3, CTA = COMENTÁRIO + CLIENTES (molde AFPA, "5 Ways to Respond When Your
#    Client Asks for a Discount", 09/05/2023)
legenda = {"slides": [
 {"fotos": [D("h60"), P("6809656")], "foco": [0.3, 0.5], "textos": ["Eu acho que quem pede desconto", "ainda não entendeu o que vai receber."]},
 {"fotos": [FL("mma-equipe-treino.jpg"), D("img1503")], "foco": [0.4, 0.5], "textos": ["Baixar o preço não resolve isso.", "Só diminui o que sobra para você."]},
 {"fotos": [D("h09"), P("4854267")], "foco": [0.5, 0.35], "textos": ["O aluno pede 10% no plano do personal.", "Ele está comparando com a academia."]},
 {"fotos": [D("h12-editada"), P("20860620")], "foco": [0.6, 0.45], "textos": ["O paciente pergunta se a fisio faz por menos.", "Ele não sabe quantas sessões vai precisar."]},
 {"fotos": [D("h13"), P("4625648")], "foco": [0.35, 0.35], "textos": ["O cliente pede desconto no corte.", "Ele acha que está pagando só a tesoura."]},
 {"fotos": [D("h43"), P("5239804")], "foco": [0.35, 0.5], "textos": ["Pergunte antes: o que te faz achar caro?", "A resposta mostra o que faltou explicar."]},
 {"fotos": [D("h44"), P("40219053")], "foco": [0.45, 0.4], "textos": ["Depois, acrescente algo que custa pouco.", "Avaliação no mês, plano para casa, barba junto."]},
 {"fotos": [FL("carro-painel-rua.jpg"), P("3998415")], "foco": [0.5, 0.35], "textos": ["Comente CLIENTES", "e a sua resposta a quem pede desconto."]},
]}

# 6) 20:30 CONEXÃO (quinta), o conselho do meu pai (item 6 + item 9), conexão pilar 6 + lição pilar 2, CTA = ENVIO
pai = {"slides": [
  {"tipo": "foto", "foto": D("img9333-crop"), "foco_y": 0.25, "grande": True, "arraste": True,
   "faixa": "O CONSELHO QUE EU SEGUI",
   "texto": "O MEU PAI SEMPRE ME ACONSELHOU A AERONÁUTICA. AOS 18 ANOS, EU OUVI."},
  {"tipo": "foto", "foto": D("h33"), "foco_y": 0.3, "faixa": "O ALISTAMENTO",
   "texto": "NO DIA DO ALISTAMENTO, EU DISSE QUE QUERIA SERVIR.", "destaque": "ALISTAR ERA OBRIGATÓRIO. SERVIR FOI ESCOLHA MINHA."},
  {"tipo": "foto", "foto": D("h59"), "foco_y": 0.6, "faixa": "OS TESTES",
   "texto": "PASSEI NOS TESTES FÍSICOS EM 13º.", "destaque": "PASSEI NOS MÉDICOS. ENTREI."},
  {"tipo": "foto", "foto": D("h21-editada"), "foco_y": 0.2, "faixa": "DEPOIS DA FARDA",
   "texto": "ALI EU APRENDI DISCIPLINA.", "destaque": "E PASSEI A GANHAR SALÁRIOS MELHORES."},
  {"tipo": "foto", "foto": P("5015407"), "foco_y": 0.4, "faixa": "O QUE EU VEJO HOJE",
   "texto": "O DONO PARADO DECIDE TUDO SOZINHO.", "destaque": "PREÇO, ANÚNCIO, OFERTA. SEM PERGUNTAR A QUEM JÁ FEZ."},
  {"tipo": "branco", "blocos": [
   ["h", "ANTES DE DECIDIR SOZINHO, PERGUNTE A QUEM ESTÁ 2 PASSOS À FRENTE."], ["esp", 8],
   ["n", "Escolha 1 pessoa do mesmo ramo, em outra cidade, que fatura mais do que você. Mande 1 pergunta só, curta e específica."],
   ["n", "Exemplo ilustrativo de um personal: \"Você cobra a avaliação física à parte ou inclui no plano mensal?\""]]},
  {"tipo": "foto", "foto": D("h68"), "foco_y": 0.55, "faixa": "ENVIE PARA QUEM DECIDE TUDO SOZINHO",
   "texto": "E COMENTE CLIENTES.", "destaque": "EU TE CHAMO NO DIRECT."},
]}

# 7) 22:15 T1 "Segue @liurialves" (3ª vez), conexão pilar 6, CTA = COMENTÁRIO + CLIENTES
segue = {"slides": [
  {"tipo": "foto", "foto": D("h49"), "foco_y": 0.15, "grande": True, "arraste": True,
   "faixa": "PERSONAL, FISIO, BARBEIRO",
   "texto": "SEGUE @LIURIALVES SE VOCÊ ESTÁ HÁ MESES NO MESMO FATURAMENTO."},
  {"tipo": "foto", "foto": D("h46"), "foco_y": 0.3, "faixa": "POR QUE EU",
   "texto": "EU JÁ QUEBREI UMA LOJA. EM 2026, NA MASSAGEM, SAÍ DE 1.500 € PARA 7.000 € POR MÊS.",
   "destaque": "COMENTE CLIENTES QUE EU TE CHAMO NO DIRECT."},
]}

LEGENDAS = {
 1: """Quantos atendimentos o seu negócio fez em novembro? Responda só o número.

Eu começo: em outubro, na massagem, foram 39 atendimentos e 6.965 € no mês.

Se você não sabe esse número de cabeça, é por ele que dezembro começa. Sem ele não dá para saber se o mês foi bom ou ruim.

🔻 Comente o número e a palavra CLIENTES. Exemplo: "42 CLIENTES". Eu respondo cada comentário e te chamo no direct.

#donodenegocio #personaltrainer #fisioterapia #barbearia #academia""",
 2: """Na Aeronáutica eu fazia a cama e a barba todo dia. No negócio parado, ninguém faz a parte chata.

Entrei aos 18 anos. Muito grito, muita correria, troca de farda. Todo dia: cama perfeita, bota engraxada, barba feita. Foi ali que eu aprendi a ser disciplinado.

O que eu entendi depois: disciplina é a tarefa chata, repetida. No negócio, a tarefa chata é a que traz cliente.

Uma tarefa de venda por dia, antes do primeiro cliente:
Segunda: 5 mensagens para quem sumiu.
Terça: 1 post com o preço e o que inclui.
Quarta: responder todo o direct.
Quinta: pedir 2 avaliações.
Sexta: contar quantos clientes novos entraram.

Exemplo ilustrativo de um personal: 15 minutos às 6h, antes do primeiro aluno, todos os dias da semana que vem.

🔻 Salve e comece segunda. E comente CLIENTES que eu te chamo no direct.

Fotos da Aeronáutica: Robério Castro Fotografia.

#disciplina #donodenegocio #personaltrainer #academia #historiareal""",
 3: """Eu saía do restaurante à meia-noite e trabalhava num clube até as 8 da manhã. 60 € por noite.

Era Lisboa, nos primeiros anos. Eu fazia 12 horas no restaurante. No fim de semana, o dia ainda não tinha acabado.

A conta era simples: eu precisava de 800 a 900 € por mês para viver e o restaurante me pagava 700 €. Eu sabia exatamente quanto faltava.

O dono parado quase nunca sabe. Trabalha dobrado sem saber quantos clientes precisa só para a conta fechar.

Descubra hoje o seu número mínimo: some o que a casa e o negócio custam por mês e divida pelo que sobra de cada cliente.

Exemplo ilustrativo de uma barbearia: 3.000 € de custos ÷ 15 € que sobram por corte = 200 cortes no mês. Quase 8 por dia, em 26 dias.

🔻 Envie para quem trabalha dobrado e ainda não sabe o próprio número. E comente CLIENTES que eu te chamo no direct.

#brasileirosemportugal #historiareal #donodenegocio #barbearia #gestaofinanceira""",
 4: """Comente CLIENTES que eu olho o seu perfil no Google.

Procure "fisioterapeuta perto de mim" na sua cidade. Se você não aparece, o cliente marca com outro.

Eu crio sites para clientes, e muito negócio bom não tem nem o horário no Google. Quem procura no mapa não abre o seu Instagram primeiro.

Os 4 passos (menos de 1 hora):
1. Crie ou reivindique o perfil em business.google.com, com o e-mail do negócio. É gratuito. Escolha 1 categoria principal certa: "Fisioterapeuta", "Personal trainer", "Barbearia".
2. Preencha horário (o de dezembro, com os feriados), telefone e WhatsApp. Nome, morada e telefone iguais aos do Instagram e do site.
3. Suba 10 fotos reais: fachada, recepção, você atendendo e o espaço por dentro. Exemplo ilustrativo de uma academia: a entrada, a área de pesos às 7h e o professor corrigindo um aluno (com autorização).
4. Peça 2 avaliações por semana. Copie: "Oi, [nome]! Posso te pedir um favor de 1 minuto? Conta no Google como foi a sua sessão: [link]. Ajuda quem está procurando." Responda todas, inclusive a ruim.

🔻 Salve para fazer hoje. E comente CLIENTES que eu olho o seu perfil no Google e te digo no direct o que falta.

#googlemeunegocio #fisioterapia #personaltrainer #barbearia #donodenegocio""",
 5: """Eu acho que quem pede desconto ainda não entendeu o que vai receber.

Baixar o preço não resolve isso. Só diminui o que sobra para você.

O aluno pede 10% no plano do personal porque está comparando com a academia. O paciente pergunta se a fisio faz por menos porque não sabe quantas sessões vai precisar. O cliente pede desconto no corte porque acha que está pagando só a tesoura.

Pergunte antes: "o que te faz achar caro?". A resposta mostra o que faltou explicar. Depois, acrescente algo que custa pouco para você: uma avaliação no mês, um plano para fazer em casa, a barba junto.

🔻 Comente CLIENTES e a sua resposta a quem pede desconto. Eu te chamo no direct.

Fotos da Aeronáutica: Robério Castro Fotografia.

#personaltrainer #fisioterapia #barbearia #academia #precificacao""",
 6: """O meu pai sempre me aconselhou a Aeronáutica. Aos 18 anos, eu ouvi.

No dia do alistamento, eu disse que queria servir. Alistar era obrigatório. Servir foi escolha minha. Passei nos testes físicos em 13º, passei nos médicos e entrei. Ali eu aprendi disciplina e passei a ganhar salários melhores.

O que eu vejo hoje: o dono parado decide tudo sozinho. Preço, anúncio, oferta. Sem perguntar a quem já fez.

Antes de decidir sozinho, pergunte a quem está 2 passos à frente. Escolha 1 pessoa do mesmo ramo, em outra cidade, que fatura mais do que você. Mande 1 pergunta só, curta e específica.

Exemplo ilustrativo de um personal: "Você cobra a avaliação física à parte ou inclui no plano mensal?"

🔻 Envie para quem decide tudo sozinho. E comente CLIENTES que eu te chamo no direct.

Fotos da Aeronáutica: Robério Castro Fotografia.

#paiefilho #disciplina #donodenegocio #personaltrainer #historiareal""",
 7: """Segue @liurialves se você está há meses no mesmo faturamento.

Eu já quebrei uma loja de moda praia por misturar a conta da empresa com a de casa. Em 2026, na massagem, saí de 1.500 € para 7.000 € por mês, fazendo eu mesmo o conteúdo, os anúncios e o atendimento.

Aqui eu mostro o que eu faço, com número, para personal, fisio, academia e barbearia.

🔻 Comente CLIENTES que eu te chamo no direct.

#donodenegocio #personaltrainer #fisioterapia #barbearia #brasileirosemportugal""",
}


def run(cfg, out, script="render_faixa.py"):
    p = f"{S}/cfg-{DIA}-{os.path.basename(out)}.json"
    json.dump(cfg, open(p, "w"), ensure_ascii=False, indent=1)
    r = subprocess.run(["python3", f"{R}/scripts/{script}", p, out], capture_output=True, text=True)
    if r.returncode:
        print(r.stdout, r.stderr); raise SystemExit(1)


if __name__ == "__main__":
    os.makedirs(S, exist_ok=True)
    O = lambda n: f"{R}/posts/{DIA}/liurialves-{n}"
    for n in range(1, 8):
        if os.path.isdir(O(n)): shutil.rmtree(O(n))
    run(t4, O(1)); run(farda, O(2)); run(clube, O(3)); run(google, O(4))
    run(legenda, O(5), "render_legenda.py")
    run(pai, O(6)); run(segue, O(7))
    json.dump(LEGENDAS, open(f"{S}/legendas-{DIA}.json", "w"), ensure_ascii=False, indent=1)
    print("ok")
