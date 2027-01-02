"""Plano 100 mil, semana 3 recomeçada (29/11 a 05/12), dia 4: 02/12/2026, quarta-feira.
Grade do topo do PLAYBOOK (diagnóstico de 29/11, 7 posts). Testes do dia: T1 (10:30) + T2 (22:15).
10:30 T1 "Segue" (remodelado do T1 de 30/11, 73 de alcance, o melhor da semana) · 12:40 vencedor: a carta de demissão
(item 15, gancho livre desde 30/11; molde @hormozi) · 14:20 vencedor: os 3 primeiros meses em Lisboa, o que eu cortei
(item 13; gancho de 18/11 livre hoje, capa e fatos novos) · 17:40 valor híbrido: o último slide (molde CreatorFlow) ·
19:10 legenda: avaliação grátis (molde @twobrainbusiness) · 20:30 PROVA (quarta; A/B dia par = A "Comente CLIENTES"):
março 29 massagens/2.560 € → julho 35/6.890 € (planilha consultada hoje) · 22:15 T2 foto única (IMG_0256).
Sem material novo no Drive (prova-social, clonar-ia, referencias-99hud, repost-modocaverna): sem repost, sem IA.
Indicação: 0 de 7. Mentoria pelo nome: nenhum post do feed (só o roteiro 5).
"""
import json, os, subprocess, shutil, sys
from PIL import Image, ImageOps
R = "/home/claude/carrosseis"
S = "/tmp/claude-0/-home-claude-carrosseis/c0a55de4-990f-5e11-be53-886f51ca77ac/scratchpad"
DIA = "2026-12-02"
D = lambda x: f"/tmp/d02/{x}.jpg"
P = lambda x: f"/tmp/px02/pexels-{x}.jpg"
FL = lambda x: f"{R}/assets/fotos-liuri/{x}"

# 1) 10:30 T1 "Segue @liurialves" (2 slides), conexão pilar 6, CTA = ENVIO + CLIENTES
segue = {"slides": [
  {"tipo": "foto", "foto": D("img0323"), "foco_y": 0.25, "grande": True, "arraste": True,
   "faixa": "PERSONAL, FISIO, BARBEIRO",
   "texto": "SEGUE @LIURIALVES SE VOCÊ TRABALHA SOZINHO E O MÊS ACABA ANTES DO DINHEIRO."},
  {"tipo": "foto", "foto": D("h40"), "foco_y": 0.3, "faixa": "EU JÁ ESTIVE AÍ",
   "texto": "EM LISBOA EU PRECISAVA DE 900 € POR MÊS E RECEBIA 700 €. EM 2026, NA MASSAGEM, SAÍ DE 1.500 € PARA 7.000 €.",
   "destaque": "ENVIE PARA QUEM TRABALHA SOZINHO E COMENTE CLIENTES."},
]}

# 2) 12:40 VENCEDOR, a carta (item 15), conexão pilar 6 + lição pilar 1, CTA = COMENTÁRIO + CLIENTES
carta = {"slides": [
  {"tipo": "foto", "foto": D("h24-crop-editada"), "foco_y": 0.2, "grande": True, "arraste": True,
   "faixa": "EU JÁ PEDI AUTORIZAÇÃO PARA TUDO",
   "texto": "COM 3 MESES DE GERENTE, EU ENTREGUEI A CARTA. DECIDI NÃO TRABALHAR MAIS PARA NINGUÉM."},
  {"tipo": "foto", "foto": D("h66"), "foco_y": 0.55, "faixa": "PORTUGAL",
   "texto": "CHEGUEI SOZINHO, COM 300 €.", "destaque": "O PRIMEIRO TRABALHO FIXO FOI NUM RESTAURANTE."},
  {"tipo": "foto", "foto": P("16342555"), "foco_y": 0.4, "faixa": "6 MESES DEPOIS",
   "texto": "EU JÁ ERA SUBGERENTE.", "destaque": "UM CONFLITO COM UM GERENTE E ME COLOCARAM PARA FORA."},
  {"tipo": "foto", "foto": P("7563026"), "foco_y": 0.45, "faixa": "O SEGUNDO RESTAURANTE",
   "texto": "FUI GERENTE NOUTRO RESTAURANTE CONHECIDO.", "destaque": "COM 3 MESES, ENTREGUEI A CARTA."},
  {"tipo": "foto", "foto": D("h69"), "foco_y": 0.55, "faixa": "DEPOIS DA CARTA",
   "texto": "FIZ UBER POR 2 ANOS. FOI DIFÍCIL.", "destaque": "EM 2026, NA MASSAGEM, SAÍ DE 1.500 € PARA 7.000 € POR MÊS."},
  {"tipo": "branco", "blocos": [
   ["h", "SAIR DO EMPREGO NÃO TE FAZ DONO."], ["esp", 8],
   ["n", "No restaurante, o cliente entrava pela porta e eu atendia. No meu negócio, se eu não fosse buscar, a cadeira ficava vazia."],
   ["n", "Amanhã, bloqueie 1 hora só para trazer cliente: 10 mensagens, 1 post e as respostas do direct."],
   ["n", "Exemplo ilustrativo de um barbeiro: das 9h às 10h, antes de abrir a cadeira, todos os dias desta semana."]]},
  {"tipo": "foto", "foto": D("h71"), "foco_y": 0.35, "faixa": "COMENTE CLIENTES",
   "texto": "E A HORA QUE VOCÊ VAI BLOQUEAR AMANHÃ.", "destaque": "EU TE CHAMO NO DIRECT."},
]}

# 3) 14:20 VENCEDOR, os 3 primeiros meses (item 13), conexão pilar 5 + lição pilar 4, CTA = SALVAR + CLIENTES
corte = {"slides": [
  {"tipo": "foto", "foto": FL("home-office-headset.jpg"), "foco_y": 0.35, "grande": True, "arraste": True,
   "faixa": "LISBOA, OS 3 PRIMEIROS MESES",
   "texto": "EU CORTEI ATÉ O CABELO. AS HORAS DE TRABALHO EU NÃO CORTEI."},
  {"tipo": "foto", "foto": D("h67"), "foco_y": 0.35, "faixa": "CHEGUEI SOZINHO",
   "texto": "300 € E UM INTERCÂMBIO VOLUNTÁRIO DE 2 MESES.", "destaque": "TRABALHANDO COM MARKETING DIGITAL."},
  {"tipo": "foto", "foto": D("img9621"), "foco_y": 0.45, "faixa": "O QUE EU COMIA",
   "texto": "PIZZA E LASANHA DE SUPERMERCADO.", "destaque": "ERA O QUE A CONTA DEIXAVA."},
  {"tipo": "foto", "foto": P("8218487"), "foco_y": 0.45, "faixa": "O QUE SAIU DA LISTA",
   "texto": "O BARBEIRO. FIQUEI 3 MESES SEM CORTAR O CABELO."},
  {"tipo": "foto", "foto": P("37747005"), "foco_y": 0.5, "faixa": "O QUE FICOU",
   "texto": "AS HORAS. NOS PRIMEIROS 5 MESES, 12 POR DIA.", "destaque": "E EU AINDA VENDIA A MINHA FOLGA."},
  {"tipo": "branco", "blocos": [
   ["h", "QUANDO O MÊS APERTA, O DONO CORTA O QUE TRAZ CLIENTE."], ["esp", 8],
   ["n", "O primeiro corte quase sempre é o anúncio ou o tempo de responder o direct. A assinatura que ninguém abre continua lá."],
   ["n", "Hoje, em 20 minutos: abra o extrato de novembro. Marque em verde o que trouxe cliente e em vermelho o que não trouxe. Corte 1 vermelho esta semana."],
   ["n", "Exemplo ilustrativo de uma fisio: desligou 5 € por dia de anúncio e manteve 39 € por mês de um aplicativo que abriu 2 vezes."]]},
  {"tipo": "foto", "foto": D("h70"), "foco_y": 0.4, "faixa": "SALVE PARA FAZER HOJE",
   "texto": "O VERDE E O VERMELHO DO SEU EXTRATO.", "destaque": "E COMENTE CLIENTES QUE EU TE CHAMO NO DIRECT."},
]}

# 4) 17:40 VALOR HÍBRIDO, pilar 1, CTA = COMENTÁRIO + CLIENTES (molde CreatorFlow, 31/08/2026)
ultimo = {"slides": [
  {"tipo": "foto", "foto": D("e4deff70-crop"), "foco_y": 0.5, "grande": True, "arraste": True,
   "faixa": "PERSONAL, FISIO, BARBEARIA",
   "texto": "VOCÊ POSTA TODO DIA E NINGUÉM TE CHAMA NO DIRECT? O ERRO ESTÁ NO ÚLTIMO SLIDE."},
  {"tipo": "foto", "foto": D("img0069"), "foco_y": 0.25, "faixa": "O QUE EU FIZ NA MASSAGEM",
   "texto": "EM OUTUBRO, OS MEUS ANÚNCIOS PEDIAM UMA COISA SÓ: ME MANDA MENSAGEM.",
   "destaque": "DE 15 A 31/10, 252 € VIRARAM 1.755 € EM ATENDIMENTOS."},
  {"tipo": "foto", "foto": P("13399448"), "foco_y": 0.45, "faixa": "O ERRO",
   "texto": "O ÚLTIMO SLIDE PEDE TUDO: SEGUE, SALVA, COMPARTILHA E CHAMA NO DIRECT.",
   "destaque": "COM 4 PEDIDOS, A PESSOA NÃO FAZ NENHUM."},
  {"tipo": "branco", "blocos": [["t", "PASSO 1"], ["h", "UM PEDIDO SÓ"], ["esp", 8],
   ["n", "Escolha uma ação: comentar uma palavra curta."],
   ["n", "Exemplo ilustrativo de um personal: \"Comente TREINO.\""]]},
  {"tipo": "branco", "blocos": [["t", "PASSO 2"], ["h", "DIGA O QUE A PESSOA RECEBE"], ["esp", 8],
   ["n", "\"Comente TREINO que eu te mando no direct o plano de 4 semanas para voltar a treinar.\""],
   ["n", "Sem saber o que vai receber, ela não tem motivo para comentar."]]},
  {"tipo": "branco", "blocos": [["t", "PASSO 3"], ["h", "REPITA NA 1ª LINHA DA LEGENDA"], ["esp", 8],
   ["n", "Muita gente lê a legenda e nunca chega ao último slide. O pedido vai também no começo do texto."],
   ["n", "Exemplo ilustrativo de uma barbearia: \"Comente CORTE e eu te mando os horários livres de sábado.\""]]},
  {"tipo": "branco", "blocos": [["t", "PASSO 4"], ["h", "TENHA A RESPOSTA PRONTA"], ["esp", 8],
   ["n", "Copie: \"Oi, [nome]! Vi o seu comentário. Me conta: o que você quer resolver primeiro?\""],
   ["n", "Responda em menos de 1 hora. Depois da resposta dele, mande o horário ou o preço."]]},
  {"tipo": "foto", "foto": D("223c1e7a"), "foco_y": 0.35, "faixa": "COMENTE CLIENTES",
   "texto": "QUE EU OLHO O ÚLTIMO SLIDE DO SEU PERFIL.", "destaque": "E TE DIGO NO DIRECT O QUE EU MUDARIA."},
]}

# 5) 19:10 LEGENDA, bandeira falada, pilar 3, CTA = ENVIO + CLIENTES (rosto do Liuri em cima, em todos)
legenda = {"slides": [
 {"fotos": [D("img9331"), P("7991932")], "foco": [0.25, 0.45], "textos": ["Eu acho que avaliação grátis", "atrai quem não vai comprar."]},
 {"fotos": [D("img9332"), P("8732935")], "foco": [0.3, 0.5], "textos": ["Quem não paga nada", "não perde nada se faltar."]},
 {"fotos": [D("img9334"), P("6551087")], "foco": [0.25, 0.35], "textos": ["O personal dá a aula grátis", "e o aluno some no dia seguinte."]},
 {"fotos": [D("img0291"), P("20860584")], "foco": [0.3, 0.35], "textos": ["A fisio faz a avaliação de graça", "e ouve: \"vou pensar\"."]},
 {"fotos": [D("img9544"), P("32329619")], "foco": [0.3, 0.35], "textos": ["O barbeiro dá o primeiro corte", "e o cliente volta só na promoção."]},
 {"fotos": [D("h42"), P("30483032")], "foco": [0.35, 0.5], "textos": ["Cobre um valor pequeno", "e desconte no plano se ele fechar."]},
 {"fotos": [D("h05"), P("40382716")], "foco": [0.4, 0.5], "textos": ["Ou troque a aula grátis", "por 20 minutos de conversa."]},
 {"fotos": [D("h37"), P("19664862")], "foco": [0.5, 0.4], "textos": ["Envie para quem dá tudo de graça", "e comente CLIENTES."]},
]}

# 6) 20:30 PROVA (quarta), pilar 5, A/B dia par = A "Comente CLIENTES", CTA = COMENTÁRIO
prova = {"slides": [
  {"tipo": "foto", "foto": D("img0394"), "foco_y": 0.55, "grande": True, "arraste": True,
   "faixa": "PROVA · A PLANILHA DA MASSAGEM",
   "texto": "MARÇO: 29 MASSAGENS, 2.560 €. JULHO: 35 MASSAGENS, 6.890 €."},
  {"tipo": "foto", "foto": "/tmp/d02/print-prova-planilha.png", "foco_y": 0.35, "faixa": "OS NÚMEROS",
   "texto": "6 ATENDIMENTOS A MAIS NO MÊS.", "destaque": "4.330 € A MAIS NA RECEITA."},
  {"tipo": "foto", "foto": P("7233264"), "foco_y": 0.4, "faixa": "O QUE MUDOU",
   "texto": "O VALOR DE CADA ATENDIMENTO.", "destaque": "EM MARÇO, 88,28 €. EM JULHO, 196,86 €."},
  {"tipo": "foto", "foto": P("8296969"), "foco_y": 0.45, "faixa": "A CONTA",
   "texto": "A RECEITA MAIS QUE DOBROU COM 6 CLIENTES A MAIS.", "destaque": "O QUE SUBIU FOI O VALOR DE CADA UM."},
  {"tipo": "foto", "foto": P("6962993"), "foco_y": 0.45, "faixa": "OUTUBRO",
   "texto": "39 MASSAGENS, 6.965 €.", "destaque": "O MELHOR MÊS DO ANO NA MASSAGEM."},
  {"tipo": "branco", "blocos": [
   ["h", "FAÇA A CONTA DO SEU VALOR POR CLIENTE."], ["esp", 8],
   ["n", "Divida o que entrou em novembro pelo número de atendimentos. Esse é o seu valor por cliente hoje."],
   ["n", "Exemplo ilustrativo de um personal: 2.400 € ÷ 30 alunos = 80 € por aluno. Um plano com avaliação mensal por 120 €, vendido a 10 deles, soma 400 € por mês sem 1 aluno novo."]]},
  {"tipo": "foto", "foto": P("8732935"), "foco_y": 0.45, "faixa": "COMENTE CLIENTES",
   "texto": "E O SEU VALOR POR CLIENTE DE NOVEMBRO.", "destaque": "EU TE CHAMO NO DIRECT."},
]}

LEGENDAS = {
 1: """Segue @liurialves se você trabalha sozinho e o mês acaba antes do dinheiro.

Eu já estive aí. Em Lisboa, eu precisava de 800 a 900 € por mês para viver e recebia 700 €. Trabalhava 12 horas no restaurante e, no fim de semana, ainda ia para um clube até as 8 da manhã.

Em 2026, na massagem, saí de 1.500 € para 7.000 € por mês, fazendo eu mesmo o conteúdo, os anúncios e o atendimento.

Aqui eu mostro o que eu faço, com número, para personal, fisio, academia e barbearia.

🔻 Envie para quem trabalha sozinho. E comente CLIENTES que eu te chamo no direct.

#donodenegocio #personaltrainer #fisioterapia #barbearia #brasileirosemportugal""",
 2: """Com 3 meses de gerente, eu entreguei a carta. Decidi não trabalhar mais para ninguém.

Cheguei a Portugal sozinho, com 300 €. O primeiro trabalho fixo foi num restaurante. Em 6 meses eu já era subgerente. Um conflito com um gerente e me colocaram para fora.

Depois fui gerente noutro restaurante conhecido. Com 3 meses, entreguei a carta. Fiz Uber por 2 anos e foi difícil. Em 2026, na massagem, saí de 1.500 € para 7.000 € por mês.

O que eu aprendi: no restaurante, o cliente entrava pela porta e eu atendia. No meu negócio, se eu não fosse buscar, a cadeira ficava vazia. Sair do emprego não te faz dono.

Amanhã, bloqueie 1 hora só para trazer cliente: 10 mensagens, 1 post e as respostas do direct. Exemplo ilustrativo de um barbeiro: das 9h às 10h, antes de abrir a cadeira, todos os dias desta semana.

🔻 Comente CLIENTES e a hora que você vai bloquear amanhã. Eu te chamo no direct.

Foto da formatura: Robério Castro Fotografia.

#donodenegocio #empreendedorismo #brasileirosemportugal #barbearia #historiareal""",
 3: """Nos 3 primeiros meses em Lisboa, eu cortei até o cabelo. As horas de trabalho eu não cortei.

Cheguei sozinho, com 300 €, para um intercâmbio voluntário de 2 meses trabalhando com marketing digital. Comia pizza e lasanha de supermercado, porque era o que a conta deixava. O barbeiro saiu da lista: fiquei 3 meses sem cortar o cabelo.

O que ficou foram as horas. Nos primeiros 5 meses, 12 por dia, e eu ainda vendia a minha folga.

Quando o mês aperta, o dono costuma cortar o que traz cliente. O primeiro corte quase sempre é o anúncio ou o tempo de responder o direct. A assinatura que ninguém abre continua lá.

Hoje, em 20 minutos: abra o extrato de novembro. Marque em verde o que trouxe cliente e em vermelho o que não trouxe. Corte 1 vermelho esta semana.

Exemplo ilustrativo de uma fisio: desligou 5 € por dia de anúncio e manteve 39 € por mês de um aplicativo que abriu 2 vezes.

🔻 Salve para fazer hoje. E comente CLIENTES que eu te chamo no direct.

#gestaofinanceira #donodenegocio #fisioterapia #brasileirosemportugal #historiareal""",
 4: """Comente CLIENTES que eu olho o último slide do seu perfil.

Você posta todo dia e ninguém te chama no direct? O erro está no último slide.

Em outubro, os meus anúncios da massagem pediam uma coisa só: me manda mensagem. De 15 a 31/10, 252 € viraram 1.755 € em atendimentos.

O que eu vejo nos perfis de negócio é o contrário: o último slide pede para seguir, salvar, compartilhar e chamar no direct. Com 4 pedidos, a pessoa não faz nenhum.

Os 4 passos:
1. Um pedido só. Exemplo ilustrativo de um personal: "Comente TREINO."
2. Diga o que a pessoa recebe: "Comente TREINO que eu te mando no direct o plano de 4 semanas para voltar a treinar."
3. Repita o pedido na 1ª linha da legenda. Muita gente lê a legenda e nunca chega ao último slide.
4. Tenha a resposta pronta: "Oi, [nome]! Vi o seu comentário. Me conta: o que você quer resolver primeiro?" Responda em menos de 1 hora.

🔻 Comente CLIENTES e eu te digo no direct o que eu mudaria no seu último slide.

#instagramparanegocios #personaltrainer #fisioterapia #barbearia #donodenegocio""",
 5: """Eu acho que avaliação grátis atrai quem não vai comprar.

Quem não paga nada não perde nada se faltar. O personal dá a aula grátis e o aluno some no dia seguinte. A fisio faz a avaliação de graça e ouve "vou pensar". O barbeiro dá o primeiro corte e o cliente volta só na promoção.

Cobre um valor pequeno e desconte no plano se ele fechar. Ou troque a aula grátis por 20 minutos de conversa sobre o que ele quer resolver.

🔻 Envie para quem dá tudo de graça. E comente CLIENTES que eu te chamo no direct.

Fotos da Aeronáutica: Robério Castro Fotografia.

#personaltrainer #fisioterapia #barbearia #academia #donodenegocio""",
 6: """Março: 29 massagens, 2.560 €. Julho: 35 massagens, 6.890 €.

Os números são da planilha da minha massagem em 2026. Foram 6 atendimentos a mais no mês e 4.330 € a mais na receita.

O que mudou foi o valor de cada atendimento: 88,28 € em março, 196,86 € em julho. Em outubro vieram 39 massagens e 6.965 €, o melhor mês do ano na massagem.

Faça a conta do seu valor por cliente: divida o que entrou em novembro pelo número de atendimentos.

Exemplo ilustrativo de um personal: 2.400 € ÷ 30 alunos = 80 € por aluno. Um plano com avaliação mensal por 120 €, vendido a 10 deles, soma 400 € por mês sem 1 aluno novo.

🔻 Comente CLIENTES e o seu valor por cliente de novembro. Eu te chamo no direct.

#provasocial #donodenegocio #personaltrainer #fisioterapia #gestaofinanceira""",
 7: """Quarta-feira, fim de tarde.

Metade da semana já foi. Se até sexta você não falar com 10 clientes antigos, dezembro sai igual a novembro.

Hoje à noite, separe os 10 nomes. Amanhã, 1 mensagem para cada.

🔻 Salve para lembrar amanhã. E comente CLIENTES que eu te chamo no direct.

#donodenegocio #dezembro #personaltrainer #barbearia #disciplina""",
}


def run(cfg, out, script="render_faixa.py"):
    p = f"{S}/cfg-{DIA}-{os.path.basename(out)}.json"
    json.dump(cfg, open(p, "w"), ensure_ascii=False, indent=1)
    r = subprocess.run(["python3", f"{R}/scripts/{script}", p, out], capture_output=True, text=True)
    if r.returncode:
        print(r.stdout, r.stderr); raise SystemExit(1)


def foto_unica(src, out_dir):
    """T2: 1 foto real, 1080x1350, com o preset do dono."""
    sys.path.insert(0, f"{R}/scripts")
    from preset_liuri import aplicar
    os.makedirs(out_dir, exist_ok=True)
    im = ImageOps.fit(Image.open(src).convert("RGB"), (1080, 1350), centering=(0.5, 0.5))
    aplicar(im).save(f"{out_dir}/CAPA.jpg", quality=92)


if __name__ == "__main__":
    os.makedirs(S, exist_ok=True)
    O = lambda n: f"{R}/posts/{DIA}/liurialves-{n}"
    for n in range(1, 8):
        if os.path.isdir(O(n)): shutil.rmtree(O(n))
    run(segue, O(1)); run(carta, O(2)); run(corte, O(3)); run(ultimo, O(4))
    run(legenda, O(5), "render_legenda.py")
    run(prova, O(6)); foto_unica(D("img0256"), O(7))
    json.dump(LEGENDAS, open(f"{S}/legendas-{DIA}.json", "w"), ensure_ascii=False, indent=1)
    print("ok")
