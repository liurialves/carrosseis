"""Plano 100 mil, semana 3 recomeçada (29/11 a 05/12), dia 6: 04/12/2026, sexta-feira.
Grade do topo do PLAYBOOK (diagnóstico de 29/11, 7 posts). Testes do dia (calendário da semana 3): T3 (10:30) + T5 (22:15).
10:30 T3 carrossel curto (4 slides): 3 mensagens para quem curtiu e não comprou · 12:40 vencedor: o gerente amigo e os 100 € de
presente (fila nº 4, item 18) · 14:20 vencedor: a prova que eu não estudei e a saída da Aeronáutica (item 12, trecho nunca usado como
gancho) · 17:40 valor híbrido: a bio em 3 linhas (cena real: o reposicionamento do perfil em 28/10) · 19:10 legenda: "mais um vídeo
grátis não te tira do lugar" (molde: comparação com as alternativas do Documento de Clareza da Oferta) · 20:30 PROVA (sexta) REMODELADA
do 30/11 20:30 ("Em fevereiro, a massagem me custava 428 €...", 94 de alcance, o melhor carrossel dos 30 dias ainda não replicado):
mesmo molde (rosto na capa + antes → depois em número + planilha), número novo (fev/mar/abr parado → maio 5.027 €), lição nova ·
22:15 T5 pai que empreende: o segundo filho quase nasceu num café (item 14 + 11 + 13).
Sem material novo no Drive (prova-social, clonar-ia, referencias-99hud, repost-modocaverna): sem repost, sem IA.
Indicação: 0 de 7 posts. Mentoria pelo nome: nenhum post do feed (só o roteiro 5).
CTA: 10:30 salvar · 12:40 comentário · 14:20 salvar · 17:40 comentário · 19:10 envio · 20:30 comentário (A/B dia par = A) · 22:15 envio.
"""
import json, os, subprocess, shutil, sys
from PIL import Image, ImageDraw, ImageFont
R = "/home/claude/carrosseis"
S = "/tmp/claude-0/-home-claude-carrosseis/09c9d363-6a3a-500c-82ba-9e909256382f/scratchpad"
DIA = "2026-12-04"
D = lambda x: f"/tmp/d04/{x}.jpg"
P = lambda x: f"/tmp/px04/pexels-{x}.jpg"
FL = lambda x: f"{R}/assets/fotos-liuri/{x}"
PLAN = "/tmp/d04/print-prova-planilha-fev-mai.png"


def planilha():
    """Tabela gerada a partir da aba 'Graficos ' da planilha_massagens (consultada em 04/12/2026)."""
    W, H = 1080, 1350
    im = Image.new("RGB", (W, H), (246, 246, 242)); d = ImageDraw.Draw(im)
    f = lambda t, p="Bold": (lambda x: (x.set_variation_by_name(p) if hasattr(x, "set_variation_by_name") else None, x)[1])(
        ImageFont.truetype(f"{R}/assets/fonts/Inter.ttf", t))
    d.text((70, 330), "PLANILHA DA MASSAGEM · 2026", font=f(40), fill=(20, 20, 20))
    d.text((70, 385), "Receita do mês (aba de resumo)", font=f(28, "Regular"), fill=(90, 90, 90))
    cols = [70, 330, 560, 800]; y = 470
    for i, h in enumerate(["Mês", "Atendimentos", "Receita", "Por atendimento"]):
        d.text((cols[i], y), h, font=f(26), fill=(110, 110, 110))
    rows = [("Fevereiro", "30", "2.720 €", "90,67 €"), ("Março", "29", "2.560 €", "88,28 €"),
            ("Abril", "26", "2.840 €", "109,23 €"), ("Maio", "38", "5.027 €", "132,29 €")]
    y += 60
    for r in rows:
        if r[0] == "Maio":
            d.rectangle([50, y - 18, W - 50, y + 62], fill=(245, 197, 24))
        d.line([50, y - 20, W - 50, y - 20], fill=(210, 210, 205), width=2)
        for i, v in enumerate(r):
            d.text((cols[i], y), v, font=f(38 if i else 36), fill=(15, 15, 15))
        y += 100
    d.text((70, y + 20), "Fonte: a minha planilha de atendimentos.", font=f(24, "Regular"), fill=(110, 110, 110))
    im.save(PLAN)


# 1) 10:30 T3 carrossel curto (4 slides), valor pilar 1, CTA = SALVAR + CLIENTES
t3 = {"slides": [
  {"tipo": "foto", "foto": D("hp40"), "foco_y": 0.35, "grande": True, "arraste": True,
   "faixa": "PERSONAL, FISIO, BARBEIRO",
   "texto": "QUEM CURTIU O SEU POST E NÃO COMPROU AINDA NÃO RECEBEU NENHUMA MENSAGEM SUA."},
  {"tipo": "branco", "blocos": [["t", "MANDE HOJE"], ["h", "3 MENSAGENS, SEM PREÇO NA PRIMEIRA"], ["esp", 8],
   ["n", "1. Para quem curtiu: \"Oi, [nome]! Vi que você curtiu o post sobre [tema]. É algo que você quer resolver agora?\""],
   ["n", "2. Para quem respondeu um story: \"Obrigado pela resposta! Posso te explicar como funciona o [plano] em 3 linhas?\""],
   ["n", "3. Para quem perguntou o preço e sumiu: \"Ficou alguma dúvida sobre o valor? Te explico em 1 minuto o que está incluído.\""]]},
  {"tipo": "branco", "blocos": [["t", "EXEMPLO ILUSTRATIVO"], ["h", "UMA FISIO, NUMA TERÇA"], ["esp", 8],
   ["n", "\"Oi, [nome]! Vi que você curtiu o post sobre dor lombar. É algo que te incomoda hoje?\""],
   ["n", "Regra: 10 mensagens por dia, de segunda a sexta, antes do primeiro paciente. Anote quem respondeu."]]},
  {"tipo": "foto", "foto": P("6669795"), "foco_y": 0.45, "faixa": "SALVE E MANDE ANTES DO ALMOÇO",
   "texto": "QUEM RESPONDE JÁ ESTÁ PERTO DE COMPRAR.", "destaque": "COMENTE CLIENTES QUE EU TE CHAMO NO DIRECT."},
]}

# 2) 12:40 VENCEDOR, os 100 € de presente (fila nº 4, item 18), conexão pilar 6 + lição pilar 1, CTA = COMENTÁRIO
presente = {"slides": [
  {"tipo": "foto", "foto": D("hp70"), "foco_y": 0.3, "grande": True, "arraste": True,
   "faixa": "LISBOA, OS PRIMEIROS ANOS",
   "texto": "UM GERENTE AMIGO ME DEU 100 € DE PRESENTE. EU CHOREI."},
  {"tipo": "foto", "foto": D("img0110"), "foco_y": 0.55, "faixa": "A CONTA DO MÊS",
   "texto": "EU PRECISAVA DE 800 A 900 € PARA VIVER.", "destaque": "RECEBIA 700 €."},
  {"tipo": "foto", "foto": P("11618967"), "foco_y": 0.35, "faixa": "O QUE FALTAVA",
   "texto": "UM EX-GERENTE, MEU AMIGO, ME EMPRESTAVA DINHEIRO.", "destaque": "TODO MÊS."},
  {"tipo": "foto", "foto": P("34862518"), "foco_y": 0.45, "faixa": "UM DIA",
   "texto": "ELE ME DEU 100 €.", "destaque": "DE PRESENTE."},
  {"tipo": "foto", "foto": D("img0010"), "foco_y": 0.45, "faixa": "O QUE EU SENTI",
   "texto": "EU CHOREI. NÃO PELO DINHEIRO.", "destaque": "POR SABER QUE ALGUÉM SE PREOCUPAVA COMIGO."},
  {"tipo": "branco", "blocos": [
   ["h", "O SEU CLIENTE TAMBÉM LEMBRA DE QUEM SE PREOCUPOU COM ELE."], ["esp", 8],
   ["n", "48 horas depois de cada atendimento, mande 1 mensagem sem oferta nenhuma."],
   ["n", "Exemplo ilustrativo de uma fisio: \"Oi, [nome]. Como ficou o joelho depois da sessão de terça? Se doer ao subir escada, me avise.\""],
   ["n", "Personal: \"Como você acordou depois do treino de perna?\""]]},
  {"tipo": "foto", "foto": D("hp71"), "foco_y": 0.3, "faixa": "QUEM TE LEMBROU SEM VENDER?",
   "texto": "CONTE NOS COMENTÁRIOS E ESCREVA CLIENTES.", "destaque": "EU TE CHAMO NO DIRECT."},
]}

# 3) 14:20 VENCEDOR, a prova que eu não estudei (item 12), conexão pilar 5 + lição pilar 2, CTA = SALVAR
prova_aero = {"slides": [
  {"tipo": "foto", "foto": D("hp42"), "foco_y": 0.3, "grande": True, "arraste": True,
   "faixa": "4 ANOS DE FARDA",
   "texto": "EU NÃO ESTUDEI PARA A PROVA QUE ME LEVARIA AO PRÓXIMO NÍVEL. NÃO PASSEI. E SAÍ."},
  {"tipo": "foto", "foto": D("hp18"), "foco_y": 0.4, "faixa": "DEPOIS DE 4 ANOS",
   "texto": "EU JÁ NÃO ME SENTIA BEM NA AERONÁUTICA.", "destaque": "E NÃO HAVIA MAIS O QUE APRENDER ALI."},
  {"tipo": "foto", "foto": P("9323598"), "foco_y": 0.5, "faixa": "PARA TUDO, UMA AUTORIZAÇÃO",
   "texto": "PARA TIRAR FÉRIAS OU SAIR DA CIDADE, EU PRECISAVA PEDIR AUTORIZAÇÃO."},
  {"tipo": "foto", "foto": P("7013904"), "foco_y": 0.5, "faixa": "A PROVA",
   "texto": "ELA ME LEVARIA A OUTRO NÍVEL.", "destaque": "EU NÃO ESTUDEI. NÃO PASSEI."},
  {"tipo": "foto", "foto": P("5962471"), "foco_y": 0.5, "faixa": "O QUE EU FIZ DEPOIS",
   "texto": "SAÍ E FUI FAZER UBER NO BRASIL PARA FATURAR.", "destaque": "JÁ COM A IDEIA DE MORAR FORA."},
  {"tipo": "branco", "blocos": [
   ["h", "NÃO ESTUDAR FOI A MINHA DECISÃO. EU SÓ NÃO DISSE EM VOZ ALTA."], ["esp", 8],
   ["n", "O dono parado faz igual: o preço está o mesmo há 2 anos e ninguém decidiu isso, só foi ficando."],
   ["n", "Escreva hoje a decisão que você adia há mais de 3 meses e ponha uma data nesta semana."],
   ["n", "Exemplo ilustrativo de uma barbearia: o corte sobe de 15 € para 17 € na segunda, com aviso aos clientes no sábado."]]},
  {"tipo": "foto", "foto": P("10040651"), "foco_y": 0.5, "faixa": "SALVE E ESCREVA A SUA DATA",
   "texto": "QUAL DECISÃO VOCÊ ESTÁ ADIANDO?", "destaque": "COMENTE CLIENTES QUE EU TE CHAMO NO DIRECT."},
]}

# 4) 17:40 VALOR HÍBRIDO, pilar 1, a bio em 3 linhas, CTA = COMENTÁRIO
bio = {"slides": [
  {"tipo": "foto", "foto": D("img9544"), "foco_y": 0.3, "grande": True, "arraste": True,
   "faixa": "PERSONAL, FISIO, BARBEARIA",
   "texto": "QUEM ENTRA NO SEU PERFIL DECIDE NA BIO SE TE CHAMA. A SUA BIO DIZ O QUE ELE FAZ AGORA?"},
  {"tipo": "foto", "foto": FL("capa-48mil-plataformas.jpg"), "foco_y": 0.35, "faixa": "O QUE EU FIZ NO MEU",
   "texto": "QUANDO EU MUDEI O MEU PERFIL, A BIO GANHOU 3 LINHAS: PARA QUEM, O QUE EU FAÇO E O QUE FAZER AGORA.",
   "destaque": "EU ACREDITO QUE BIO NÃO É CURRÍCULO."},
  {"tipo": "branco", "blocos": [["t", "LINHA 1"], ["h", "PARA QUEM + O RESULTADO"], ["esp", 8],
   ["n", "Exemplo ilustrativo de um personal: \"Treino para homens de 30+ que querem perder a barriga sem largar o trabalho.\""],
   ["n", "Nada de \"apaixonado por saúde\". O cliente procura o problema dele, não o seu currículo."]]},
  {"tipo": "branco", "blocos": [["t", "LINHA 2"], ["h", "ONDE E O QUE TE DIFERENCIA"], ["esp", 8],
   ["n", "Exemplo ilustrativo de uma fisio: \"Fisioterapia da coluna em Almada · avaliação completa na 1ª sessão.\""],
   ["n", "Ponha o bairro ou a cidade. Quem procura perto de casa decide por aí."]]},
  {"tipo": "branco", "blocos": [["t", "LINHA 3"], ["h", "O PRÓXIMO PASSO, COM 1 PALAVRA"], ["esp", 8],
   ["n", "Exemplo ilustrativo de uma barbearia: \"Mande CORTE no WhatsApp e escolha o horário.\""],
   ["n", "E o link da bio abre direto o WhatsApp, com a mensagem já escrita."]]},
  {"tipo": "branco", "blocos": [["t", "ANTES DE SALVAR"], ["h", "CONFIRA 4 COISAS"], ["esp", 8],
   ["n", "1. Um estranho entende em 3 segundos o que você vende?"],
   ["n", "2. Tem a cidade ou o bairro? 3. Tem 1 palavra para mandar?"],
   ["n", "4. Você tocou no link e ele abriu o WhatsApp?"]]},
  {"tipo": "foto", "foto": P("9787927"), "foco_y": 0.5, "faixa": "LEVA 20 MINUTOS",
   "texto": "COMENTE CLIENTES E A SUA ÁREA.", "destaque": "EU LEIO A SUA BIO E TE DIGO NO DIRECT O QUE TROCAR."},
]}

# 5) 19:10 LEGENDA, bandeira falada, pilar 2, CTA = ENVIO (rosto do Liuri em cima, em todos)
legenda = {"slides": [
 {"fotos": [D("hp53"), P("17115911")], "foco": [0.35, 0.5], "textos": ["Eu acho que mais um vídeo grátis", "não te tira do mesmo faturamento."]},
 {"fotos": [D("img9331"), P("7128661")], "foco": [0.25, 0.5], "textos": ["Cada vídeo ensina uma coisa diferente", "e nenhum continua o anterior."]},
 {"fotos": [D("img9332"), P("27684598")], "foco": [0.3, 0.45], "textos": ["O personal assiste 10 aulas de anúncio", "e não sobe nenhum."]},
 {"fotos": [D("img9334"), P("20860618")], "foco": [0.3, 0.4], "textos": ["A fisio aprende o que é funil", "e a bio continua igual."]},
 {"fotos": [D("img223c"), P("30547689")], "foco": [0.4, 0.45], "textos": ["O barbeiro salva 50 posts de dicas", "e a cadeira fica vazia na terça."]},
 {"fotos": [D("img0069"), P("33497810")], "foco": [0.3, 0.5], "textos": ["O que falta não é mais informação.", "É alguém olhar o seu caso de perto."]},
 {"fotos": [D("img0385"), P("7657419")], "foco": [0.35, 0.5], "textos": ["Escolha 1 coisa que você já aprendeu", "e aplique antes de assistir outra."]},
 {"fotos": [D("img9543"), P("4473873")], "foco": [0.4, 0.45], "textos": ["Envie para quem vive salvando dica", "e comente CLIENTES."]},
]}

# 6) 20:30 PROVA (sexta), REMODELADA do 30/11 20:30, pilar 5, A/B dia par = A "Comente CLIENTES", CTA = COMENTÁRIO
prova = {"slides": [
  {"tipo": "foto", "foto": FL("dunas-punhos-camisa-preta-2.jpg"), "foco_y": 0.3, "grande": True, "arraste": True,
   "faixa": "PROVA · A PLANILHA DA MASSAGEM",
   "texto": "FEVEREIRO, MARÇO E ABRIL: EU FIQUEI PARADO ENTRE 2.560 € E 2.840 €. EM MAIO, 5.027 €."},
  {"tipo": "foto", "foto": PLAN, "foco_y": 0.42, "faixa": "OS NÚMEROS",
   "texto": "3 MESES NO MESMO LUGAR.", "destaque": "FEV 2.720 € · MAR 2.560 € · ABR 2.840 €."},
  {"tipo": "foto", "foto": P("35546238"), "foco_y": 0.45, "faixa": "O QUE MUDOU EM MAIO",
   "texto": "38 ATENDIMENTOS, CONTRA 26 EM ABRIL.", "destaque": "CADA UM RENDEU 132,29 €, CONTRA 109,23 €."},
  {"tipo": "foto", "foto": P("8296982"), "foco_y": 0.45, "faixa": "DEPOIS DE MAIO",
   "texto": "JUNHO, 5.650 €. JULHO, 6.890 €.", "destaque": "OUTUBRO, 6.965 €: O MELHOR MÊS DO ANO."},
  {"tipo": "foto", "foto": P("7715180"), "foco_y": 0.4, "faixa": "QUEM FAZIA",
   "texto": "EU, SOZINHO: O CONTEÚDO, OS ANÚNCIOS E O ATENDIMENTO.", "destaque": "NENHUM MÊS DESSES CAIU DO CÉU."},
  {"tipo": "branco", "blocos": [
   ["h", "SE O SEU NÚMERO NÃO MEXE HÁ 3 MESES, OLHE 2 COISAS."], ["esp", 8],
   ["n", "Quantos atendimentos entraram em cada mês. E quanto rendeu cada um (o que entrou ÷ atendimentos)."],
   ["n", "Exemplo ilustrativo de um personal: setembro 28 alunos a 85 €, outubro 29 a 85 €, novembro 28 a 85 €. O que não mexeu é por onde você começa."]]},
  {"tipo": "foto", "foto": P("29509484"), "foco_y": 0.45, "faixa": "COMENTE CLIENTES",
   "texto": "E OS SEUS 3 ÚLTIMOS MESES.", "destaque": "EU TE RESPONDO NO DIRECT."},
]}

# 7) 22:15 T5 pai que empreende (itens 11, 13, 14), conexão pilar 6 + lição pilar 4, CTA = ENVIO
pai = {"slides": [
  {"tipo": "foto", "foto": D("hp05"), "foco_y": 0.3, "grande": True, "arraste": True,
   "faixa": "PAI DE DOIS, EM LISBOA",
   "texto": "O MEU SEGUNDO FILHO QUASE NASCEU NUM CAFÉ EM LISBOA."},
  {"tipo": "foto", "foto": D("bebe3e7b"), "foco_y": 0.3, "faixa": "O PRIMEIRO",
   "texto": "CASEI UM ANO DEPOIS DA FORMATURA.", "destaque": "UM ANO DEPOIS, NASCEU O PRIMEIRO FILHO."},
  {"tipo": "foto", "foto": D("hp66"), "foco_y": 0.55, "faixa": "PORTUGAL",
   "texto": "EU VIM NA FRENTE, SOZINHO, COM 300 €.", "destaque": "A FAMÍLIA CHEGOU 3 MESES DEPOIS."},
  {"tipo": "foto", "foto": P("34989773"), "foco_y": 0.5, "faixa": "NO DIA EM QUE ELES CHEGARAM",
   "texto": "CONSEGUIMOS UM QUARTO. UM SÓ, PARA TODOS.", "destaque": "COM UM BEBÊ E O SEGUNDO A CAMINHO."},
  {"tipo": "foto", "foto": P("20157775"), "foco_y": 0.5, "faixa": "O SEGUNDO",
   "texto": "QUASE NASCEU NUM CAFÉ AO LADO.", "destaque": "FOI O ANO MAIS DIFÍCIL DA NOSSA VIDA."},
  {"tipo": "foto", "foto": D("img9356"), "foco_y": 0.5, "faixa": "DEPOIS",
   "texto": "JUNTAMOS DINHEIRO E MUDAMOS PARA UMA CASA.", "destaque": "HOJE EU TENHO RESERVA DE EMERGÊNCIA."},
  {"tipo": "branco", "blocos": [
   ["h", "QUEM TEM FAMÍLIA EM CASA NÃO PODE TER NEGÓCIO SEM RESERVA."], ["esp", 8],
   ["n", "Abra hoje uma conta só para a reserva. A cada pagamento que entrar, 10% vão para lá no mesmo dia."],
   ["n", "Exemplo ilustrativo de um personal: plano de 120 € por mês, 12 € para a reserva. Com 25 alunos, são 300 € guardados todo mês sem pensar."]]},
  {"tipo": "foto", "foto": D("img9086"), "foco_y": 0.35, "faixa": "ENVIE PARA UM PAI QUE EMPREENDE",
   "texto": "E COMENTE CLIENTES.", "destaque": "EU TE CHAMO NO DIRECT."},
]}

LEGENDAS = {
 1: """Quem curtiu o seu post e não comprou ainda não recebeu nenhuma mensagem sua.

Mande hoje, sem preço na primeira:

1. Para quem curtiu: "Oi, [nome]! Vi que você curtiu o post sobre [tema]. É algo que você quer resolver agora?"
2. Para quem respondeu um story: "Obrigado pela resposta! Posso te explicar como funciona o [plano] em 3 linhas?"
3. Para quem perguntou o preço e sumiu: "Ficou alguma dúvida sobre o valor? Te explico em 1 minuto o que está incluído."

Exemplo ilustrativo de uma fisio: "Oi, [nome]! Vi que você curtiu o post sobre dor lombar. É algo que te incomoda hoje?"

10 mensagens por dia, de segunda a sexta, antes do primeiro paciente. Anote quem respondeu.

🔻 Salve e mande antes do almoço. E comente CLIENTES que eu te chamo no direct.

#personaltrainer #fisioterapia #barbearia #whatsappbusiness #donodenegocio""",
 2: """Um gerente amigo me deu 100 € de presente. Eu chorei.

Era Lisboa, nos primeiros anos. Eu precisava de 800 a 900 € por mês para viver e recebia 700 €. Um ex-gerente, meu amigo, me emprestava dinheiro todo mês.

Um dia ele me deu 100 €. De presente.

Eu chorei. Não pelo dinheiro. Por saber que alguém se preocupava comigo.

Eu nunca esqueci. O seu cliente também lembra de quem se preocupou com ele.

48 horas depois de cada atendimento, mande 1 mensagem sem oferta nenhuma.
Exemplo ilustrativo de uma fisio: "Oi, [nome]. Como ficou o joelho depois da sessão de terça? Se doer ao subir escada, me avise."
Personal: "Como você acordou depois do treino de perna?"

🔻 Quem te lembrou sem vender nada? Conte nos comentários e escreva CLIENTES. Eu te chamo no direct.

#brasileirosemportugal #historiareal #donodenegocio #fisioterapia #personaltrainer""",
 3: """Eu não estudei para a prova que me levaria ao próximo nível na Aeronáutica. Não passei. E saí.

Foram 4 anos de farda. No fim eu já não me sentia bem ali: para tirar férias ou sair da cidade, eu precisava pedir autorização, e não havia mais o que aprender.

Tinha uma prova que me levaria a outro nível. Eu não estudei. Não passei. Saí e fui fazer Uber no Brasil para faturar, já com a ideia de morar fora.

Hoje eu vejo: não estudar foi a minha decisão. Eu só não disse em voz alta.

O dono parado faz igual. O preço está o mesmo há 2 anos e ninguém decidiu isso, só foi ficando.

Escreva hoje a decisão que você adia há mais de 3 meses e ponha uma data nesta semana.
Exemplo ilustrativo de uma barbearia: o corte sobe de 15 € para 17 € na segunda, com aviso aos clientes no sábado.

🔻 Salve e escreva a sua data. E comente CLIENTES que eu te chamo no direct.

Fotos da Aeronáutica: Robério Castro Fotografia.

#disciplina #donodenegocio #barbearia #personaltrainer #historiareal""",
 4: """Quem entra no seu perfil decide na bio se te chama.

Quando eu mudei o meu perfil, a bio ganhou 3 linhas: para quem, o que eu faço e o que fazer agora. Eu acredito que bio não é currículo.

Linha 1, para quem + o resultado. Exemplo ilustrativo de um personal: "Treino para homens de 30+ que querem perder a barriga sem largar o trabalho."
Linha 2, onde e o que te diferencia. Exemplo ilustrativo de uma fisio: "Fisioterapia da coluna em Almada · avaliação completa na 1ª sessão."
Linha 3, o próximo passo com 1 palavra. Exemplo ilustrativo de uma barbearia: "Mande CORTE no WhatsApp e escolha o horário 👇", com o link abrindo direto o WhatsApp.

Antes de salvar: um estranho entende em 3 segundos o que você vende? Tem a cidade ou o bairro? Tem 1 palavra para mandar? O link abre o WhatsApp?

🔻 Comente CLIENTES e a sua área. Eu leio a sua bio e te digo no direct o que trocar.

#instagramparanegocios #personaltrainer #fisioterapia #barbearia #donodenegocio""",
 5: """Eu acho que mais um vídeo grátis não te tira do mesmo faturamento.

Cada vídeo ensina uma coisa diferente e nenhum continua o anterior. O personal assiste 10 aulas de anúncio e não sobe nenhum. A fisio aprende o que é funil e a bio continua igual. O barbeiro salva 50 posts de dicas e a cadeira fica vazia na terça.

O que falta não é mais informação. É alguém olhar o seu caso de perto e corrigir o detalhe que está errado.

Escolha 1 coisa que você já aprendeu e aplique antes de assistir outra.

🔻 Envie para quem vive salvando dica. E comente CLIENTES que eu te chamo no direct.

#personaltrainer #fisioterapia #barbearia #academia #donodenegocio""",
 6: """Fevereiro, março e abril: eu fiquei parado entre 2.560 € e 2.840 € por mês na massagem. Em maio, 5.027 €.

Os números são da planilha dos meus atendimentos em 2026:
Fevereiro: 30 atendimentos, 2.720 €.
Março: 29 atendimentos, 2.560 €.
Abril: 26 atendimentos, 2.840 €.
Maio: 38 atendimentos, 5.027 €.

Em maio mudaram duas coisas ao mesmo tempo: entraram 12 atendimentos a mais e cada um rendeu 132,29 € em vez de 109,23 €. Depois vieram junho (5.650 €), julho (6.890 €) e outubro (6.965 €), o melhor mês do ano. O conteúdo, os anúncios e o atendimento, eu fazia sozinho.

Se o seu número não mexe há 3 meses, olhe 2 coisas: quantos atendimentos entraram em cada mês e quanto rendeu cada um.
Exemplo ilustrativo de um personal: setembro 28 alunos a 85 €, outubro 29 a 85 €, novembro 28 a 85 €. O que não mexeu é por onde você começa.

🔻 Comente CLIENTES e os seus 3 últimos meses. Eu te respondo no direct.

#donodenegocio #personaltrainer #fisioterapia #barbearia #gestaofinanceira""",
 7: """O meu segundo filho quase nasceu num café em Lisboa.

Casei um ano depois da formatura e, um ano depois, nasceu o primeiro filho. Eu vim para Portugal na frente, sozinho, com 300 €. A família chegou 3 meses depois.

No dia em que eles chegaram, conseguimos um quarto. Um só, para todos, com um bebê e o segundo a caminho. Ele quase nasceu num café ao lado. Foi o ano mais difícil da nossa vida.

Depois juntamos dinheiro e mudamos para uma casa. Hoje eu tenho reserva de emergência.

Quem tem família em casa não pode ter negócio sem reserva. Abra hoje uma conta só para isso e, a cada pagamento que entrar, mande 10% para lá no mesmo dia.
Exemplo ilustrativo de um personal: plano de 120 € por mês, 12 € para a reserva. Com 25 alunos, são 300 € guardados todo mês.

🔻 Envie para um pai que empreende. E comente CLIENTES que eu te chamo no direct.

#paiempreendedor #brasileirosemportugal #historiareal #donodenegocio #personaltrainer""",
}


def run(cfg, out, script="render_faixa.py"):
    p = f"{S}/cfg-{DIA}-{os.path.basename(out)}.json"
    json.dump(cfg, open(p, "w"), ensure_ascii=False, indent=1)
    r = subprocess.run(["python3", f"{R}/scripts/{script}", p, out], capture_output=True, text=True)
    if r.returncode:
        print(r.stdout, r.stderr); raise SystemExit(1)


if __name__ == "__main__":
    os.makedirs(S, exist_ok=True)
    planilha()
    O = lambda n: f"{R}/posts/{DIA}/liurialves-{n}"
    for n in range(1, 8):
        if os.path.isdir(O(n)): shutil.rmtree(O(n))
    run(t3, O(1)); run(presente, O(2)); run(prova_aero, O(3)); run(bio, O(4))
    run(legenda, O(5), "render_legenda.py")
    run(prova, O(6)); run(pai, O(7))
    json.dump(LEGENDAS, open(f"{S}/legendas-{DIA}.json", "w"), ensure_ascii=False, indent=1)
    print("ok")
