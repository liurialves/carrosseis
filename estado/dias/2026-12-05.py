"""Plano 100 mil, 05/12/2026 (sábado), último dia da semana 3 recomeçada (29/11 a 05/12).
PRIMEIRO DIA NO FORMATO DARKGRAM (mudança do dono de 04/12/2026): esta rotina não renderiza, não agenda no Buffer.
Escreve 5 carrosséis (12:40 IA prática · 14:20 conexão remodelada do melhor post de 30 dias · 17:40 valor ·
20:30 conexão (sábado) · 22:15 minimalista), 3 roteiros de Reels e o Google Doc do dia.
Remodelado: 08/11 20:30 "Cheguei a Portugal sozinho, com 300 € e sem ninguém que me indicasse." (785 de alcance,
6 comentários, 6 envios; o carrossel com mais alcance de 06/11 a 05/12 no Buffer). Gancho novo sem o 300 € na capa
(o 300 € foi gancho em 28/11, dentro de 14 dias).
Fotos com a esposa liberadas pelo dono em 04/12/2026: 20:30 usa as fotos da formatura e do noivado (nunca usadas).
Gera: /tmp/doc-2026-12-05.html (doc do dia) e acrescenta os 5 carrosséis + roteiros ao historico.json.
"""
import json, html

R = "/home/claude/carrosseis"
DIA = "2026-12-05"

FUNIL_SEMANA = "Semana 29/11 a 05/12 (com os 5 de hoje): conexão 32 · valor 13 · prova 4. Meta nova por semana: 14 valor · 10 conexão · 4 prova."

CARROSSEIS = [
 {
  "hora": "12:40", "nome": "05-12 12h40 Valor: respostas prontas no WhatsApp com ChatGPT",
  "etapa": "valor", "pilar": 1, "pilar_txt": "1. Cliente todo mês", "cta_tipo": "comentário (CLIENTES)",
  "modelo": "Lista de recomendação", "tipo": "ia-pratica",
  "historia": "nenhum trecho (valor puro; fatos da ferramenta conferidos na fonte oficial em 05/12/2026)",
  "remodelado_de": None,
  "slides": [
   "O seu WhatsApp recebe as mesmas 5 perguntas todo dia. Em 10 minutos o ChatGPT escreve as respostas.",
   "Do que você precisa: o ChatGPT (o plano grátis serve; o Plus custa 20 dólares por mês) e o app WhatsApp Business, que é gratuito.",
   "Passo 1. Cole no ChatGPT: \"Sou personal trainer em [cidade]. Escreva 5 respostas curtas para WhatsApp: preço, horários, como é a primeira aula, onde fica e como marcar. Até 3 linhas cada. Termine cada uma com uma pergunta de marcação.\"",
   "Passo 2. No WhatsApp Business, abra Ferramentas comerciais, depois Respostas rápidas, e toque em Adicionar. Cole cada resposta e crie um atalho: /preco, /horarios, /aula, /local, /marcar.",
   "Passo 3. Na conversa, digite / e escolha a resposta. Troque o nome do cliente e envie. O app guarda até 50 respostas.",
   "Exemplo para fisioterapia, no atalho /preco: \"A avaliação custa [valor]. Tenho terça às 18h ou quinta às 9h. Qual fica melhor para você?\"",
   "Comente CLIENTES que eu te chamo no direct e reviso as suas 5 respostas.",
  ],
  "fotos": [
   ("1RL41ouAX1SU8FSA2fm90RaYmNZJ3GsuC", "1AF5B2E3-D0B5-45B1-83E6-B71D4971AC3A.jpg (MacBook com Gestor de Anúncios, café e livro; borrar URL e abas)"),
   ("1r0Fyoey7DUWtM9MyKj3WRC1TDDPG4buq", "IMG_9532.JPG (painel da máquina de escada depois de 40 min de treino)"),
   ("1d-BiSp4GFcoCVjfWjzKkVRWpDqrh5KSc", "IMG_9501.JPEG (creatina e maçã na mão)"),
   ("1SsZcIYzoTfTbZWsny4lEVU5P6Vk6bv8N", "746e4568-75d1-44ab-a9cd-95270dd173b4.jpg (livro com o Liuri na capa)"),
  ],
  "legenda": """O seu WhatsApp recebe as mesmas 5 perguntas todo dia, e você digita tudo de novo toda vez.

Quanto custa, que horário tem, como é a primeira aula, onde fica, como marca. O personal responde isso entre um aluno e outro, a fisio responde à noite, o barbeiro responde com a máquina na mão. A resposta sai curta, atrasada e sem convite para marcar.

Faça assim hoje. Cole no ChatGPT o prompt do slide 3 (o plano grátis serve). Depois, no app WhatsApp Business, que é gratuito, vá em Ferramentas comerciais, Respostas rápidas, Adicionar, e salve cada resposta com um atalho. Na conversa, digite / e escolha. O app guarda até 50 respostas.

Toda resposta termina com uma pergunta de marcação. É isso que transforma pergunta de preço em horário na agenda.

🔻 Comente CLIENTES que eu te chamo no direct e reviso as suas 5 respostas.

#whatsappbusiness #chatgpt #personaltrainer #fisioterapia #donodenegocio""",
  "alt": [
   "Notebook aberto numa mesa com café e um livro; texto sobre as 5 perguntas que chegam todo dia no WhatsApp.",
   "Foto de treino; texto com o que é preciso: ChatGPT grátis ou Plus a 20 dólares e WhatsApp Business gratuito.",
   "Texto com o prompt pronto para colar no ChatGPT.",
   "Texto com o caminho no WhatsApp Business: Ferramentas comerciais, Respostas rápidas, Adicionar, e os atalhos.",
   "Texto explicando como usar a barra / na conversa; o app guarda até 50 respostas.",
   "Exemplo de resposta para fisioterapia com dois horários para escolher.",
   "Foto do livro com o Liuri na capa; chamada para comentar CLIENTES.",
  ],
 },
 {
  "hora": "14:20", "nome": "05-12 14h20 Conexão: sozinho em Lisboa, sem ninguém para me indicar",
  "etapa": "conexao", "pilar": 5, "pilar_txt": "5. A minha história e as provas", "cta_tipo": "comentário (CLIENTES)",
  "modelo": "Padrão", "tipo": "conexao-remodelada",
  "historia": "parte 2, itens 13 (sozinho, intercâmbio, cabelo, pizza e lasanha), 17 (clube 60 €), 16 (Punto 450 €), 20 (1.500 € → 7.000 €)",
  "remodelado_de": "2026-11-08 20:30 'Cheguei a Portugal sozinho, com 300 € e sem ninguém que me indicasse.' (785 de alcance, 6 comentários, 6 envios; melhor carrossel de 06/11 a 05/12). Mesmo molde (trajetória em sequência até o número de 2026 + 1 tarefa com prazo); gancho novo sem o 300 € na capa.",
  "slides": [
   "Cheguei a Lisboa sozinho e sem ninguém que me indicasse para nada.",
   "Vim num intercâmbio voluntário, para trabalhar 2 meses com marketing digital. Trouxe 300 € no bolso.",
   "Nos primeiros 3 meses eu não cortei o cabelo. Comia pizza e lasanha de supermercado.",
   "Depois vieram 12 horas por dia no restaurante. No fim de semana, um clube da meia-noite às 8 da manhã, por 60 € a noite.",
   "O meu primeiro carro foi um Fiat Punto de 1996, de 450 €. Durou 2 meses.",
   "Em 2026 eu comecei com massagens e sites para clientes. A empresa saiu de 1.500 € para 7.000 € por mês.",
   "Ninguém me indicava, então eu fui atrás. Escreva hoje 20 nomes de ex-clientes e mande 1 mensagem a cada um até terça.",
   "Comente CLIENTES que eu te mando a mensagem que eu mandaria no seu lugar.",
  ],
  "fotos": [
   ("1uso9wmQBmR0hmTUI7uPPZXwk-yKSAKfi", "E54A003C-86DB-4225-A5BD-D4F28C2222F2.jpg (pátio do aeroporto ao amanhecer)"),
   ("12W4yBQPTVrFoeQJKysI7k5R3OtVEQtvs", "9BAD3046-6A63-4572-B1D7-EB7AF3369A91.jpg (escultura do Marquês de Pombal, céu azul)"),
   ("12l_MaORsgEO5U1Yujt5eYc4HugFrh4U0", "IMG_9316.HEIC (jardim histórico em Portugal; converter de HEIC)"),
   ("19hMlldBSkQ1d1cHi2uAFrAriAPV9O8lC", "74-lisboa-fiat-punto-450-euros-1.jpg"),
   ("1Zx6PBkfoX6sr10eypZWjC8pfihcx4a_o", "75-lisboa-fiat-punto-450-euros-2.jpg"),
   ("1bt3yihTqQG8lyoDVfsV_DlcWU-Br7MtX", "76-lisboa-fiat-punto-450-euros-3.jpg"),
   ("1sQpoW-4ihQ9et4DOmxJ1TpPq2MrFKfoi", "e0bfb42e-f2a5-4695-ba51-ec0d22556f84.jpg (Liuri sorrindo no miradouro do Castelo)"),
   ("15_2-H8xLneIMCLEOuYa_G8PWC-Ve8PzF", "IMG_9149.JPG (retrato de estúdio, camisa preta, fundo preto)"),
  ],
  "legenda": """Cheguei a Lisboa sozinho e sem ninguém que me indicasse para nada.

Vim num intercâmbio voluntário de 2 meses, com 300 €. Três meses sem cortar o cabelo, comendo pizza e lasanha de supermercado. Depois, 12 horas por dia no restaurante e, no fim de semana, um clube da meia-noite às 8 da manhã por 60 € a noite. O primeiro carro, um Punto de 1996 que custou 450 €, durou 2 meses.

Em 2026 eu comecei com massagens e sites para clientes, e a empresa saiu de 1.500 € para 7.000 € por mês.

Como ninguém me indicava, eu tive de ir atrás de cada cliente. Faça o mesmo esta semana: 20 nomes de ex-clientes, 1 mensagem para cada um, até terça.

🔻 Comente CLIENTES que eu te mando a mensagem que eu mandaria no seu lugar.

#empreendedorismo #brasileirosemportugal #donodenegocio #historiareal #lisboa""",
  "alt": [
   "Pátio de aeroporto ao amanhecer; texto: cheguei a Lisboa sozinho e sem ninguém que me indicasse.",
   "Estátua do Marquês de Pombal em Lisboa; texto sobre o intercâmbio voluntário e os 300 €.",
   "Jardim histórico em Portugal; texto sobre 3 meses sem cortar o cabelo, comendo pizza e lasanha.",
   "Fiat Punto antigo; texto sobre 12 horas no restaurante e o clube por 60 € a noite.",
   "Fiat Punto antigo de outro ângulo; texto: o primeiro carro custou 450 € e durou 2 meses.",
   "Fiat Punto antigo; texto: em 2026 a empresa saiu de 1.500 € para 7.000 € por mês.",
   "Liuri sorrindo no miradouro do Castelo de São Jorge; texto com a tarefa dos 20 nomes até terça.",
   "Retrato do Liuri de camisa preta; chamada para comentar CLIENTES.",
  ],
 },
 {
  "hora": "17:40", "nome": "05-12 17h40 Valor: o seu salário fixo em 4 passos",
  "etapa": "valor", "pilar": 4, "pilar_txt": "4. Dinheiro e gestão", "cta_tipo": "comentário (CLIENTES)",
  "modelo": "Hook com tarja", "tipo": "valor",
  "historia": "parte 2, item 13a (uma linha no último slide: a loja que quebrou por misturar as contas)",
  "remodelado_de": None,
  "slides": [
   "Você tira dinheiro do caixa sempre que falta em casa? Então você não sabe se o seu negócio dá lucro.",
   "Pague-se um salário fixo. São 4 passos e você faz hoje, com o extrato aberto.",
   "1. Some o que entrou nos últimos 3 meses e divida por 3. Exemplo ilustrativo de um personal: 2.800 €, 3.100 € e 2.600 €. Média: 2.833 €.",
   "2. Tire os custos fixos do mês: sala, sistema, transporte, impostos. No exemplo, 900 €. Sobram 1.933 €.",
   "3. O seu salário é 70% do que sobra: 1.353 €. Os outros 580 € ficam na empresa, como reserva.",
   "4. Abra uma conta só da empresa e marque o dia 5 para transferir o seu salário. Fora desse dia, o dinheiro da empresa não sai.",
   "Eu já quebrei uma loja por misturar as duas contas. Comente CLIENTES que eu te chamo no direct e faço essa conta com você.",
  ],
  "fotos": [
   ("1-Fjt_w42nRzVU4rBiKFqQdP3ekuXiciK", "8fd4a33f-32e1-4604-8888-197a0a57815e.jpg (de costas na barra fixa, praia à noite)"),
   ("1ZTggS093iu7oyRZN6Upj9uxTeSa6Fobr", "IMG_9238.JPG (relógio de pé antigo)"),
   ("1V89507U3vC8Qevu-sgo_V3j5REczx1z_", "IMG_9574.JPG (legumes picados na cozinha)"),
   ("1oZgJKGAs1bwyjH_AAxuMNVI6bjqblMWL", "9eaaf60b-cba7-4268-b21d-4ff05a823c31.jpeg (de costas, braços abertos à beira-mar)"),
  ],
  "legenda": """Você tira dinheiro do caixa sempre que falta em casa? Então você não sabe se o seu negócio dá lucro.

Sem salário fixo, o mês bom paga o supermercado, o mês ruim aperta a casa e a empresa nunca guarda nada. O dono acha que fatura pouco quando, muitas vezes, só não sabe quanto sobra.

Faça hoje, com o extrato aberto: média dos últimos 3 meses, menos os custos fixos, e 70% do que sobra vira o seu salário. Exemplo ilustrativo de um personal: média de 2.833 €, custos de 900 €, salário de 1.353 € e 580 € de reserva na empresa. Conta separada e dia 5 para transferir.

Eu já quebrei uma loja de moda praia por misturar a conta da empresa com a de casa. Hoje eu separo tudo.

🔻 Comente CLIENTES que eu te chamo no direct e faço essa conta com você.

#gestaofinanceira #prolabore #personaltrainer #donodenegocio #empreendedorismo""",
  "alt": [
   "Homem de costas na barra fixa à noite na praia; tarja com a pergunta sobre tirar dinheiro do caixa.",
   "Relógio de pé antigo; texto: pague-se um salário fixo em 4 passos.",
   "Texto do passo 1 com o exemplo de média de 3 meses: 2.833 €.",
   "Texto do passo 2: custos fixos de 900 €, sobram 1.933 €.",
   "Legumes picados na cozinha; texto do passo 3: salário de 1.353 € e 580 € de reserva.",
   "Texto do passo 4: conta separada e transferência no dia 5.",
   "Homem de costas com braços abertos à beira-mar; texto sobre a loja que quebrou e chamada para comentar CLIENTES.",
  ],
 },
 {
  "hora": "20:30", "nome": "05-12 20h30 Conexão: a ala da formatura e o pedido",
  "etapa": "conexao", "pilar": 5, "pilar_txt": "5. A minha história e as provas (lição do pilar 1)", "cta_tipo": "comentário (CLIENTES)",
  "modelo": "Hook 4 imagens", "tipo": "conexao",
  "historia": "parte 1, itens 6 (promessa aos 18, 13º no teste físico), 7 (quarentena), 8 (formatura, pedido, ala, repreensão), 11 (casaram 1 ano depois)",
  "remodelado_de": None,
  "slides": [
   "Na minha formatura fizeram uma ala que é só para oficial general. Por causa dela eu quase fiquei preso 4 dias.",
   "Aos 18 anos eu disse à minha namorada: vou entrar na Aeronáutica, vou estar entre os melhores e a gente vai mudar de vida.",
   "Passei como 13º no teste físico. Depois vieram 40 a 45 dias de quarentena longe da família.",
   "No dia da formatura, eu pedi ela em casamento ali mesmo.",
   "Fizeram a ala para nós. Eu sabia que podia levar punição e pedi mesmo assim.",
   "Saí com uma repreensão verbal. Um ano depois, a gente casou.",
   "O pedido que você evita no seu negócio é o da renovação. Esta semana, mande a 5 clientes que terminam o plano em dezembro: \"Quer garantir o seu horário de janeiro?\"",
   "Comente CLIENTES que eu te ajudo a escrever o seu pedido.",
  ],
  "fotos": [
   ("1qHlqmFNV5a6b6PcpsOHQ-FzCDDv1sBHo", "26-aeronautica-noivado-pedido-anel-WM.jpg"),
   ("1Hcjir_SqkChBOcH8mdyEZSOR4BW1588x", "10-aeronautica-formatura-corredor-sorrindo-WM.jpg"),
   ("1SwaUnIYRextD1eM-YQo0m4rsjR9kyGQj", "28-aeronautica-noivado-de-joelhos-WM.jpg"),
   ("185IDW_JAQHNk7zWF4PJj8c8ENkVnFqkD", "25-aeronautica-noivado-esposa-surpresa-WM.jpg"),
   ("1M2E4EwQZrpjjFQpzKYHUi54mgsbvgIkP", "19-aeronautica-ala-continencia-WM.jpg"),
   ("1G6es_haqjUsjuZ5-hcHmrLnK47tHksX_", "15-aeronautica-noivado-abraco-1-WM.jpg"),
   ("1gQJ4hMO_gTeV4DwHVuYj0o-5OTvQ7-_n", "63-casamento-beijo-farda.jpg"),
   ("1OI5YmWe-ZJMveFJMFq3ORI45dAEaqTvT", "64-casamento-noivos-farda.jpg"),
  ],
  "legenda": """Na minha formatura fizeram uma ala que é só para oficial general. Por causa dela eu quase fiquei preso 4 dias.

Aos 18 anos eu disse à minha namorada que ia entrar na Aeronáutica, ficar entre os melhores e que a gente ia mudar de vida. Passei como 13º no teste físico e fiquei 40 a 45 dias de quarentena longe da família. No dia da formatura, eu pedi ela em casamento ali mesmo e fizeram a ala para nós. Saí com uma repreensão verbal e, um ano depois, a gente casou.

Eu sabia do risco e pedi mesmo assim. No seu negócio, o pedido que fica para depois é o da renovação. Esta semana, mande a 5 clientes que terminam o plano em dezembro: "Quer garantir o seu horário de janeiro?"

🔻 Comente CLIENTES que eu te ajudo a escrever o seu pedido.

Fotos: Robério Castro Fotografia

#empreendedorismo #historiareal #aeronautica #donodenegocio #vendas""",
  "alt": [
   "Liuri de farda ajoelhado com o anel no dia da formatura; texto sobre a ala e quase ser preso 4 dias.",
   "Liuri sorrindo no corredor da formatura; texto sobre a promessa feita aos 18 anos.",
   "Liuri de joelhos no pedido; texto sobre o 13º lugar no teste físico e a quarentena.",
   "A noiva surpresa com o pedido; texto: no dia da formatura, eu pedi ela em casamento.",
   "Militares fazendo a ala em continência; texto sobre saber do risco e pedir mesmo assim.",
   "O abraço depois do pedido; texto: repreensão verbal e casamento um ano depois.",
   "Beijo no casamento, ele de farda; texto com a mensagem de renovação para 5 clientes.",
   "Os noivos no casamento; chamada para comentar CLIENTES.",
  ],
 },
 {
  "hora": "22:15", "nome": "05-12 22h15 Minimalista: o aluno que parou ainda tem o seu número",
  "etapa": "valor", "pilar": 1, "pilar_txt": "1. Cliente todo mês", "cta_tipo": "comentário (CLIENTES)",
  "modelo": "Hook 4 imagens minimalista", "tipo": "minimalista",
  "historia": "nenhum trecho",
  "remodelado_de": None,
  "slides": [
   "O aluno que parou de treinar em setembro ainda tem o seu número salvo.",
   "Ninguém mandou mensagem quando ele faltou a segunda semana.",
   "Abra o WhatsApp e procure quem não aparece há 60 dias.",
   "Mande: \"Oi, [nome]. Guardei um horário na terça às 19h. Quer voltar?\"",
   "Uma mensagem, um horário e nenhum desconto.",
   "Comente CLIENTES que eu te mando as outras 2 mensagens de volta.",
  ],
  "fotos": [
   ("1Ts_IOQXxeN9KegyMeLTtvGicfk3O-Q3b", "IMG_0172.jpeg (taça de vinho na varanda, fim de dia)"),
   ("17Qpi937l1kNjSBo_H1xuFA7WADjEzVPv", "IMG_0253.HEIC (estrada sobre ponte vista do carro; converter de HEIC)"),
   ("1WgKRIV56SF3kFU0Aq-ZWDAK3Dl24nX38", "17-aeronautica-juramento-maos-WM.jpg"),
   ("1twHZxEZUo9kPSq2TjMrtbbRMYe0ml9UL", "IMG_9236.JPG (salão de palácio com piano)"),
  ],
  "legenda": """O aluno que parou de treinar em setembro ainda tem o seu número salvo.

Ele faltou uma semana, depois duas, e ninguém mandou mensagem. Na fisioterapia é o paciente que sumiu depois da 4ª sessão. Na barbearia, o cliente que cortava a cada 3 semanas e não volta desde outubro.

Hoje: procure no WhatsApp quem não aparece há 60 dias e mande uma mensagem com um horário pronto. Sem desconto.

🔻 Comente CLIENTES que eu te mando as outras 2 mensagens de volta.

#personaltrainer #fisioterapia #barbearia #fidelizacao #donodenegocio""",
  "alt": [
   "Taça de vinho na varanda ao fim do dia; texto sobre o aluno que parou em setembro.",
   "Estrada sobre ponte vista do carro; texto: ninguém mandou mensagem.",
   "Mãos no juramento militar; texto: procure quem não aparece há 60 dias.",
   "Salão de palácio; texto com a mensagem pronta para terça às 19h.",
   "Texto: uma mensagem, um horário e nenhum desconto.",
   "Texto: comente CLIENTES.",
  ],
 },
]

ROTEIROS = [
 {"titulo": "Roteiro 1 · CONEXÃO · Pilar 5 · Estrutura B (o recomendado para gravar hoje)", "etapa": "conexao",
  "blocos": [
   ("HOOK", "Eu cheguei a Lisboa sozinho e sem ninguém que me indicasse para nada."),
   ("EXPLICAÇÃO", "Se o seu mês depende de quem lembra de você, você conhece essa sensação: a agenda enche quando alguém te indica e esvazia quando ninguém lembra."),
   ("HISTÓRIA", "Eu vim com 300 €, num intercâmbio de 2 meses. Fiquei 3 meses sem cortar o cabelo, comendo pizza de supermercado. Trabalhei 12 horas por dia num restaurante e, no fim de semana, num clube da meia-noite às 8 da manhã. Ninguém me indicava, então eu tive de ir atrás de cada cliente. Em 2026, com massagem e sites, a minha empresa saiu de 1.500 € para 7.000 € por mês."),
   ("TAKE AWAY", "Escreva hoje 20 nomes de ex-clientes e mande uma mensagem a cada um até terça. Quer a mensagem que eu mandaria no seu lugar? Comente CLIENTES."),
  ]},
 {"titulo": "Roteiro 2 · VALOR · Pilar 1 · Estrutura A", "etapa": "valor",
  "blocos": [
   ("HOOK", "Você digita a mesma resposta de preço no WhatsApp 10 vezes por semana."),
   ("EXPLICAÇÃO", "O WhatsApp Business, que é gratuito, tem respostas rápidas. Você salva a resposta uma vez e chama com uma barra."),
   ("EXEMPLO", "Um personal pede ao ChatGPT 5 respostas curtas: preço, horários, primeira aula, local e como marcar. Cada uma termina com uma pergunta de marcação. Ele salva com os atalhos barra preço, barra horários, e assim por diante."),
   ("ENSINAR", "Abra Ferramentas comerciais, Respostas rápidas, Adicionar. Cole a resposta, crie o atalho e salve. Na conversa, digite a barra e escolha. Cabem 50. Quer que eu revise as suas? Comente CLIENTES."),
  ]},
 {"titulo": "Roteiro 3 · PROVA · Pilar 5 · Estrutura B", "etapa": "prova",
  "blocos": [
   ("HOOK", "Hoje, mais de 90 terapeutas estão na Lisboa Massagem, uma plataforma que eu construí."),
   ("EXPLICAÇÃO", "Eu não comecei com plataforma. Comecei atendendo, um cliente por vez."),
   ("HISTÓRIA", "Eu fiz o curso de massagem em 2017 e deixei a massagem parada por anos. Em Portugal eu trabalhei em restaurante, num clube e com Uber. Só em 2026 eu juntei a massagem com o que eu sabia de sites e marketing. Hoje a Lisboa Massagem tem mais de 90 terapeutas e as minhas plataformas cobram assinatura."),
   ("TAKE AWAY", "A habilidade que você tem parada pode ser o seu próximo produto. Liste hoje o que os clientes já te pedem e você não oferece. Comente CLIENTES que eu te ajudo a escolher por onde começar."),
  ]},
]

STORIES = [
 "Tela 1 (foto do dia ou selfie): \"Sábado. Fechando a semana com os números na mão.\"",
 "Tela 2 (texto): \"Pergunta sincera: quanto entrou no seu negócio esta semana? Não precisa responder, só saiba o número.\"",
 "Tela 3 (enquete): \"Você tem um salário fixo do seu negócio?\" Sim, todo mês / Não, tiro quando falta.",
 "Tela 4 (texto): \"Quem respondeu 'tiro quando falta': o post das 17:40 tem a conta em 4 passos.\"",
 "Tela 5 (caixa de pergunta): \"Qual é a pergunta que o seu cliente mais faz no WhatsApp?\"",
 "Tela 6 (texto + foto): \"Quer as suas respostas revisadas? Me manda CLIENTES no direct.\"",
]

PERFIS_HOJE = ["caiocarneiro", "alfredosoares", "thiagoconceroficial", "tallisgomes", "lucianolarrossa",
               "leandroladeiran", "camilafarani", "larissaabreu.pt", "socialwithpedro", "zicaassis"]

PESQUISA = [
 ("Two-Brain Business (@twobrainbusiness), donos de academia",
  "Os 5 pilares de retenção (resultados, fama, compatibilidade, consistência, indicações). Ponto prático: acompanhar quem paga e não aparece, rever o relatório todo mês e chamar logo quem está a sumir.",
  "Virou o 22:15 (o aluno que parou ainda tem o seu número: mensagem com horário pronto para quem não aparece há 60 dias) e a lição do 20:30 (pedir a renovação antes do plano acabar).",
  "https://twobrainbusiness.com/5-pillars-of-retention/", "Mike Warkentin, Two-Brain Business, 11/03/2024"),
 ("Alex Hormozi (@hormozi), preço de negócio de serviço",
  "Episódio 1002 do podcast The Game (25/09/2026): separar custo fixo de variável, preço a partir do custo, desconto de 10% para pagamento adiantado e usar o fim do ano para vender pacotes pagos à frente.",
  "Virou o 17:40 (separar custos fixos e pagar-se um salário) e a ideia para a próxima semana: vender janeiro pago à frente em dezembro, sem desconto grande.",
  "https://www.shortform.com/podcast/episode/the-game-w-alex-hormozi-2026-09-25-episode-summary-how-to-price-a-service-business-so-it-actually-makes-money-ep-1002", "resumo Shortform, 25/09/2026"),
 ("Thiago Concer (@thiagoconceroficial), vendas",
  "\"Não é o produto, é como vende\": método com rotina (indicadores, etapas de venda) e não aceitar o primeiro não.",
  "Virou o 12:40 (respostas prontas que sempre terminam numa pergunta de marcação) e o roteiro 2.",
  "https://sbtnews.sbt.com.br/noticia/economia/pivotando-nao-e-o-que-voce-vende-e-a-maneira-que-vende-defende-thiago-concer", "SBT News, Pivotando, 26/06/2024"),
]

FONTES_IA = [
 ("Preços do ChatGPT (Free 0 $, Plus 20 $ por mês)", "https://openAI.com/chatgpt/pricing"),
 ("WhatsApp Business: respostas rápidas (até 50, atalho com /)", "https://faq.whatsapp.com/1791149784551042/?cms_platform=android"),
 ("WhatsApp Business: o aplicativo é gratuito", "https://whatsappbusiness.com/pt-br/resources/faq/"),
]

e = html.escape


def doc_html():
    p = ['<html><head><meta charset="utf-8"><title>Plano 100k - 2026-12-05</title></head><body>']
    p.append("<h1>Plano 100k - 2026-12-05 (sábado)</h1>")
    p.append(f"<p><b>Funil da semana:</b> {e(FUNIL_SEMANA)}</p>")
    p.append("<p><b>Hoje:</b> primeiro dia no formato Darkgram. Esta rotina não renderizou nem agendou nada; os 5 carrosséis abaixo são montados pela tarefa \"Carrosséis Darkgram @liurialves\". "
             "Prova não entra no sábado (20:30 = conexão). Modelos testados hoje: Lista de recomendação, Padrão, Hook com tarja, Hook 4 imagens, Hook 4 imagens minimalista. "
             "Ficam para domingo e segunda: Frase central, Curiosidade, Notícia.</p>")
    p.append("<p><b>Remodelado hoje (14:20):</b> o carrossel com mais alcance dos últimos 30 dias no Buffer, \"Cheguei a Portugal sozinho, com 300 € e sem ninguém que me indicasse\" (08/11 20:30, 785 de alcance, 6 comentários, 6 envios). Gancho novo, sem o 300 € na capa.</p>")
    p.append("<p><b>Alcance recente (Buffer):</b> o Reel \"Segue @liurialves\" de 03/12 fez 1.225 de alcance, de longe o melhor da semana. Os carrosséis da semana ficaram entre 64 e 139. Gravar Reel continua sendo o que mais move o perfil.</p>")
    # (1) roteiro para gravar hoje
    r = ROTEIROS[0]
    p.append('<h2>(1) ROTEIRO PARA GRAVAR HOJE</h2>')
    p.append(f"<p><b>{e(r['titulo'])}</b></p>")
    for k, v in r["blocos"]:
        p.append(f"<p><b>{k}</b><br>{e(v)}</p>")
    # (2) carrosséis
    p.append("<h2>(2) CARROSSÉIS PARA O DARKGRAM</h2>")
    for c in CARROSSEIS:
        p.append(f"<h3>CARROSSEL [{c['hora']}]</h3>")
        p.append(f"<p>Nome: {e(c['nome'])}</p>")
        p.append(f"<p>Etapa do funil / pilar / tipo de CTA: {e(c['etapa'].replace('conexao','conexão'))} / {e(c['pilar_txt'])} / {e(c['cta_tipo'])}</p>")
        p.append(f"<p>Modelo Darkgram: {e(c['modelo'])}</p>")
        p.append(f"<p>Slides: {len(c['slides'])}</p>")
        p.append("<p>Texto dos slides:</p><ol>" + "".join(f"<li>{e(s)}</li>" for s in c["slides"]) + "</ol>")
        p.append("<p>Fotos:</p><ol>" + "".join(f"<li>{fid} · {e(n)}</li>" for fid, n in c["fotos"]) + "</ol>")
        p.append("<p>Legenda:</p><p>" + e(c["legenda"]).replace("\n", "<br>") + "</p>")
        p.append("<p>Alt text:</p><ol>" + "".join(f"<li>{e(a)}</li>" for a in c["alt"]) + "</ol>")
        if c["remodelado_de"]:
            p.append(f"<p><i>Remodelado de: {e(c['remodelado_de'])}</i></p>")
    p.append("<p><i>Notas para a montagem: fotos -WM são do Robério Castro (crédito já na legenda do 20:30); no 12:40, borrar URL e abas do notebook; HEIC converter para JPG; conferir na prancha se não aparece criança de terceiros.</i></p>")
    # (3) pesquisa
    p.append("<h2>(3) Pesquisa do dia: 3 perfis</h2>")
    for nome, ideia, uso, url, fonte in PESQUISA:
        p.append(f"<p><b>{e(nome)}</b><br>O que fazem: {e(ideia)}<br>Como virou conteúdo do Liuri: {e(uso)}<br>Fonte: <a href=\"{url}\">{e(fonte)}</a></p>")
    p.append("<p><b>Fontes conferidas para o 12:40 (IA prática):</b></p><ul>" + "".join(f"<li><a href=\"{u}\">{e(t)}</a></li>" for t, u in FONTES_IA) + "</ul>")
    # (4) roteiros
    p.append("<h2>(4) Roteiros de Reels (3)</h2><p>Hoje: 1 conexão · 1 valor · 1 prova.</p>")
    for r in ROTEIROS:
        p.append(f"<h3>{e(r['titulo'])}</h3>")
        for k, v in r["blocos"]:
            p.append(f"<p><b>{k}</b><br>{e(v)}</p>")
    # (5) stories
    p.append("<h2>(5) Stories do dia</h2><ol>" + "".join(f"<li>{e(s)}</li>" for s in STORIES) + "</ol>")
    # (6) perfis
    p.append("<h2>(6) 10 perfis para interagir hoje</h2><p>Comentário útil, nunca só emoji, nos primeiros 30 minutos do post.</p><ol>" + "".join(f"<li>@{x}</li>" for x in PERFIS_HOJE) + "</ol>")
    # (7) diário
    p.append("<h2>(7) Diário a preencher</h2><ul>"
             "<li>Gravei o Reel do dia? (sim/não, link):</li>"
             "<li>Quantas pessoas comentaram CLIENTES hoje:</li>"
             "<li>Quantas conversas no direct viraram call:</li>"
             "<li>Ex-clientes que eu chamei hoje (meta: 20 até terça):</li>"
             "<li>Fotos novas para mandar (rosto, trabalho, treino):</li>"
             "<li>Uma coisa que aprendi hoje:</li></ul>")
    p.append("<p><b>Para a semana 4 (06/12 a 12/12, janela de testes):</b> escolher os 5 ganchos que voltam, responder comentários em 1 hora, testar 1 horário diferente.</p>")
    p.append("</body></html>")
    return "\n".join(p)


def historico():
    H = f"{R}/estado/historico.json"
    h = json.load(open(H))
    for c in CARROSSEIS:
        h["posts"].append({
            "data": DIA, "perfil": "liurialves", "hora": c["hora"],
            "plano100k": "semana 3 (recomeço), dia 7", "tipo": c["tipo"],
            "funil_etapa": c["etapa"], "pilar_comprador": c["pilar"], "historia": c["historia"],
            "formato": "darkgram:" + c["modelo"], "cta_tipo": c["cta_tipo"], "remodelado_de": c["remodelado_de"],
            "palavra_cta": "CLIENTES", "toca_indicacao": c["hora"] == "14:20",
            "capa": c["slides"][0], "tema": c["nome"],
            "fotos": ["drive:" + fid + " (" + n.split(" (")[0] + ")" for fid, n in c["fotos"]],
            "legenda": c["legenda"], "slides": c["slides"], "status": "texto pronto para o Darkgram (sem render, sem Buffer)",
        })
    h["posts"].append({"data": DIA, "perfil": "liurialves", "plano100k": "semana 3 (recomeço), dia 7",
                       "palavra_cta": "CLIENTES", "tipo": "roteiros_reels", "toca_indicacao": False,
                       "roteiros": [{"titulo": r["titulo"], "funil_etapa": r["etapa"], "blocos": r["blocos"]} for r in ROTEIROS]})
    h["posts"].append({"data": DIA, "perfil": "liurialves", "tipo": "stories", "funil_etapa": "conexao",
                       "tema": "Sábado: salário fixo (enquete) e perguntas do WhatsApp (caixa)", "palavra_cta": "CLIENTES"})
    json.dump(h, open(H, "w"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    import sys
    open("/tmp/doc-2026-12-05.html", "w").write(doc_html())
    if "--historico" in sys.argv:
        historico()
    # verificações
    for c in CARROSSEIS:
        assert 5 <= len(c["slides"]) <= 8, c["hora"]
        assert 4 <= len(c["fotos"]) <= 12, c["hora"]
        assert len(c["alt"]) == len(c["slides"]), c["hora"]
        assert "Comente CLIENTES" in c["slides"][-1] and "Comente CLIENTES" in c["legenda"], c["hora"]
        txt = " ".join(c["slides"]) + c["legenda"]
        assert "—" not in txt and "–" not in txt, c["hora"]
        assert c["legenda"].strip().split("\n")[-1].count("#") == 5, c["hora"]
    todas = [f for c in CARROSSEIS for f, _ in c["fotos"]]
    assert len(todas) == len(set(todas)), "foto repetida no dia"
    print("ok", len(todas), "fotos")
