"""Plano 100 mil, semana 3 recomeçada (29/11 a 05/12), dia 2: 30/11/2026, segunda-feira.
Grade do topo do PLAYBOOK (diagnóstico de 29/11, 7 posts): 10:30 T1 · 12:40 vencedor · 14:20 vencedor (T5 pai) ·
17:40 valor híbrido · 19:10 legenda · 20:30 PROVA (segunda) · 22:15 T4.
Sem material novo no Drive (prova-social, clonar-ia, referencias-99hud, repost-modocaverna): sem repost, sem post de IA.
Fotos: só do Liuri (sem a ex-esposa: a 78 ficou de fora por ter mulher ao fundo), nenhum frame de vídeo; filhos só nas fatias
internas do 14:20. Indicação: 0 de 7 posts. Mentoria pelo nome: só no 20:30.
CTA (rodízio sobre 29/11, todos terminam em "Comente CLIENTES"):
10:30 envio · 12:40 salvar · 14:20 comentário · 17:40 envio · 19:10 envio · 20:30 salvar · 22:15 comentário (T4 é comentário por natureza).
1) 10:30 FAIXA, T1 "Segue @liurialves" (2 slides). REMODELADO de liurialves:6b03637f85df24fe15229f53 (Reel "Segue @liurialves").
2) 12:40 FAIXA, conexão, pilar 5: "Sou massagista. Por que você ouviria o que eu digo sobre negócio?" (ideia 23 do Dream Buyer).
3) 14:20 FAIXA, conexão T5 pai, pilar 6 (lição pilar 4): os filhos no Brasil (fila nº 2).
4) 17:40 FAIXA, valor híbrido, pilar 1: o personal que posta todo dia e tem a agenda vazia (ideia 11) com os prints dos anúncios.
5) 19:10 LEGENDA, bandeira falada, pilar 2: ser bom no que faz não enche a agenda (ideia 3).
6) 20:30 FAIXA, PROVA, pilar 5/4: despesa da massagem 428 € (fev) → 161 € (out), planilha consultada em 30/11.
7) 22:15 FAIXA, T4 (3 slides): "Quanto o seu negócio faturou em novembro? Responda só o número."
"""
import json, os, subprocess
R = "/home/claude/carrosseis"
S = "/tmp/claude-0/-home-claude-carrosseis/a96d8668-206f-5f49-86a5-2b3cd7d090b4/scratchpad"
DIA = "2026-11-30"
D = lambda x: f"/tmp/d30/{x}.jpg"           # fotos do Drive baixadas nesta execução (nunca vão inteiras para o repositório)
P = lambda x: f"/tmp/px30/pexels-{x}.jpg"
PR = lambda x: f"/tmp/d30/prova-{x}.png"

# 1) 10:30 T1, CTA = ENVIO + CLIENTES
segue = {"slides": [
  {"tipo": "foto", "foto": D("img9331"), "foco_y": 0.25, "grande": True, "arraste": True, "faixa": "PERSONAL, FISIO E BARBEARIA",
   "texto": "SEGUE @LIURIALVES SE VOCÊ É PERSONAL, FISIO OU BARBEIRO E O MÊS NÃO FECHA."},
  {"tipo": "foto", "foto": D("img9544"), "foco_y": 0.3, "faixa": "POR QUE SEGUIR",
   "texto": "EM 2026, NA MASSAGEM, SAÍ DE 1.500 € PARA 7.000 € POR MÊS FAZENDO SOZINHO CONTEÚDO, ANÚNCIOS E ATENDIMENTO.",
   "destaque": "ENVIE PARA QUEM PRECISA E COMENTE CLIENTES."},
]}

# 2) 12:40 CONEXÃO, CTA = SALVAR + CLIENTES
massagista = {"slides": [
  {"tipo": "foto", "foto": D("img0631-crop"), "foco_y": 0.3, "grande": True, "arraste": True, "faixa": "DEZ ANOS DE MASSAGEM",
   "texto": "SOU MASSAGISTA. POR QUE VOCÊ OUVIRIA O QUE EU DIGO SOBRE NEGÓCIO?"},
  {"tipo": "foto", "foto": D("img0291"), "foco_y": 0.3, "faixa": "A PERGUNTA É JUSTA",
   "texto": "FIZ O CURSO DE MASSAGEM EM 2017, JUNTO COM A AERONÁUTICA.", "destaque": "EM PORTUGAL, ELA FICOU ANOS PARADA."},
  {"tipo": "foto", "foto": P("36200256"), "foco_y": 0.4, "faixa": "NO TEMPO DE MILITAR",
   "texto": "ABRI UMA LOJA DE MODA PRAIA COM 10 A 12 MIL REAIS.", "destaque": "QUEBROU NA COVID. A CONTA DA LOJA ERA A MESMA DA MINHA CASA."},
  {"tipo": "foto", "foto": D("h70"), "foco_y": 0.35, "faixa": "EM PORTUGAL",
   "texto": "RESTAURANTE, CLUBE E UBER.", "destaque": "NO RESTAURANTE, VIREI SUBGERENTE EM 6 MESES."},
  {"tipo": "foto", "foto": P("3584998"), "foco_y": 0.45, "faixa": "EM 2026",
   "texto": "JUNTEI A MASSAGEM COM O QUE EU SABIA DE SITE E MARKETING.", "destaque": "E CONSTRUÍ DUAS PLATAFORMAS DO ZERO."},
  {"tipo": "foto", "foto": P("9268042"), "foco_y": 0.45, "faixa": "HOJE",
   "texto": "A LISBOA MASSAGEM TEM MAIS DE 90 TERAPEUTAS.", "destaque": "NA MASSAGEM, SAÍ DE 1.500 € PARA 7.000 € POR MÊS."},
  {"tipo": "branco", "blocos": [
   ["h", "O SEU CLIENTE FAZ A MESMA PERGUNTA SOBRE VOCÊ."], ["esp", 8],
   ["n", "Antes de pagar, ele procura prova. Hoje, em 30 minutos, coloque 3 nos destaques do perfil: um número do seu trabalho, um antes e depois e a fala de um cliente (com autorização)."],
   ["n", "Exemplo ilustrativo de uma fisio: \"Em 6 semanas, o Rui voltou a correr 5 km sem dor\", com o print da mensagem dele."]]},
  {"tipo": "foto", "foto": D("s223c1e7a"), "foco_y": 0.35, "faixa": "SALVE PARA MONTAR AS SUAS 3 PROVAS",
   "texto": "E COMENTE CLIENTES. EU TE CHAMO NO DIRECT.", "destaque": "QUAL É A SUA MELHOR PROVA HOJE?"},
]}

# 3) 14:20 CONEXÃO (pai que empreende), CTA = COMENTÁRIO + CLIENTES
filhos = {"slides": [
  {"tipo": "foto", "foto": D("e9becff7-crop"), "foco_y": 0.9, "grande": True, "arraste": True, "faixa": "PAI DE DOIS, EM LISBOA",
   "texto": "OS MEUS FILHOS ESTÃO NO BRASIL HÁ MESES. EU VOU BUSCÁ-LOS."},
  {"tipo": "foto", "foto": D("h04"), "foco_y": 0.25, "faixa": "O PRIMEIRO",
   "texto": "O MEU PRIMEIRO FILHO NASCEU QUANDO EU AINDA VESTIA A FARDA."},
  {"tipo": "foto", "foto": D("h73"), "foco_y": 0.4, "faixa": "PORTUGAL",
   "texto": "EU VIM NA FRENTE, SOZINHO, COM 300 €.", "destaque": "ELES CHEGARAM 3 MESES DEPOIS."},
  {"tipo": "foto", "foto": P("37307504"), "foco_y": 0.5, "faixa": "O PRIMEIRO ANO",
   "texto": "MORÁVAMOS TODOS NUM QUARTO SÓ.", "destaque": "O SEGUNDO FILHO QUASE NASCEU NUM CAFÉ AO LADO."},
  {"tipo": "foto", "foto": D("h62"), "foco_y": 0.3, "faixa": "DEPOIS",
   "texto": "JUNTAMOS DINHEIRO E MUDAMOS PARA UMA CASA.", "destaque": "AQUELE FOI O ANO MAIS DIFÍCIL DA NOSSA VIDA."},
  {"tipo": "foto", "foto": D("img9607"), "foco_y": 0.3, "faixa": "HOJE",
   "texto": "TENHO RESERVA DE EMERGÊNCIA E NÃO OLHO O PREÇO NO SUPERMERCADO.", "destaque": "E ESTOU CONSTRUINDO PATRIMÔNIO."},
  {"tipo": "branco", "blocos": [
   ["h", "FAÇA A CONTA DA CASA PRIMEIRO."], ["esp", 8],
   ["n", "Some aluguel, comida, escola, carro e contas da casa. Divida pelo que sobra de cada cliente depois das despesas do negócio."],
   ["n", "Exemplo ilustrativo de um personal: a casa custa 2.400 € por mês. Cada aluno no plano mensal deixa 120 €. São 20 alunos só para a casa fechar. Esse é o seu número mínimo, antes de qualquer meta."]]},
  {"tipo": "foto", "foto": D("h72"), "foco_y": 0.45, "faixa": "COMENTE CLIENTES",
   "texto": "E O SEU NÚMERO MÍNIMO. EU TE CHAMO NO DIRECT.", "destaque": "QUANTOS CLIENTES PAGAM A SUA CASA?"},
]}

# 4) 17:40 VALOR HÍBRIDO, CTA = ENVIO + CLIENTES
agenda = {"slides": [
  {"tipo": "foto", "foto": D("img9334"), "foco_y": 0.3, "grande": True, "arraste": True,
   "faixa": "PERSONAL, ACADEMIA, FISIO, BARBEARIA", "texto": "O PERSONAL QUE POSTA TODO DIA E TEM A AGENDA VAZIA."},
  {"tipo": "foto", "foto": PR("3061"), "foco_y": 0.3, "faixa": "O QUE EU JÁ ERREI",
   "texto": "O MEU ANÚNCIO DE VENDAS GASTOU 30,61 €.", "destaque": "6.345 PESSOAS VIRAM. ZERO COMPRAS."},
  {"tipo": "foto", "foto": PR("219"), "foco_y": 0.33, "faixa": "O QUE EU MUDEI",
   "texto": "OUTRO ANÚNCIO, COM UM PEDIDO SÓ: ME LIGA.", "destaque": "16,81 €. 219 TOQUES NO BOTÃO DE LIGAR."},
  {"tipo": "branco", "blocos": [["t", "PASSO 1"], ["h", "A BIO DIZ O QUE FAZER"], ["esp", 8],
   ["n", "Para quem é, onde fica e qual é o próximo passo."],
   ["n", "Exemplo ilustrativo de um personal: \"Treino para quem passou dos 35 e quer voltar do zero. Lisboa, Alvalade. Comente AVALIAÇÃO em qualquer post.\""]]},
  {"tipo": "branco", "blocos": [["t", "PASSO 2"], ["h", "1 POST EM CADA 3 FAZ UM CONVITE"], ["esp", 8],
   ["n", "O treino do aluno mostra que você é bom. O convite diz o que a pessoa faz agora."],
   ["n", "Copie no fim da legenda: \"Tenho 3 vagas para avaliação em dezembro. Comente AVALIAÇÃO que eu te chamo.\""]]},
  {"tipo": "branco", "blocos": [["t", "PASSO 3"], ["h", "RESPOSTA EM ATÉ 5 MINUTOS"], ["esp", 8],
   ["n", "Deixe esta mensagem nas respostas rápidas do WhatsApp Business:"],
   ["n", "\"Oi, [nome]! Vi o seu comentário. Me conta duas coisas: qual é o seu objetivo e que horário você consegue treinar?\""]]},
  {"tipo": "branco", "blocos": [["t", "PASSO 4"], ["h", "DUAS OPÇÕES DE HORÁRIO"], ["esp", 8],
   ["n", "Depois da resposta, nada de mandar tabela de preço. Copie: \"Tenho terça às 7h ou quinta às 19h para a sua avaliação. Qual fica melhor?\""],
   ["n", "O preço e o plano você apresenta na avaliação, olho no olho."]]},
  {"tipo": "foto", "foto": D("img9333"), "foco_y": 0.35, "faixa": "ENVIE PARA O PERSONAL QUE POSTA E NÃO VENDE",
   "texto": "E COMENTE CLIENTES. EU TE CHAMO NO DIRECT.", "destaque": "QUANTOS DOS SEUS POSTS FAZEM UM CONVITE?"},
]}

# 5) 19:10 LEGENDA, bandeira falada, CTA = ENVIO + CLIENTES (rosto do Liuri em pelo menos 1 das 2 fotos)
legenda = {"slides": [
 {"fotos": [D("img0069"), P("17709269")], "foco": [0.25, 0.5], "textos": ["Eu acho que ser bom no que faz", "não enche a agenda."]},
 {"fotos": [D("h40"), P("8611297")], "foco": [0.35, 0.5], "textos": ["O melhor personal da rua", "pode ter horário vago às 7h."]},
 {"fotos": [D("h05"), P("7186312")], "foco": [0.35, 0.5], "textos": ["A fisio que resolve a dor de todo mundo", "pode passar a tarde esperando mensagem."]},
 {"fotos": [D("img5032"), P("26690125")], "foco": [0.3, 0.5], "textos": ["O barbeiro de mão boa", "pode ter a terça-feira vazia."]},
 {"fotos": [D("h42"), P("7120127")], "foco": [0.4, 0.5], "textos": ["Quem nunca sentou na sua cadeira", "não sabe que você é bom."]},
 {"fotos": [D("h60"), P("28353121")], "foco": [0.3, 0.5], "textos": ["Ele só vê o perfil, a bio", "e quanto tempo você leva para responder."]},
 {"fotos": [D("h54"), P("7441089")], "foco": [0.3, 0.5], "textos": ["Hoje: escreva no perfil 1 resultado", "que você já entregou, com número."]},
 {"fotos": [D("h52"), P("27460957")], "foco": [0.35, 0.5], "textos": ["Envie para quem é bom e está parado", "e comente CLIENTES."]},
]}

# 6) 20:30 PROVA, CTA = SALVAR + CLIENTES
prova = {"slides": [
  {"tipo": "foto", "foto": D("fc0bb5a4-blur"), "foco_y": 0.4, "grande": True, "arraste": True, "faixa": "PROVA · NA MASSAGEM, EM 2026",
   "texto": "EM FEVEREIRO, A MASSAGEM ME CUSTAVA 428 € POR MÊS. EM OUTUBRO, 161 €."},
  {"tipo": "foto", "foto": PR("planilha"), "foco_y": 0.12, "faixa": "A MINHA PLANILHA",
   "texto": "FEVEREIRO: 2.720 € DE RECEITA E 428 € DE DESPESA.", "destaque": "OUTUBRO: 6.965 € DE RECEITA E 161 € DE DESPESA."},
  {"tipo": "foto", "foto": P("7680743"), "foco_y": 0.45, "faixa": "POR ATENDIMENTO",
   "texto": "EM FEVEREIRO, CADA MASSAGEM CARREGAVA 14,27 € DE DESPESA.", "destaque": "EM OUTUBRO, 4,13 €."},
  {"tipo": "foto", "foto": P("29392194"), "foco_y": 0.45, "faixa": "O QUE FICOU",
   "texto": "FEVEREIRO: 2.292 € DE LUCRO EM 30 MASSAGENS.", "destaque": "OUTUBRO: 6.804 € EM 39."},
  {"tipo": "branco", "blocos": [["h", "O QUE OS NÚMEROS MOSTRAM"], ["esp", 8],
   ["n", "A despesa caiu enquanto a receita mais que dobrou. Em outubro, de cada 100 € que entraram, ficaram 97,69 €."],
   ["n", "O conteúdo, os anúncios e o atendimento, eu fiz sozinho."]]},
  {"tipo": "branco", "blocos": [["h", "FAÇA A SUA CONTA EM 15 MINUTOS."], ["esp", 8],
   ["n", "Pegue o último mês. Some tudo o que o negócio pagou para atender: aluguel, produto, app, anúncio, taxa do cartão. Divida pelo número de atendimentos."],
   ["n", "Exemplo ilustrativo de uma barbearia: 900 € de despesa ÷ 150 cortes = 6 € por corte. Com o corte a 18 €, um terço vai embora antes de você receber."]]},
  {"tipo": "foto", "foto": P("7680692"), "foco_y": 0.45, "faixa": "SALVE PARA FAZER A CONTA HOJE",
   "texto": "E COMENTE CLIENTES. EU TE CHAMO NO DIRECT.", "destaque": "QUANTO CUSTA CADA ATENDIMENTO SEU?"},
]}

# 7) 22:15 T4, CTA = COMENTÁRIO + CLIENTES
pergunta = {"slides": [
  {"tipo": "foto", "foto": D("img9332"), "foco_y": 0.3, "grande": True, "arraste": True, "faixa": "RESPONDA SÓ O NÚMERO",
   "texto": "QUANTO O SEU NEGÓCIO FATUROU EM NOVEMBRO?"},
  {"tipo": "foto", "foto": P("5386751"), "foco_y": 0.45, "faixa": "EU COMEÇO",
   "texto": "NA MASSAGEM, OUTUBRO FECHOU EM 6.965 €.", "destaque": "NOVEMBRO AINDA ESTÁ ABERTO."},
  {"tipo": "branco", "blocos": [["h", "COMENTE O NÚMERO E A PALAVRA CLIENTES."], ["esp", 8],
   ["n", "Exemplo: \"2.800 CLIENTES\". Eu respondo cada comentário e te chamo no direct para ver onde está o próximo degrau."],
   ["n", "Se o número for o mesmo de setembro e de outubro, essa conversa é ainda mais importante."]]},
]}

LEGENDAS = {
 1: """Segue @liurialves se você é personal, fisio ou barbeiro e o mês não fecha.

Em 2026, na massagem, eu saí de 1.500 € para 7.000 € por mês. Fiz sozinho o conteúdo, os anúncios e o atendimento.

Aqui eu mostro como fiz, com número e print.

🔻 Envie para o amigo que está no mesmo faturamento há meses. E comente CLIENTES que eu te chamo no direct.

#personaltrainer #fisioterapia #barbearia #donodenegocio #brasileirosemportugal""",
 2: """Sou massagista. Por que você ouviria o que eu digo sobre negócio?

A pergunta é justa. Fiz o curso de massagem em 2017, junto com a Aeronáutica. Em Portugal, ela ficou anos parada.

No tempo de militar, abri uma loja de moda praia com 10 a 12 mil reais. Quebrou na Covid. A conta da loja era a mesma da minha casa, e o dinheiro dela foi para viagens e contas.

Em Portugal trabalhei em restaurante, clube e Uber. No restaurante, virei subgerente em 6 meses.

Em 2026 juntei a massagem com o que eu sabia de site e marketing e construí duas plataformas do zero. A Lisboa Massagem tem mais de 90 terapeutas. Na massagem, saí de 1.500 € para 7.000 € por mês.

O seu cliente faz a mesma pergunta sobre você. Antes de pagar, ele procura prova. Hoje, em 30 minutos, coloque 3 nos destaques: um número do seu trabalho, um antes e depois e a fala de um cliente (com autorização).

Exemplo ilustrativo de uma fisio: "Em 6 semanas, o Rui voltou a correr 5 km sem dor", com o print da mensagem dele.

🔻 Salve para montar as suas 3 provas. E comente CLIENTES que eu te chamo no direct.

Fotos da Aeronáutica: Robério Castro Fotografia.

#massagem #donodenegocio #fisioterapia #personaltrainer #historiareal""",
 3: """Os meus filhos estão no Brasil há meses. Eu vou buscá-los.

O meu primeiro filho nasceu quando eu ainda vestia a farda. Depois eu vim na frente para Portugal, sozinho, com 300 €. Eles chegaram 3 meses depois.

Morávamos todos num quarto só. O segundo filho quase nasceu num café ao lado. Aquele foi o ano mais difícil da nossa vida. Depois juntamos dinheiro e mudamos para uma casa.

Hoje tenho reserva de emergência, não olho o preço no supermercado e estou construindo patrimônio.

Se você tem família, faça a conta da casa antes de qualquer meta. Some aluguel, comida, escola, carro e contas. Divida pelo que sobra de cada cliente depois das despesas do negócio.

Exemplo ilustrativo de um personal: a casa custa 2.400 € por mês e cada aluno no plano mensal deixa 120 €. São 20 alunos só para a casa fechar. Esse é o número mínimo.

🔻 Comente CLIENTES e o seu número mínimo. Eu te chamo no direct.

#paiempreendedor #brasileirosemportugal #donodenegocio #personaltrainer #gestaofinanceira""",
 4: """O personal que posta todo dia e tem a agenda vazia.

Eu já errei nisso. O meu anúncio de vendas gastou 30,61 €, foi visto por 6.345 pessoas e vendeu zero. No anúncio seguinte, o pedido era um só: me liga. Foram 16,81 € e 219 toques no botão de ligar.

O que faltava era dizer à pessoa o que fazer. Os 4 passos para o seu perfil:

1. A bio diz o que fazer. Para quem é, onde fica e o próximo passo. Exemplo ilustrativo: "Treino para quem passou dos 35 e quer voltar do zero. Lisboa, Alvalade. Comente AVALIAÇÃO em qualquer post."
2. 1 post em cada 3 faz um convite. Copie: "Tenho 3 vagas para avaliação em dezembro. Comente AVALIAÇÃO que eu te chamo."
3. Resposta em até 5 minutos, pronta nas respostas rápidas do WhatsApp Business: "Oi, [nome]! Vi o seu comentário. Me conta duas coisas: qual é o seu objetivo e que horário você consegue treinar?"
4. Duas opções de horário, sem tabela de preço: "Tenho terça às 7h ou quinta às 19h para a sua avaliação. Qual fica melhor?" O plano você apresenta na avaliação.

Vale igual para fisio e barbearia: troque a avaliação pela primeira consulta ou pelo primeiro corte.

🔻 Envie para o personal que posta e não vende. E comente CLIENTES que eu te chamo no direct.

#personaltrainer #academia #fisioterapia #instagramparanegocios #donodenegocio""",
 5: """Eu acho que ser bom no que faz não enche a agenda.

O melhor personal da rua pode ter horário vago às 7h. A fisio que resolve a dor de todo mundo pode passar a tarde esperando mensagem. O barbeiro de mão boa pode ter a terça-feira vazia.

Quem nunca sentou na sua cadeira não sabe que você é bom. Ele só vê o perfil, a bio e quanto tempo você leva para responder.

Hoje: escreva no perfil 1 resultado que você já entregou, com número.

🔻 Envie para quem é bom e está parado. E comente CLIENTES que eu te chamo no direct.

#personaltrainer #fisioterapia #barbearia #donodenegocio #agendacheia""",
 6: """Em fevereiro, a massagem me custava 428 € por mês. Em outubro, 161 €.

Os números são da minha planilha de 2026, só da massagem.
Fevereiro: 2.720 € de receita, 428 € de despesa, 2.292 € de lucro, 30 massagens.
Outubro: 6.965 € de receita, 161 € de despesa, 6.804 € de lucro, 39 massagens.

Por atendimento, a despesa caiu de 14,27 € para 4,13 €. Em outubro, de cada 100 € que entraram, ficaram 97,69 €. O conteúdo, os anúncios e o atendimento, eu fiz sozinho.

Faça a sua conta em 15 minutos: pegue o último mês, some tudo o que o negócio pagou para atender (aluguel, produto, app, anúncio, taxa do cartão) e divida pelo número de atendimentos.

Exemplo ilustrativo de uma barbearia: 900 € de despesa ÷ 150 cortes = 6 € por corte. Com o corte a 18 €, um terço vai embora antes de você receber.

Na mentoria, essa conta entra no mês 2, junto com os 4 números que eu olho todo mês: entrou, saiu, sobrou e falta receber.

🔻 Salve para fazer a conta hoje. E comente CLIENTES que eu te chamo no direct.

#prova #gestaofinanceira #donodenegocio #barbearia #brasileirosemportugal""",
 7: """Quanto o seu negócio faturou em novembro? Responda só o número.

Eu começo: na massagem, outubro fechou em 6.965 €. Novembro ainda está aberto.

Comente o número e a palavra CLIENTES (exemplo: "2.800 CLIENTES"). Eu respondo cada comentário e te chamo no direct para ver onde está o próximo degrau.

Se o número for o mesmo de setembro e de outubro, essa conversa é ainda mais importante.

🔻 Comente o seu número e CLIENTES.

#donodenegocio #personaltrainer #fisioterapia #barbearia #faturamento""",
}


def run(cfg, out, script="render_faixa.py"):
    if script == "render_faixa.py":  # "€" nunca fica sozinho na linha
        for sl in cfg["slides"]:
            for k in ("texto", "destaque"):
                if k in sl: sl[k] = sl[k].replace(" €", " €")
    p = f"{S}/cfg-{DIA}-{os.path.basename(out)}.json"
    json.dump(cfg, open(p, "w"), ensure_ascii=False, indent=1)
    r = subprocess.run(["python3", f"{R}/scripts/{script}", p, out], capture_output=True, text=True)
    if r.returncode:
        print(r.stdout, r.stderr); raise SystemExit(1)


if __name__ == "__main__":
    os.makedirs(S, exist_ok=True)
    O = lambda n: f"{R}/posts/{DIA}/liurialves-{n}"
    for n in range(1, 8):
        if os.path.isdir(O(n)):
            for f in os.listdir(O(n)): os.remove(os.path.join(O(n), f))
    run(segue, O(1)); run(massagista, O(2)); run(filhos, O(3)); run(agenda, O(4))
    run(legenda, O(5), "render_legenda.py")
    run(prova, O(6)); run(pergunta, O(7))
    json.dump(LEGENDAS, open(f"{S}/legendas-{DIA}.json", "w"), ensure_ascii=False, indent=1)
    print("ok")
