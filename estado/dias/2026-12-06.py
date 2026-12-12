"""Plano 100 mil, 06/12/2026 (domingo), 1º dia da semana 4 (janela de testes, 06/12 a 12/12).
PRIMEIRO DIA DA ESTRATÉGIA DE 05/12/2026: 3 carrosséis por dia (12:00 curiosidade com IA · 16:00 valor · 20:00 prova no domingo),
no máximo 1 post com imagens de IA. Esta rotina não renderiza nem agenda: escreve o texto para a tarefa "Carrosséis Darkgram".
Gera: /tmp/doc-2026-12-06.html (doc do dia) e, com --historico, acrescenta os 3 carrosséis + roteiros + stories ao historico.json.
"""
import json, html

R = "/home/claude/carrosseis"
DIA = "2026-12-06"
SEMANA = "semana 4 (janela de testes), dia 1"

CONTAGEM = ("Semana 06/12 a 12/12 (com os 3 de hoje): curiosidade 1/7 · valor 1/7 · conexão 0/3 · prova 1/4. "
            "Teto: 3 carrosséis por dia até o alcance médio subir 2 semanas seguidas.")

P = "Imagem fotorrealista vertical (4:5), sem texto, letreiro ou logotipo: "
NEG = " Cena recriada e fictícia, sem insígnias nacionais, sem rosto de pessoa real, textura de filme, grão leve."

CARROSSEIS = [
 {
  "hora": "12:00", "nome": "06-12 12h00 Curiosidade: os aviões que não voltaram (Abraham Wald)",
  "etapa": "curiosidade", "pilar": 2, "pilar_txt": "2. Erros do dono estagnado (lição) · alcance", "cta_tipo": "engajamento (comentar uma palavra)",
  "modelo": "Padrão", "tipo": "curiosidade", "imagens_ia": True,
  "historia": "parte 2, item 12 (4 anos na Aeronáutica, uma linha no slide 8)",
  "fato": "Abraham Wald e o viés de sobrevivência (Statistical Research Group, Columbia, 1942; memorandos de ~1943 publicados em 1980-81)",
  "slides": [
   "Na Segunda Guerra, um matemático mandou olhar para os aviões que nunca voltaram. (destaque: os aviões que nunca voltaram)",
   "Em 1942, a Universidade Columbia, em Nova York, montou um grupo de estatísticos para trabalhar para os militares americanos. Um deles era Abraham Wald.",
   "Os aviões voltavam das missões com marcas de tiro. A pergunta era onde pôr mais blindagem, porque cada quilo a mais pesa no voo.",
   "O reflexo de todo mundo era reforçar onde estavam os buracos. Só que aqueles eram os aviões que tinham conseguido voltar.",
   "Wald partiu de uma ideia simples: os tiros acertam o avião inteiro. Se um lugar quase nunca aparece furado nos que voltam, quem levou tiro ali caiu.",
   "Os relatórios dele, de 1943, só foram publicados em 1980 e 1981. Hoje esse erro tem nome: viés de sobrevivência.",
   "No seu negócio, o avião que voltou é o cliente que continua pagando. Quem sumiu não reclama, não responde pesquisa e não aparece no seu relatório.",
   "Eu servi 4 anos na Aeronáutica. Faça como o Wald e pergunte a quem parou: \"O que fez você parar? Pode ser sincero, eu quero melhorar.\"",
   "Qual foi o motivo do último cliente que sumiu do seu negócio? Escreva nos comentários em uma palavra.",
  ],
  "prompts": [
   (P + "bombardeiro bimotor de hélice dos anos 1940, genérico, parado numa pista de terra ao entardecer, fuselagem cravejada de furos de bala, fumaça saindo de um motor; um mecânico jovem de macacão sujo olha para os furos com espanto. Luz dramática de pôr do sol vinda de trás, alto contraste, céu laranja e sombras quase pretas." + NEG,
    P + "homem de 40 anos de terno escuro e óculos redondos dos anos 1940, personagem fictício, parado na beira de uma pista vazia, olhando para o céu com expressão intensa e preocupada, vento no casaco. Um único feixe de luz lateral no rosto, fundo de nuvens pesadas, alto contraste, clima de tensão." + NEG),
   (P + "sala de universidade dos anos 1940 à noite, quadro-negro coberto de riscos de giz ilegíveis, mesas de madeira com pilhas de papéis e réguas de cálculo, fumaça de cigarro no ar. Luz quente de uma luminária de mesa, cantos escuros, alto contraste." + NEG,
    P + "quatro homens de camisa social e gravata dos anos 1940 debruçados sobre uma mesa cheia de papéis e desenhos de silhuetas de aviões com pontos, rostos concentrados e cansados, mangas arregaçadas. Luz dura de cima, sombras fortes, tons sépia e preto." + NEG),
   (P + "hangar militar antigo, dois mecânicos de macacão contam furos de bala na asa de um avião de hélice, um deles aponta com o dedo, expressão séria. Luz entrando pela porta do hangar em feixes, poeira no ar, alto contraste." + NEG,
    P + "close de mãos sujas de graxa marcando pontos numa prancheta com o desenho de um avião visto de cima, sem letras nem números, lápis curto, luz dramática lateral, fundo escuro desfocado." + NEG),
   (P + "pista de pouso ao fim da tarde com poucos aviões de hélice estacionados e vários espaços vazios marcados no chão, um oficial sozinho de costas olhando o horizonte. Céu dramático, luz baixa, sombras longas, sensação de ausência." + NEG,
    P + "piloto jovem dos anos 1940 sentado no chão encostado na roda de um avião, rosto sujo de óleo, jaqueta de couro aberta, olhar perdido e exausto, capacete no colo. Luz de rim forte vinda de trás, rosto meio na sombra, alto contraste." + NEG),
   (P + "close de um motor radial de avião antigo intacto e limpo ao lado de uma fuselagem cheia de furos de bala, contraste entre o metal liso e o metal perfurado. Luz dura de cima, reflexos no metal, fundo preto." + NEG,
    P + "homem de óculos redondos dos anos 1940, personagem fictício, diante de uma mesa com o desenho de um avião coberto de pontos, expressão de descoberta, mão no queixo, olhos arregalados. Luz de luminária de baixo para cima, sombras dramáticas, tons quentes." + NEG),
   (P + "estante de arquivo empoeirada com pilhas de relatórios amarelados amarrados com barbante, capas sem texto legível, um feixe de luz cortando a poeira no ar. Alto contraste, tons âmbar e preto, clima de segredo guardado." + NEG,
    P + "mesa antiga com máquina de escrever, papéis carimbados com marcas ilegíveis, xícara de café fria e luminária acesa às 2 da manhã, janela escura ao fundo. Luz quente concentrada, resto da sala no escuro." + NEG),
   (P + "academia moderna à noite com um único homem treinando e vários aparelhos vazios em fila, espelhos refletindo o vazio. Luz fria de lâmpadas de teto, uma área iluminada e o resto em penumbra, alto contraste." + NEG,
    P + "personal trainer de 35 anos, camiseta preta, sentado num banco de academia olhando o celular com expressão preocupada, agenda de papel aberta ao lado sem texto legível, toalha no ombro. Luz lateral dura, fundo escuro desfocado, emoção forte no rosto." + NEG),
  ],
  "fotos": [
   ("1FKq9q_9FlO4h84SFRfShOvZtSJjIe7yg", "32-aeronautica-camuflado-frente-aviao-WM.jpg (slide 8; Liuri de camuflado em frente ao avião)"),
   ("1J1_6jEHXSmSMhF7SSphijr9XQJ3DaEdA", "18-aeronautica-base-aerea-fortaleza-continencia-WM.jpg (slide 9; Base Aérea de Fortaleza)"),
  ],
  "legenda": """Na Segunda Guerra, os aviões voltavam furados e o reflexo era blindar onde estavam os buracos.

Abraham Wald, matemático do grupo de estatística montado em 1942 na Universidade Columbia, olhou para o que faltava: os aviões que não voltaram. Se um lugar quase nunca aparecia furado nos que voltavam, era ali que um tiro derrubava. Os relatórios dele, de 1943, só foram publicados em 1980 e 1981. O desenho famoso do avião cheio de pontos vermelhos veio muito depois; o raciocínio está nos papéis dele.

No seu negócio acontece o mesmo. O aluno que continua elogia o treino. O que parou em outubro sabe o que te faz perder cliente, e ninguém perguntou a ele.

🔻 Qual foi o motivo do último cliente que sumiu? Escreva nos comentários em uma palavra.

Fotos dos slides 8 e 9: Robério Castro Fotografia

#curiosidades #historia #segundaguerra #donodenegocio #personaltrainer""",
  "alt": [
   "Ilustração de bombardeiro antigo cheio de furos de bala ao entardecer; texto sobre o matemático que mandou olhar os aviões que nunca voltaram.",
   "Ilustração de sala de universidade dos anos 1940; texto sobre o grupo de estatísticos da Universidade Columbia em 1942.",
   "Ilustração de mecânicos contando furos na asa; texto sobre onde pôr mais blindagem.",
   "Ilustração de pista com espaços vazios; texto: aqueles eram os aviões que tinham conseguido voltar.",
   "Ilustração de motor intacto ao lado de fuselagem furada; texto com o raciocínio de Wald.",
   "Ilustração de relatórios antigos empoeirados; texto: publicados em 1980 e 1981, viés de sobrevivência.",
   "Ilustração de academia vazia à noite; texto: quem sumiu não aparece no seu relatório.",
   "Liuri de camuflado em frente a um avião na Aeronáutica; texto com a pergunta para quem parou.",
   "Liuri fardado na Base Aérea; pergunta para comentar o motivo do último cliente que sumiu.",
  ],
 },
 {
  "hora": "16:00", "nome": "06-12 16h00 Valor: venda janeiro em dezembro, sem desconto",
  "etapa": "valor", "pilar": 3, "pilar_txt": "3. Oferta e preço", "cta_tipo": "comentário (CLIENTES)",
  "modelo": "Frase central", "tipo": "valor", "imagens_ia": False,
  "historia": "parte 2, item 13a (uma linha no slide 6: a loja que quebrou por misturar as contas)",
  "slides": [
   "O aluno que some no Natal volta em fevereiro, quando volta. Venda janeiro, fevereiro e março agora, em dezembro. (destaque: Venda janeiro, fevereiro e março agora)",
   "Passo 1. Abra a agenda e liste quem treina com você em dezembro. Marque quem tem o plano acabando em janeiro.",
   "Passo 2. Monte o pacote de janeiro a março pelo preço cheio, pago até 20/12. Exemplo ilustrativo: plano de 160 € por mês, pacote de 480 €.",
   "Passo 3. No lugar do desconto, dê um bônus que custa o seu tempo: uma avaliação em janeiro e um treino para as férias. Na fisioterapia, uma reavaliação. Na barbearia, a barba no 3º corte.",
   "Passo 4. Mande hoje: \"Oi, [nome]. Estou fechando a agenda de janeiro a março. Quem pagar até 20/12 garante o horário e a avaliação de janeiro. Reservo o seu?\"",
   "Passo 5. Guarde o dinheiro na conta da empresa e tire 160 € por mês. Fevereiro e março ainda não são seus. Eu já quebrei uma loja por gastar o caixa antes da hora.",
   "Comente CLIENTES que eu te chamo no direct e reviso a sua mensagem antes de você mandar.",
  ],
  "prompts": [],
  "fotos": [
   ("1hoNRGnpOZB2Tdq8iMS_2j-A7iRBld-cE", "IMG_0300.HEIC (capa; tela do MacBook com o calendário de dezembro de 2026 cheio; converter de HEIC, borrar abas e favoritos do navegador)"),
   ("1ADe8O_IpKNUfqpkRlbRFSu1HWJBdWhzN", "IMG_9513.JPG (slide 5; close do tronco, camiseta preta, parque)"),
   ("1068qCIUgltk1rtjOf8cSmh-nAMriWaC3", "IMG_9543.JPG (slide 7; selfie na academia, camiseta verde-oliva e fone)"),
  ],
  "legenda": """O aluno que some no Natal volta em fevereiro, quando volta.

Dezembro tem festa, viagem e conta extra. O personal perde a agenda de janeiro sem perceber, a fisio vê o paciente adiar a 5ª sessão e o barbeiro fica com a cadeira vazia na primeira semana do ano. Quem vende janeiro só em janeiro começa o ano correndo atrás.

Faça hoje: liste quem treina com você, monte o pacote de janeiro a março pelo preço cheio (exemplo ilustrativo: 3 x 160 € = 480 €), pago até 20/12, com um bônus que custa o seu tempo no lugar do desconto. Mande a mensagem do slide 5 e guarde o dinheiro na conta da empresa, tirando 160 € por mês.

Eu já quebrei uma loja por gastar o caixa antes da hora. Dinheiro de março é de março.

🔻 Comente CLIENTES que eu te chamo no direct e reviso a sua mensagem antes de você mandar.

#personaltrainer #fisioterapia #barbearia #donodenegocio #vendas""",
  "alt": [
   "Tela de notebook com o calendário de dezembro cheio; texto: venda janeiro, fevereiro e março agora.",
   "Texto do passo 1: liste quem treina com você em dezembro.",
   "Texto do passo 2: pacote de janeiro a março pelo preço cheio, exemplo de 480 €.",
   "Texto do passo 3: bônus que custa o seu tempo no lugar do desconto.",
   "Close do Liuri de camiseta preta no parque; texto com a mensagem pronta para o WhatsApp.",
   "Texto do passo 5: guardar o dinheiro e tirar 160 € por mês.",
   "Selfie do Liuri na academia; chamada para comentar CLIENTES.",
  ],
 },
 {
  "hora": "20:00", "nome": "06-12 20h00 Prova: 252 € em anúncios, 1.755 € em atendimentos",
  "etapa": "prova", "pilar": 5, "pilar_txt": "5. A minha história e as provas (lição do pilar 1)", "cta_tipo": "comentário (CLIENTES)",
  "modelo": "Hook com tarja", "tipo": "prova", "imagens_ia": False,
  "historia": "fato do playbook (FUNIL: 252 € em anúncios de mensagem → 1.755 € em atendimentos, 15 a 31/10/2026) + print IMG_9542 (painel de campanhas)",
  "slides": [
   "Coloquei 252 € em anúncios na segunda metade de outubro. Voltaram 1.755 € em atendimentos. (destaque: Voltaram 1.755 € em atendimentos)",
   "Foi de 15 a 31 de outubro de 2026, na massagem, com o anúncio feito por mim. O anúncio levava a pessoa direto para uma conversa comigo no WhatsApp.",
   "A conta: 1.755 € divididos por 252 €. Cada 1 € de anúncio voltou como cerca de 6,96 € em atendimentos.",
   "Nem todo anúncio acerta. Neste print do meu painel, uma campanha gastou 26,45 € e teve 752 cliques em ligações. Outra gastou 12,07 € e teve zero conversas.",
   "Por isso eu olho anúncio por anúncio. O número que eu olho é quanto volta por cada 1 € de anúncio.",
   "Faça esta semana: anote cada conversa que veio do anúncio e quanto ela pagou. No domingo, divida o que entrou pelo que gastou. Exemplo ilustrativo: 40 € de anúncio e 2 planos de 160 € dão 8 € por cada 1 €.",
   "Comente CLIENTES que eu te chamo no direct e faço a conta do seu anúncio com você.",
  ],
  "prompts": [],
  "fotos": [
   ("1xT6k04o7jm6UZ3zK9xTxzoPxB8CHf0Ht", "fc0bb5a4-c127-4e0e-911c-931d80d57d69.jpeg (capa; Liuri de camiseta preta e óculos encostado no carro; BORRAR A PLACA)"),
   ("1PKX9YtfZND5x1TNtLI-DanhG2QfB5Ed1", "IMG_9542.PNG (slide 4; print do painel de anúncios com 3 campanhas; cortar a barra de estado do celular)"),
   ("1ADhAlp0-GwDifSTI1hcXk6DomaIpL2jz", "70-lisboa-miradouro-castelo-sorrindo.jpg (slide 7; Liuri sorrindo no miradouro)"),
  ],
  "legenda": """Coloquei 252 € em anúncios na segunda metade de outubro. Voltaram 1.755 € em atendimentos.

Foi de 15 a 31 de outubro de 2026, na massagem, com o anúncio feito por mim e a conversa direto no meu WhatsApp. Fazendo a conta, cada 1 € voltou como cerca de 6,96 €. No mesmo painel tem anúncio que gastou 12,07 € e não trouxe nenhuma conversa. Esse anúncio está no print do slide 4.

O dono de negócio que diz que anúncio não funciona quase sempre olhou o preço do clique e nunca dividiu o que entrou pelo que gastou.

Faça esta semana: anote cada conversa que veio do anúncio e quanto ela pagou. No domingo, faça a divisão.

🔻 Comente CLIENTES que eu te chamo no direct e faço a conta do seu anúncio com você.

#anuncios #metaads #trafegopago #donodenegocio #personaltrainer""",
  "alt": [
   "Liuri de camiseta preta e óculos encostado num carro; tarja: 252 € em anúncios, 1.755 € em atendimentos.",
   "Texto: de 15 a 31 de outubro de 2026, anúncio que levava para o WhatsApp.",
   "Texto com a conta: cerca de 6,96 € por cada 1 €.",
   "Print do painel de anúncios com três campanhas; texto: uma teve 752 cliques, outra zero conversas.",
   "Texto: olhar anúncio por anúncio, quanto volta por cada 1 €.",
   "Texto com a tarefa da semana e o exemplo ilustrativo de 8 € por cada 1 €.",
   "Liuri sorrindo no miradouro do Castelo; chamada para comentar CLIENTES.",
  ],
 },
]

ROTEIROS = [
 {"titulo": "Roteiro 1 · CONEXÃO · Pilar 5 · Estrutura B (o recomendado para gravar hoje)", "etapa": "conexao",
  "blocos": [
   ("HOOK", "Teve uma época em que eu ia ao shopping só para usar o Wi-Fi."),
   ("EXPLICAÇÃO", "Eu e a minha namorada, hoje minha esposa, procurávamos na internet um jeito de ganhar dinheiro. A gente tinha dinheiro para um sorvete só, e dividia."),
   ("HISTÓRIA", "Eu tinha acabado de perder os dois empregos ao mesmo tempo. A gente decorou chinelo para vender, vendeu cosmético, vendeu joia. O que fez caixa foi vender água na praia, com uma bicicleta enferrujada. Hoje eu moro em Lisboa e, em 2026, a minha empresa saiu de 1.500 € para 7.000 € por mês."),
   ("TAKE AWAY", "Você não precisa de nada novo para sair do mesmo faturamento. Você já tem o WhatsApp e a lista de quem comprou de você. Mande 10 mensagens até amanhã. Quer a mensagem pronta? Comente CLIENTES."),
  ]},
 {"titulo": "Roteiro 2 · VALOR · Pilar 3 · Estrutura A", "etapa": "valor",
  "blocos": [
   ("HOOK", "O aluno que some no Natal volta em fevereiro, quando volta."),
   ("EXPLICAÇÃO", "Por isso eu venderia janeiro, fevereiro e março agora, em dezembro, pelo preço cheio, pago até dia 20."),
   ("EXEMPLO", "Um personal que cobra 160 € por mês monta o pacote de 480 €. No lugar de desconto, ele dá uma avaliação em janeiro e um treino para as férias. Na fisioterapia, uma reavaliação. Na barbearia, a barba no terceiro corte."),
   ("ENSINAR", "Liste hoje quem treina com você. Mande: estou fechando a agenda de janeiro a março, quem pagar até dia 20 garante o horário, reservo o seu? E guarde o dinheiro: tire 160 € por mês, porque março ainda não é seu. Quer que eu revise a sua mensagem? Comente CLIENTES."),
  ]},
 {"titulo": "Roteiro 3 · PROVA · Pilar 5 · Estrutura B", "etapa": "prova",
  "blocos": [
   ("HOOK", "Eu coloquei 252 € em anúncios e voltaram 1.755 € em atendimentos."),
   ("EXPLICAÇÃO", "Foi de 15 a 31 de outubro, na massagem, com o anúncio feito por mim, levando a pessoa direto para o meu WhatsApp."),
   ("HISTÓRIA", "Cada 1 € voltou como quase 7 €. Só que no mesmo painel eu tenho anúncio que gastou 12 € e não trouxe nenhuma conversa. Se eu olhasse só o preço do clique, eu ia achar que os dois eram bons."),
   ("TAKE AWAY", "Esta semana, anote cada conversa que veio do anúncio e quanto ela pagou. No domingo, divida o que entrou pelo que gastou. Quer fazer essa conta comigo? Comente CLIENTES."),
  ]},
]

STORIES = [
 "Tela 1 (selfie do domingo, foto real do dia): \"Domingo. Fechando a semana e montando dezembro.\"",
 "Tela 2 (texto sobre fundo escuro): \"Pergunta para quem tem aluno ou paciente: quantos já pagaram janeiro?\"",
 "Tela 3 (enquete): \"Você já vendeu janeiro para os seus clientes?\" Já vendi / Ainda não.",
 "Tela 4 (texto): \"Quem respondeu 'ainda não': o post das 16:00 tem a mensagem pronta, sem desconto.\"",
 "Tela 5 (caixa de pergunta): \"Por que o seu último cliente parou? Me conta numa frase.\"",
 "Tela 6 (texto + foto real): \"Quer que eu revise a sua mensagem de janeiro? Me manda CLIENTES no direct.\"",
]

PERFIS_HOJE = ["joeljota", "pedrosobral", "geracaodevalor", "ricamorim", "gustavocerbasi",
               "joaokepler", "twobrainbusiness", "victorconceicao", "ajenniferdepaula", "anaferreira.pt"]

PESQUISA = [
 ("@modocaverna (molde da curiosidade das 12:00)",
  "Capa com fato forte e um trecho em destaque, 9 slides de narrativa em sequência e virada no fim. A página do HypeAuditor não abriu hoje (erro do site); o molde segue o PLAYBOOK e a skill do Darkgram.",
  "Virou o 12:00: a história real de Abraham Wald contada em sequência e amarrada no cliente que sumiu.",
  "https://hypeauditor.com/pt/instagram/modocaverna/", "HypeAuditor (não abriu em 06/12/2026)"),
 ("@twobrainbusiness (Chris Cooper), donos de academia",
  "Contra o desconto no pagamento adiantado: o desconto obriga a ter mais clientes para faturar o mesmo, e o dinheiro adiantado costuma ser gasto antes da hora. Recomenda subir o valor por cliente.",
  "Virou o 16:00 (pacote de janeiro a março pelo preço cheio, bônus de tempo no lugar do desconto, tirar 160 € por mês da conta da empresa) e o roteiro 2.",
  "https://www.goodreads.com/author_blog_posts/24177626-how-to-kill-your-gym-the-paid-in-full-discount", "Chris Cooper, How to Kill Your Gym: The Paid-in-Full Discount, 23/10/2023"),
 ("@hormozi, preço de negócio de serviço",
  "Episódio 1002 do The Game (25/09/2026): usar o fim do ano para vender pacotes pagos à frente.",
  "Confirmou o timing do 16:00: vender o 1º trimestre em dezembro.",
  "https://www.shortform.com/podcast/episode/the-game-w-alex-hormozi-2026-09-25-episode-summary-how-to-price-a-service-business-so-it-actually-makes-money-ep-1002", "resumo Shortform, 25/09/2026"),
]

FONTES_FATO = [
 ("Bill Casselman, The Legend of Abraham Wald, AMS Feature Column, junho de 2016 (grupo formado no verão de 1942 em Columbia; memorandos de ~1943 publicados em 1980-81; o desenho famoso e a frase 'blindem o motor' não estão nos papéis dele)", "https://www.ams.org/samplings/feature-column/fc-2016-06"),
 ("Abraham Wald, Wikipedia", "https://en.wikipedia.org/wiki/Abraham_Wald"),
]

e = html.escape


def doc_html():
    p = ['<html><head><meta charset="utf-8"><title>Plano 100k - 2026-12-06</title></head><body>']
    p.append("<h1>Plano 100k - 2026-12-06 (domingo)</h1>")
    p.append(f"<p><b>Contagem da semana:</b> {e(CONTAGEM)}</p>")
    p.append("<p><b>Hoje:</b> primeiro dia da estratégia de 05/12 (3 carrosséis, perfil sem excesso de IA). Só o das 12:00 usa imagens de IA "
             "(slides 1 a 7) e termina com fotos reais do Liuri nos slides 8 e 9. O das 16:00 e o das 20:00 usam só fotos reais. "
             "Domingo = PROVA às 20:00. Nenhum post cita a mentoria pelo nome. Nada foi renderizado nem agendado no Buffer.</p>")
    p.append("<p><b>Pedido ao dono:</b> o print da campanha de 15 a 31/10 (252 € → 1.755 €) não está na pasta prova-social; o post das 20:00 usa o print do painel com outras 3 campanhas (IMG_9542). Se puder, mande o print dessa campanha para a próxima prova.</p>")
    r = ROTEIROS[0]
    p.append('<h2>(1) ROTEIRO PARA GRAVAR HOJE</h2>')
    p.append(f"<p><b>{e(r['titulo'])}</b></p>")
    for k, v in r["blocos"]:
        p.append(f"<p><b>{k}</b><br>{e(v)}</p>")
    p.append("<h2>(2) CARROSSÉIS PARA O DARKGRAM</h2>")
    for c in CARROSSEIS:
        p.append(f"<h3>CARROSSEL [{c['hora']}]</h3>")
        p.append(f"<p>Nome: {e(c['nome'])}</p>")
        et = {"conexao": "conexão"}.get(c["etapa"], c["etapa"])
        p.append(f"<p>Etapa do funil / pilar / tipo de CTA: {e(et)} / {e(c['pilar_txt'])} / {e(c['cta_tipo'])}</p>")
        p.append(f"<p>Modelo Darkgram: {e(c['modelo'])}</p>")
        p.append(f"<p>Slides: {len(c['slides'])}</p>")
        p.append("<p>Texto dos slides:</p><ol>" + "".join(f"<li>{e(s)}</li>" for s in c["slides"]) + "</ol>")
        if c["prompts"]:
            p.append("<p>Imagens IA:</p><ol>")
            for i, (esq, dir_) in enumerate(c["prompts"], 1):
                p.append(f"<li>Slide {i}<br>Esquerda: {e(esq)}<br>Direita: {e(dir_)}</li>")
            p.append("</ol>")
        else:
            p.append("<p>Imagens IA: nenhuma</p>")
        p.append("<p>Fotos:</p><ol>" + "".join(f"<li>{fid} · {e(n)}</li>" for fid, n in c["fotos"]) + "</ol>")
        p.append("<p>Legenda:</p><p>" + e(c["legenda"]).replace("\n", "<br>") + "</p>")
        p.append("<p>Alt text:</p><ol>" + "".join(f"<li>{e(a)}</li>" for a in c["alt"]) + "</ol>")
    p.append("<p><i>Notas para a montagem: fotos -WM são do Robério Castro (crédito já na legenda do 12:00); no 16:00, converter IMG_0300 de HEIC e borrar abas e favoritos do navegador; no 20:00, borrar a placa do carro na capa e cortar a barra de estado do print; conferir em cada foto se não aparece criança de terceiros.</i></p>")
    p.append("<h2>(3) Pesquisa do dia</h2>")
    for nome, ideia, uso, url, fonte in PESQUISA:
        p.append(f"<p><b>{e(nome)}</b><br>O que fazem: {e(ideia)}<br>Como virou conteúdo do Liuri: {e(uso)}<br>Fonte: <a href=\"{url}\">{e(fonte)}</a></p>")
    p.append("<p><b>Fato da curiosidade (12:00), conferido em 06/12/2026:</b></p><ul>" + "".join(f"<li><a href=\"{u}\">{e(t)}</a></li>" for t, u in FONTES_FATO) + "</ul>")
    p.append("<p>Cuidado aplicado: a versão popular diz que Wald mandou blindar os motores; isso não está documentado nos papéis dele, por isso o carrossel conta só o raciocínio (olhar para os aviões que não voltaram) e as datas.</p>")
    p.append("<h2>(4) Roteiros de Reels (3)</h2><p>Hoje: 1 conexão · 1 valor · 1 prova. Cada um termina em \"Comente CLIENTES\".</p>")
    for r in ROTEIROS:
        p.append(f"<h3>{e(r['titulo'])}</h3>")
        for k, v in r["blocos"]:
            p.append(f"<p><b>{k}</b><br>{e(v)}</p>")
    p.append("<h2>(5) Stories do dia</h2><ol>" + "".join(f"<li>{e(s)}</li>" for s in STORIES) + "</ol>")
    p.append("<h2>(6) 10 perfis para interagir hoje</h2><p>Comentário útil, nunca só emoji, nos primeiros 30 minutos do post.</p><ol>" + "".join(f"<li>@{x}</li>" for x in PERFIS_HOJE) + "</ol>")
    p.append("<h2>(7) Diário a preencher</h2><ul>"
             "<li>Gravei o Reel do dia? (sim/não, link):</li>"
             "<li>Quantas pessoas comentaram CLIENTES hoje:</li>"
             "<li>Quantos comentários no post de curiosidade (12:00):</li>"
             "<li>Quantas conversas no direct viraram call:</li>"
             "<li>Clientes que já pagaram janeiro (meta: pacote vendido até 20/12):</li>"
             "<li>Print novo para a pasta prova-social:</li>"
             "<li>Uma coisa que aprendi hoje:</li></ul>")
    p.append("<p><b>Semana 4 (06/12 a 12/12, janela de testes):</b> responder comentários em 1 hora, anotar o alcance de não seguidores de cada post e comparar curiosidade, valor e prova no fim da semana.</p>")
    p.append("</body></html>")
    return "\n".join(p)


def historico():
    H = f"{R}/estado/historico.json"
    h = json.load(open(H))
    for c in CARROSSEIS:
        h["posts"].append({
            "data": DIA, "perfil": "liurialves", "hora": c["hora"], "plano100k": SEMANA, "tipo": c["tipo"],
            "funil_etapa": c["etapa"], "pilar_comprador": c["pilar"], "historia": c["historia"],
            "formato": "darkgram:" + c["modelo"], "imagens_ia": c["imagens_ia"], "cta_tipo": c["cta_tipo"],
            "fato_curiosidade": c.get("fato"), "remodelado_de": None,
            "palavra_cta": None if c["etapa"] == "curiosidade" else "CLIENTES", "toca_indicacao": False,
            "capa": c["slides"][0].split(" (destaque:")[0], "tema": c["nome"],
            "fotos": ["drive:" + fid + " (" + n.split(" (")[0] + ")" for fid, n in c["fotos"]],
            "legenda": c["legenda"], "slides": c["slides"], "status": "texto pronto para o Darkgram (sem render, sem Buffer)",
        })
    h["posts"].append({"data": DIA, "perfil": "liurialves", "plano100k": SEMANA, "palavra_cta": "CLIENTES",
                       "tipo": "roteiros_reels", "toca_indicacao": False,
                       "historia": "parte 1, itens 2 (dois empregos), 3 (chinelo, cosmético, joia, água na praia), 4 (Wi-Fi do shopping, sorvete dividido); parte 2, item 20",
                       "roteiros": [{"titulo": r["titulo"], "funil_etapa": r["etapa"], "blocos": r["blocos"]} for r in ROTEIROS]})
    h["posts"].append({"data": DIA, "perfil": "liurialves", "tipo": "stories", "funil_etapa": "valor",
                       "tema": "Domingo: vender janeiro (enquete) e por que o último cliente parou (caixa)", "palavra_cta": "CLIENTES"})
    json.dump(h, open(H, "w"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    import sys
    open("/tmp/doc-2026-12-06.html", "w").write(doc_html())
    if "--historico" in sys.argv:
        historico()
    for c in CARROSSEIS:
        n = len(c["slides"])
        assert (n == 9) if c["hora"] == "12:00" else (5 <= n <= 8), c["hora"]
        assert len(c["alt"]) == n, c["hora"]
        assert "(destaque:" in c["slides"][0], c["hora"]
        txt = " ".join(c["slides"]) + c["legenda"] + " ".join(a + b for a, b in c["prompts"])
        assert "—" not in txt and "–" not in txt and "!" not in txt, c["hora"]
        assert c["legenda"].strip().split("\n")[-1].count("#") == 5, c["hora"]
        if c["etapa"] != "curiosidade":
            assert "Comente CLIENTES" in c["slides"][-1] and "Comente CLIENTES" in c["legenda"], c["hora"]
            assert not c["prompts"]
        else:
            assert len(c["prompts"]) == 7 and all(x.startswith(P) and y.startswith(P) for x, y in c["prompts"])
    for r in ROTEIROS:
        assert r["blocos"][-1][1].endswith("Comente CLIENTES."), r["titulo"]
    todas = [f for c in CARROSSEIS for f, _ in c["fotos"]]
    assert len(todas) == len(set(todas)), "foto repetida no dia"
    print("ok", len(todas), "fotos")
