"""Plano 100 mil, semana 6 do PDF (escala do vencedor, dia 2), 29/11/2026, domingo. Dia 23 do "Plano de 30 dias".
Grade do playbook (ajustes de 10/11, 16/11, 19/11 e 23/11 prevalecem sobre a tarefa agendada): 7 posts, sem post de IA.
Domingo: 10:30 NOTÍCIA · 12:40 CONEXÃO · 14:20 CONEXÃO · 17:40 VALOR com rosto · 19:10 LEGENDA · 20:30 PROVA · 22:15 BANDEIRA.
Sem material novo no Drive (prova-social, clonar-ia, referencias-99hud, repost-modocaverna, meus-videos-falando): sem repost.
Fotos: só do Liuri (sem a ex-esposa), nenhum frame de vídeo, nenhuma criança. Rodízio de 28/11: nenhuma foto de 28/11;
capas nunca usadas como capa em 14 dias nem em slide em 26 a 28/11. Indicação: 0 de 7 posts.
CTA (rodízio sobre 28/11, todos terminam em "Comente CLIENTES"):
10:30 comentário · 12:40 envio · 14:20 salvar · 17:40 comentário · 19:10 salvar · 20:30 envio · 22:15 comentário.
1) 10:30 NOTÍCIA: Black Friday no Brasil, pedidos +35,1% e valor médio -14,2% (ANTI/HYPE, 28/11/2026, dados Neotrust).
2) 12:40 FAIXA, conexão, pilar 6 (lição pilar 3): pedir autorização para tudo na Aeronáutica (item 12, gancho novo).
3) 14:20 FAIXA, conexão, pilar 5 (lição pilar 4): o gerente amigo que emprestava todo mês (item 18, gancho novo) + 17 e 21.
4) 17:40 FAIXA, valor com rosto, pilar 2: o cliente some na 3ª sessão (molde Net Health 09/04/2026 + Two-Brain).
5) 19:10 LEGENDA, bandeira falada, pilar 2: ser cliente de si mesmo uma vez.
6) 20:30 FAIXA, PROVA, pilar 5: valor por atendimento na massagem 90,67 € (fev) → 178,59 € (out), planilha + prints Revolut.
7) 22:15 FAIXA, bandeira, pilar 2: não copiar o concorrente. REMODELADO de liurialves:6b0907dd062ed764a8e2f613.
"""
import json, os, subprocess
R = "/home/claude/carrosseis"
S = "/tmp/claude-0/-home-claude-carrosseis/8f79bf9f-c852-54ba-9851-c3e74a3604af/scratchpad"
DIA = "2026-11-29"
D = lambda x: f"/tmp/d29/{x}.jpg"          # fotos do Drive baixadas nesta execução (nunca vão inteiras para o repositório)
DP = lambda x: f"/tmp/d29/{x}.png"
P = lambda x: f"/tmp/px29/pexels-{x}.jpg"

# 1) 10:30 NOTÍCIA, CAPA + ESCURO, CTA = COMENTÁRIO + CLIENTES
noticia = {"formato": "escuro", "slides": [
  {"formato": "capa", "foto": P("6214475"), "foco_y": 0.5, "etiqueta": "Notícia",
   "titulo": "No Brasil, os pedidos online subiram 35,1% em novembro. O valor de cada compra caiu 14,2%.",
   "sub": "ANTI/HYPE com dados da Neotrust (28/11/2026). O que isso muda para personal, fisio e barbearia."},
  {"etiqueta": "O número", "frase": "[[35,1%]] mais pedidos.",
   "texto": "De 1 a 26 de novembro, o comércio online no Brasil recebeu 157,3 milhões de pedidos, 35,1% mais que no mesmo período de 2025."},
  {"etiqueta": "O que quase ninguém leu", "frase": "Cada compra ficou [[14,2%]] menor.",
   "texto": "O valor médio de cada pedido caiu para R$ 277,11. Mais gente comprando, cada uma gastando menos."},
  {"etiqueta": "E tem mais", "frase": "Na sexta, até as 15h: [[+5,6%]].",
   "texto": "Na sexta-feira, até as 14h59, o faturamento online subiu 5,6% contra o mesmo horário de 2025. A projeção de outubro para os 4 dias era de 20,7%. A própria matéria avisa que os dois números não se comparam direto."},
  {"etiqueta": "O que eu acredito", "frase": "Mais pedido com valor menor é [[mais trabalho]] pelo mesmo dinheiro.",
   "texto": "No varejo, isso é estratégia de volume. No seu negócio, cada atendimento a mais é uma hora sua. Se o valor por cliente cai, você trabalha mais para ficar no mesmo faturamento."},
  {"etiqueta": "No seu negócio", "frase": "Olhe o valor por [[atendimento]].",
   "texto": "Exemplo ilustrativo de uma fisioterapeuta: 60 sessões a 40 € = 2.400 €. Com a sessão a 48 € e uma reavaliação de progresso a cada 4 semanas incluída: 60 × 48 € = 2.880 €. As mesmas horas, 480 € a mais."},
  {"etiqueta": "Faça hoje", "frase": "[[3 contas]] em 15 minutos.",
   "texto": "1. Faturamento do último mês ÷ número de atendimentos = o seu valor médio. 2. Compare com o mesmo mês do ano passado. 3. Se caiu, escreva 1 coisa que você pode incluir para cobrar mais, sem desconto."},
  {"etiqueta": "Próximo passo", "frase": "Comente [[CLIENTES]].",
   "texto": "E o seu valor médio por atendimento. Eu te chamo no direct e a gente vê onde ele pode subir."},
]}

# 2) 12:40 FAIXA, CONEXÃO, CTA = ENVIO + CLIENTES
autorizacao = {"slides": [
  {"tipo": "foto", "foto": D("hp33"), "foco_y": 0.25, "grande": True, "arraste": True, "faixa": "AERONÁUTICA, 4 ANOS",
   "texto": "NA AERONÁUTICA EU PEDIA AUTORIZAÇÃO ATÉ PARA TIRAR FÉRIAS."},
  {"tipo": "foto", "foto": D("hp59"), "foco_y": 0.5, "faixa": "O MEU PAI SEMPRE ACONSELHOU A AERONÁUTICA",
   "texto": "AOS 18 EU ENTREI.", "destaque": "E FIQUEI 4 ANOS."},
  {"tipo": "foto", "foto": D("hp21-editada"), "foco_y": 0.3, "faixa": "LÁ DENTRO",
   "texto": "FÉRIAS, SAIR DA CIDADE: TUDO PRECISAVA DE AUTORIZAÇÃO.", "destaque": "A DECISÃO ERA SEMPRE DE OUTRA PESSOA."},
  {"tipo": "foto", "foto": D("farda0323"), "foco_y": 0.2, "faixa": "DEPOIS DE 4 ANOS",
   "texto": "EU JÁ NÃO ME SENTIA BEM.", "destaque": "E NÃO HAVIA MAIS O QUE APRENDER."},
  {"tipo": "foto", "foto": "/tmp/px29b/pexels-6684256.jpg", "foco_y": 0.5, "faixa": "A PROVA",
   "texto": "NÃO ESTUDEI PARA A PROVA QUE ME LEVARIA A OUTRO NÍVEL.", "destaque": "NÃO PASSEI. E SAÍ."},
  {"tipo": "foto", "foto": P("14954137"), "foco_y": 0.5, "faixa": "NO BRASIL",
   "texto": "FUI FAZER UBER PARA FATURAR.", "destaque": "JÁ COM A IDEIA DE MORAR FORA."},
  {"tipo": "branco", "blocos": [
   ["h", "NO SEU NEGÓCIO, QUEM AUTORIZA É VOCÊ."], ["esp", 8],
   ["n", "O dono estagnado ainda pede autorização. Ao cliente que remarca em cima da hora, ao que paga quando lembra, ao que pede desconto todo mês."],
   ["n", "Escreva hoje as 3 regras da casa e mande para todos os clientes. Exemplo ilustrativo de um personal: remarcação até 12 h antes; o plano é pago no dia 1; falta sem aviso conta como aula dada."]]},
  {"tipo": "foto", "foto": D("hp47"), "foco_y": 0.2, "faixa": "ENVIE PARA QUEM AINDA PEDE LICENÇA AO CLIENTE",
   "texto": "E COMENTE CLIENTES. EU TE CHAMO NO DIRECT.", "destaque": "QUAL É A SUA PRIMEIRA REGRA?"},
]}

# 3) 14:20 FAIXA, CONEXÃO, CTA = SALVAR + CLIENTES
emprestimo = {"slides": [
  {"tipo": "foto", "foto": D("vestiario0385"), "foco_y": 0.3, "grande": True, "arraste": True, "faixa": "LISBOA, NO COMEÇO",
   "texto": "UM GERENTE AMIGO ME EMPRESTAVA DINHEIRO TODO MÊS."},
  {"tipo": "foto", "foto": D("marques"), "foco_y": 0.35, "faixa": "A CONTA",
   "texto": "EU PRECISAVA DE 800 A 900 € POR MÊS.", "destaque": "RECEBIA 700 €."},
  {"tipo": "foto", "foto": P("34627600"), "foco_y": 0.45, "faixa": "12 HORAS NO RESTAURANTE",
   "texto": "NOS FINS DE SEMANA, AINDA UM CLUBE ATÉ AS 8 DA MANHÃ.", "destaque": "POR 60 € A NOITE."},
  {"tipo": "foto", "foto": D("relogio9238"), "foco_y": 0.35, "faixa": "E MESMO ASSIM",
   "texto": "NO FIM DO MÊS, FALTAVA.", "destaque": "O EMPRÉSTIMO TAPAVA O BURACO. NO MÊS SEGUINTE, A CONTA ERA A MESMA."},
  {"tipo": "foto", "foto": P("5926251"), "foco_y": 0.45, "faixa": "O QUE EU VEJO HOJE",
   "texto": "O DONO QUE FECHA O MÊS COM O CARTÃO DE CRÉDITO.", "destaque": "OU COM O DINHEIRO DO CLIENTE QUE PAGOU ADIANTADO."},
  {"tipo": "foto", "foto": D("porsol0010"), "foco_y": 0.4, "faixa": "EM 2026",
   "texto": "NA MASSAGEM, SAÍ DE 1.500 € PARA 7.000 € POR MÊS.", "destaque": "HOJE TENHO RESERVA DE EMERGÊNCIA."},
  {"tipo": "branco", "blocos": [
   ["h", "DESCUBRA O SEU BURACO EM 20 MINUTOS."], ["esp", 8],
   ["n", "Some tudo o que saiu nos últimos 3 meses, casa e empresa. Some o que entrou. Se a diferença foi coberta com cartão, cheque especial ou empréstimo, esse é o seu buraco real."],
   ["n", "Exemplo ilustrativo de um barbeiro: entram 2.800 €, saem 3.100 €. O buraco é de 300 € por mês. São 12 cortes de 25 € a mais, ou 3 planos mensais de 100 €."]]},
  {"tipo": "foto", "foto": D("hp71"), "foco_y": 0.3, "faixa": "SALVE PARA FAZER A CONTA HOJE",
   "texto": "E COMENTE CLIENTES. EU TE CHAMO NO DIRECT.", "destaque": "QUANTO FALTA NO SEU MÊS?"},
]}

# 4) 17:40 FAIXA, VALOR COM ROSTO, CTA = COMENTÁRIO + CLIENTES
terceira = {"slides": [
  {"tipo": "foto", "foto": D("academia9543"), "foco_y": 0.3, "grande": True, "arraste": True,
   "faixa": "PERSONAL, ACADEMIA, FISIO, BARBEARIA", "texto": "O CLIENTE SOME NA 3ª SESSÃO. O ERRO ACONTECEU NA 1ª."},
  {"tipo": "foto", "foto": P("5793917"), "foco_y": 0.45, "faixa": "O QUE EU MAIS VEJO",
   "texto": "O DONO CAPRICHA NA VENDA E SOLTA O CLIENTE DEPOIS DO PAGAMENTO.",
   "destaque": "NA FISIOTERAPIA, 20% DOS PACIENTES PARAM NAS 3 PRIMEIRAS SESSÕES."},
  {"tipo": "branco", "blocos": [["t", "PASSO 1"], ["h", "UM NÚMERO E UMA DATA"], ["esp", 8],
   ["n", "Na 1ª sessão, combine um objetivo que dá para medir e o dia da reavaliação."],
   ["n", "Exemplo ilustrativo de um personal: \"Hoje você fez 6 flexões. Daqui a 4 semanas a gente refaz o teste e a meta é 12.\""]]},
  {"tipo": "branco", "blocos": [["t", "PASSO 2"], ["h", "AS PRÓXIMAS 4 ANTES DE SAIR"], ["esp", 8],
   ["n", "O cliente não sai pela porta sem as próximas 4 sessões marcadas na agenda."],
   ["n", "Na barbearia: o próximo corte já sai marcado para daqui a 3 semanas, no mesmo dia e hora."]]},
  {"tipo": "branco", "blocos": [["t", "PASSO 3"], ["h", "A MENSAGEM DE 24 HORAS"], ["esp", 8],
   ["n", "Copie: \"Oi, [nome]. Como você acordou depois de ontem? Dor muscular nos 2 primeiros dias é normal. Na quinta a gente ajusta a carga. Qualquer coisa, me chama aqui.\""]]},
  {"tipo": "branco", "blocos": [["t", "PASSO 4"], ["h", "FALTOU? MENSAGEM NO MESMO DIA"], ["esp", 8],
   ["n", "Copie: \"[nome], senti a sua falta hoje. Tenho quinta às 18h ou sexta às 7h. Qual fica melhor?\""],
   ["n", "Duas opções de horário. Sem sermão."]]},
  {"tipo": "branco", "blocos": [["h", "A CONTA DE QUEM PARA NA 3ª"], ["esp", 8],
   ["n", "Exemplo ilustrativo de uma fisio com 10 sessões pagas uma a uma, a 40 €: o paciente que para na 3ª deixa 280 € na mesa. Cinco pacientes assim por mês são 1.400 €."],
   ["n", "Dado dos 20%: Spry PT, citada pela Net Health (09/04/2026)."]]},
  {"tipo": "foto", "foto": D("creatina"), "foco_y": 0.4, "faixa": "COMENTE CLIENTES",
   "texto": "E EM QUE SESSÃO OS SEUS CLIENTES SOMEM. EU TE CHAMO NO DIRECT.", "destaque": "QUANTOS VOLTARAM DEPOIS DA 3ª?"},
]}

# 5) 19:10 LEGENDA (fotos reais do Liuri e da vida dele, foto preenchida), bandeira falada, CTA = SALVAR + CLIENTES
legenda = {"slides": [
 {"fotos": [D("hp46"), D("jardim9316")], "foco": [0.3, 0.5], "textos": ["Eu acho que todo dono de negócio", "devia ser cliente de si mesmo uma vez."]},
 {"fotos": [D("hp49"), D("tv9598")], "foco": [0.25, 0.3], "textos": ["Mande uma mensagem para o seu WhatsApp", "com o celular de um amigo."]},
 {"fotos": [D("cama9571"), D("legumes")], "foco": [0.6, 0.5], "textos": ["Um personal descobre que levou 6 horas", "para responder quem queria treinar."]},
 {"fotos": [D("balanca0273"), D("igreja0247")], "foco": [0.6, 0.5], "textos": ["Uma fisio descobre que o link da agenda", "não abre no celular."]},
 {"fotos": [D("dpedro9242"), D("altar0249")], "foco": [0.3, 0.5], "textos": ["Um barbeiro descobre que a bio", "não diz o preço nem o endereço."]},
 {"fotos": [D("estrada"), D("clio9609")], "foco": [0.5, 0.5], "textos": ["O cliente não reclama.", "Ele só vai para o próximo da lista."]},
 {"fotos": [D("oratorio9239"), D("varanda")], "foco": [0.4, 0.5], "textos": ["Hoje: faça o teste com 1 amigo", "e corrija 1 coisa até sexta."]},
 {"fotos": [D("vinho"), D("palacio9236")], "foco": [0.45, 0.4], "textos": ["Salve para fazer hoje", "e comente CLIENTES."]},
]}

# 6) 20:30 FAIXA, PROVA, CTA = ENVIO + CLIENTES
prova = {"slides": [
  {"tipo": "foto", "foto": D("hp68"), "foco_y": 0.45, "grande": True, "arraste": True, "faixa": "PROVA · NA MASSAGEM, EM 2026",
   "texto": "EM FEVEREIRO, CADA MASSAGEM ME RENDIA 90,67 €. EM OUTUBRO, 178,59 €."},
  {"tipo": "foto", "foto": DP("prova-rev600"), "foco_y": 0.18, "faixa": "O QUE ENTRA HOJE",
   "texto": "PAGAMENTOS QUE CAÍRAM NA MINHA CONTA EM NOVEMBRO.", "destaque": "ESTE FOI DE 600 €."},
  {"tipo": "foto", "foto": DP("prova-rev320"), "foco_y": 0.18, "faixa": "5 DE NOVEMBRO",
   "texto": "320 €.", "destaque": "NO MESMO DIA, OUTRO DE 90 €."},
  {"tipo": "foto", "foto": DP("prova-rev300"), "foco_y": 0.18, "faixa": "2 DE NOVEMBRO",
   "texto": "300 €.", "destaque": "NOME E DADOS DE QUEM PAGOU APAGADOS."},
  {"tipo": "foto", "foto": D("castelonoite"), "foco_y": 0.55, "faixa": "A PLANILHA",
   "texto": "FEVEREIRO: 30 MASSAGENS, 2.720 €.", "destaque": "OUTUBRO: 39 MASSAGENS, 6.965 €."},
  {"tipo": "branco", "blocos": [["h", "O QUE OS NÚMEROS MOSTRAM"], ["esp", 8],
   ["n", "O número de massagens subiu 9. A receita mais que dobrou."],
   ["n", "O que mais mudou foi quanto cada atendimento rende. Correr atrás de cliente novo não teria dado esse salto sozinho."]]},
  {"tipo": "branco", "blocos": [["h", "FAÇA A SUA CONTA EM 10 MINUTOS."], ["esp", 8],
   ["n", "Faturamento do mês ÷ atendimentos = quanto rende cada atendimento. Faça para os últimos 3 meses."],
   ["n", "Exemplo ilustrativo de uma barbearia: 120 atendimentos a 20 € = 2.400 €. Se metade passar a corte + barba a 32 €, o mês vai para 3.120 €. Os mesmos 120 atendimentos."]]},
  {"tipo": "foto", "foto": D("hp67"), "foco_y": 0.6, "faixa": "ENVIE PARA QUEM SÓ PENSA EM CLIENTE NOVO",
   "texto": "E COMENTE CLIENTES. EU TE CHAMO NO DIRECT.", "destaque": "QUANTO RENDE O SEU ATENDIMENTO HOJE?"},
]}

# 7) 22:15 FAIXA, CONEXÃO TIPO BANDEIRA (REMODELADO), CTA = COMENTÁRIO + CLIENTES
copiar = {"slides": [
  {"tipo": "foto", "foto": D("hp37c"), "foco_y": 0.4, "grande": True, "arraste": True, "faixa": "O QUE EU ACREDITO",
   "texto": "EU NÃO ACREDITO EM COPIAR O CONCORRENTE."},
  {"tipo": "foto", "foto": P("37963579"), "foco_y": 0.35, "faixa": "O QUE EU MAIS VEJO",
   "texto": "O PERSONAL VÊ O POST QUE VIRALIZOU NO VIZINHO E FAZ IGUAL.", "destaque": "COPIA O PREÇO E A PROMOÇÃO TAMBÉM."},
  {"tipo": "foto", "foto": P("33448215"), "foco_y": 0.4, "faixa": "E TAMBÉM",
   "texto": "A BARBEARIA QUE COPIA A TABELA DA OUTRA RUA.", "destaque": "O CLIENTE FICA SEM MOTIVO PARA ESCOLHER."},
  {"tipo": "foto", "foto": D("macbook-blur"), "foco_y": 0.45, "faixa": "POR QUE EU DIGO ISSO",
   "texto": "EU TIVE ANOS DE MASSAGEM PARADOS NA GAVETA.", "destaque": "EM 2026 JUNTEI A MASSAGEM COM SITE E MARKETING."},
  {"tipo": "foto", "foto": D("hp69"), "foco_y": 0.45, "faixa": "O QUE O CLIENTE COMPRA",
   "texto": "UM CLIENTE MEU PAGA CERCA DE 300 € POR MÊS.", "destaque": "VEM 2 A 3 VEZES POR SEMANA E NÃO COMPRA PELO PREÇO."},
  {"tipo": "branco", "blocos": [["h", "O QUE EU FAÇO NO LUGAR DE COPIAR"], ["esp", 8],
   ["n", "Eu olho para o que só eu tenho e coloco na oferta. No meu caso, a massagem junto com o site e o anúncio que traz o cliente."],
   ["n", "Quem copia o vizinho entra na mesma briga de preço que ele."]]},
  {"tipo": "branco", "blocos": [["h", "ESCREVA O QUE SÓ VOCÊ TEM."], ["esp", 8],
   ["n", "Pergunte aos 5 clientes mais antigos: \"O que você diria de mim para alguém que nunca veio aqui?\" Anote as palavras que se repetem."],
   ["n", "Exemplo ilustrativo de uma fisio: 3 de 5 disseram \"ela me explica o exercício por vídeo\". Isso vai para a bio, para o primeiro destaque e para a mensagem de boas-vindas."]]},
  {"tipo": "foto", "foto": D("escada9532"), "foco_y": 0.45, "faixa": "COMENTE CLIENTES",
   "texto": "E O QUE SÓ O SEU NEGÓCIO TEM. EU TE CHAMO NO DIRECT.", "destaque": "O QUE O SEU CLIENTE DIRIA DE VOCÊ?"},
]}

LEGENDAS = {
 1: """No Brasil, os pedidos online subiram 35,1% em novembro. O valor de cada compra caiu 14,2%.

De 1 a 26 de novembro, o comércio online brasileiro recebeu 157,3 milhões de pedidos. O valor médio de cada pedido caiu para R$ 277,11. Mais gente comprando, cada uma gastando menos.

Na sexta-feira, até as 14h59, o faturamento online subiu 5,6% contra o mesmo horário de 2025. A projeção de outubro para os 4 dias era de 20,7% (a própria matéria avisa que os números não se comparam direto).

O que eu acredito: no varejo, isso é estratégia de volume. No seu negócio, cada atendimento a mais é uma hora sua. Se o valor por cliente cai, você trabalha mais para ficar no mesmo faturamento.

Exemplo ilustrativo de uma fisioterapeuta: 60 sessões a 40 € = 2.400 €. Com a sessão a 48 € e uma reavaliação de progresso a cada 4 semanas incluída: 60 × 48 € = 2.880 €. As mesmas horas, 480 € a mais.

Faça hoje, em 15 minutos:
1. Faturamento do último mês ÷ número de atendimentos = o seu valor médio.
2. Compare com o mesmo mês do ano passado.
3. Se caiu, escreva 1 coisa que você pode incluir para cobrar mais, sem desconto.

🔻 Comente CLIENTES e o seu valor médio por atendimento. Eu te chamo no direct e a gente vê onde ele pode subir.

Fonte: ANTI/HYPE, Gustavo Bonato Abrão, "Black Friday vende 5,6% mais na sexta até as 15h; a previsão era 20,7%" (28/11/2026), com dados da Neotrust/Confi.

#blackfriday #donodenegocio #fisioterapia #personaltrainer #ticketmedio""",
 2: """Na Aeronáutica eu pedia autorização até para tirar férias.

O meu pai sempre aconselhou a Aeronáutica. Aos 18 eu entrei e fiquei 4 anos. Lá dentro, férias e sair da cidade precisavam de autorização. A decisão era sempre de outra pessoa.

Depois de 4 anos eu já não me sentia bem e não havia mais o que aprender. Não estudei para a prova que me levaria a outro nível, não passei e saí. Fui fazer Uber no Brasil para faturar, já com a ideia de morar fora.

O que eu vejo hoje: o dono estagnado ainda pede autorização. Ao cliente que remarca em cima da hora, ao que paga quando lembra, ao que pede desconto todo mês.

Escreva hoje as 3 regras da casa e mande para todos os clientes. Exemplo ilustrativo de um personal: remarcação até 12 h antes; o plano é pago no dia 1; falta sem aviso conta como aula dada.

🔻 Envie para quem ainda pede licença ao próprio cliente. E comente CLIENTES com a sua primeira regra que eu te chamo no direct.

Fotos da Aeronáutica: Robério Castro Fotografia.

#aeronautica #historiareal #donodenegocio #personaltrainer #brasileirosemportugal""",
 3: """Um gerente amigo me emprestava dinheiro todo mês.

No começo em Lisboa, eu precisava de 800 a 900 € por mês e recebia 700 €. Trabalhava 12 horas no restaurante e, nos fins de semana, saía à meia-noite e ia para um clube até as 8 da manhã, por 60 € a noite. Mesmo assim, faltava.

Um ex-gerente com quem eu tinha amizade me emprestava todo mês. O empréstimo tapava o buraco daquele mês. No mês seguinte, a conta era a mesma.

Hoje eu vejo o dono de negócio fazer igual: fecha o mês com o cartão de crédito, ou com o dinheiro do cliente que pagou adiantado.

Em 2026, na massagem, eu saí de 1.500 € para 7.000 € por mês. Hoje tenho reserva de emergência.

Descubra o seu buraco em 20 minutos: some tudo o que saiu nos últimos 3 meses, casa e empresa. Some o que entrou. Se a diferença foi coberta com cartão, cheque especial ou empréstimo, esse é o seu buraco real.

Exemplo ilustrativo de um barbeiro: entram 2.800 €, saem 3.100 €. O buraco é de 300 € por mês. São 12 cortes de 25 € a mais, ou 3 planos mensais de 100 €.

🔻 Salve para fazer a conta hoje. E comente CLIENTES que eu te chamo no direct.

#brasileirosemportugal #historiareal #gestaofinanceira #barbearia #donodenegocio""",
 4: """O cliente some na 3ª sessão. O erro aconteceu na 1ª.

O que eu mais vejo: o dono capricha na venda e solta o cliente depois do pagamento. Na fisioterapia, 20% dos pacientes param nas 3 primeiras sessões e 70% não terminam o plano de tratamento (dados da Spry PT citados pela Net Health, 09/04/2026).

1. Um número e uma data. Na 1ª sessão, combine um objetivo que dá para medir e o dia da reavaliação. Exemplo ilustrativo de um personal: "Hoje você fez 6 flexões. Daqui a 4 semanas a gente refaz o teste e a meta é 12."
2. As próximas 4 antes de sair. O cliente não sai pela porta sem as próximas 4 sessões marcadas. Na barbearia, o próximo corte já sai marcado para daqui a 3 semanas, no mesmo dia e hora.
3. A mensagem de 24 horas. Copie: "Oi, [nome]. Como você acordou depois de ontem? Dor muscular nos 2 primeiros dias é normal. Na quinta a gente ajusta a carga. Qualquer coisa, me chama aqui."
4. Faltou? Mensagem no mesmo dia. Copie: "[nome], senti a sua falta hoje. Tenho quinta às 18h ou sexta às 7h. Qual fica melhor?"

A conta, exemplo ilustrativo de uma fisio com 10 sessões pagas uma a uma, a 40 €: o paciente que para na 3ª deixa 280 € na mesa. Cinco pacientes assim por mês são 1.400 €.

🔻 Comente CLIENTES e em que sessão os seus clientes somem. Eu te chamo no direct.

#fisioterapia #personaltrainer #academia #barbearia #donodenegocio""",
 5: """Eu acho que todo dono de negócio devia ser cliente de si mesmo uma vez.

Mande uma mensagem para o seu WhatsApp com o celular de um amigo. Um personal descobre que levou 6 horas para responder quem queria treinar. Uma fisio descobre que o link da agenda não abre no celular. Um barbeiro descobre que a bio não diz o preço nem o endereço.

O cliente não reclama. Ele só vai para o próximo da lista.

Hoje: faça o teste com 1 amigo e corrija 1 coisa até sexta.

🔻 Salve para fazer hoje. E comente CLIENTES que eu te chamo no direct.

#atendimento #whatsapp #donodenegocio #personaltrainer #barbearia""",
 6: """Em fevereiro, cada massagem me rendia 90,67 €. Em outubro, 178,59 €.

Os números são da minha planilha de 2026, só da massagem. Fevereiro: 30 massagens e 2.720 € de receita. Outubro: 39 massagens e 6.965 €.

O número de massagens subiu 9. A receita mais que dobrou. O que mais mudou foi quanto cada atendimento rende.

Nos slides estão pagamentos que entraram na minha conta em novembro: 600 €, 320 €, 90 € e 300 € (nome e dados de quem pagou apagados).

Faça a sua conta em 10 minutos: faturamento do mês ÷ atendimentos = quanto rende cada atendimento. Faça para os últimos 3 meses.

Exemplo ilustrativo de uma barbearia: 120 atendimentos a 20 € = 2.400 €. Se metade passar a corte + barba a 32 €, o mês vai para 3.120 €. Os mesmos 120 atendimentos.

Na mentoria, o mês 2 é isso: montar pacotes e planos para subir o valor por cliente.

🔻 Envie para quem só pensa em cliente novo. E comente CLIENTES que eu te chamo no direct.

#prova #ticketmedio #donodenegocio #barbearia #brasileirosemportugal""",
 7: """Eu não acredito em copiar o concorrente.

O que eu mais vejo: o personal vê o post que viralizou no vizinho e faz igual. Copia o preço e a promoção também. A barbearia copia a tabela da outra rua. O cliente fica sem motivo para escolher.

Eu tive anos de massagem parados na gaveta. Em Portugal, fui trabalhar em restaurante, clube e Uber. Em 2026 juntei a massagem com o que eu sabia de site e marketing.

Um cliente meu paga cerca de 300 € por mês, vem 2 a 3 vezes por semana e não compra pelo preço.

O que eu faço no lugar de copiar: olho para o que só eu tenho e coloco na oferta.

Faça hoje: pergunte aos 5 clientes mais antigos "o que você diria de mim para alguém que nunca veio aqui?". Anote as palavras que se repetem. Exemplo ilustrativo de uma fisio: 3 de 5 disseram "ela me explica o exercício por vídeo". Isso vai para a bio, para o primeiro destaque e para a mensagem de boas-vindas.

🔻 Comente CLIENTES e o que só o seu negócio tem. Eu te chamo no direct.

#donodenegocio #concorrencia #personaltrainer #fisioterapia #barbearia""",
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
    run(noticia, O(1), "render_formatos.py")
    run(autorizacao, O(2)); run(emprestimo, O(3)); run(terceira, O(4))
    run(legenda, O(5), "render_legenda.py")
    run(prova, O(6)); run(copiar, O(7))
    json.dump(LEGENDAS, open(f"{S}/legendas-{DIA}.json", "w"), ensure_ascii=False, indent=1)
    print("ok")
