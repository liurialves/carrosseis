"""28/11/2026: os posts 2 a 7 do dia foram RECRIADOS às 16h45 UTC. O push de outra sessão (17:47 Lisboa? ver chat) apagou do GitHub
as imagens da rotina das 04:30 (o publicar_github.sh faz commit órfão a partir de um clone desatualizado). Textos refeitos a partir
das legendas e dos altTexts guardados no Buffer; fotos novas do catálogo do Drive (regra de rodízio de 28/11)."""
import json, os, subprocess
R="/home/claude/carrosseis"; S="/tmp/claude-0"; DIA="2026-11-28"
D=lambda x:f"/tmp/d28/{x}.jpg"; HP=lambda x:f"/tmp/h26/{x}.jpg"; P=lambda x:f"/tmp/px26/pexels-{x}.jpg"

chegada={"slides":[
 {"tipo":"foto","foto":D("castelo"),"foco_y":0.3,"grande":True,"arraste":True,"faixa":"LISBOA",
  "texto":"CHEGUEI A PORTUGAL SOZINHO, COM 300 €. EM 2026, SAÍ DE 1.500 € PARA 7.000 € POR MÊS."},
 {"tipo":"foto","foto":D("aeroporto"),"foco_y":0.5,"faixa":"EU VIM SOZINHO","texto":"A FAMÍLIA FICOU NO BRASIL.","destaque":"INTERCÂMBIO DE 2 MESES, COM MARKETING DIGITAL."},
 {"tipo":"foto","foto":D("geladeira"),"foco_y":0.4,"faixa":"OS PRIMEIROS 3 MESES","texto":"FORAM OS MAIS DIFÍCEIS.","destaque":"EU NÃO PODIA NEM CORTAR O CABELO."},
 {"tipo":"foto","foto":HP("73"),"foco_y":0.3,"faixa":"NOS PRIMEIROS 5 MESES","texto":"12 HORAS POR DIA NUM RESTAURANTE.","destaque":"E EU AINDA VENDIA A FOLGA."},
 {"tipo":"foto","foto":HP("62"),"foco_y":0.15,"faixa":"3 MESES DEPOIS","texto":"A FAMÍLIA CHEGOU. OS TRÊS NUM QUARTO SÓ.","destaque":"E O SEGUNDO FILHO A CAMINHO."},
 {"tipo":"foto","foto":D("estudio"),"foco_y":0.25,"faixa":"DEPOIS","texto":"SUBGERENTE EM 6 MESES, 2 ANOS DE UBER.","destaque":"EM 2026, A MASSAGEM E OS SITES PARA CLIENTES."},
 {"tipo":"branco","blocos":[["h","COMECE COM O QUE VOCÊ JÁ TEM."],["esp",8],
  ["n","Eu não esperei ter dinheiro para começar. Usei os 300 € e as horas que eu tinha. Liste 3 coisas que você já tem e não está usando."],
  ["n","Exemplo ilustrativo de um personal: 40 ex-alunos no WhatsApp, 1 horário livre às 7h e um plano de 8 aulas que ninguém oferece. Hoje: mande o plano para 10 desses ex-alunos."]]},
 {"tipo":"foto","foto":D("mma9331"),"foco_y":0.25,"faixa":"SALVE E COMENTE CLIENTES","texto":"EU TE CHAMO NO DIRECT.","destaque":"O QUE VOCÊ JÁ TEM PARADO AÍ?"},
]}

agua={"slides":[
 {"tipo":"foto","foto":D("praia-bracos"),"foco_y":0.3,"grande":True,"arraste":True,"faixa":"BRASIL",
  "texto":"EU VENDI CHINELO, COSMÉTICO, JOIA E ÁGUA NA PRAIA. SÓ UM FEZ CAIXA."},
 {"tipo":"foto","foto":D("paralelas"),"foco_y":0.25,"faixa":"AOS 18 ANOS","texto":"PERDI OS DOIS EMPREGOS AO MESMO TEMPO.","destaque":"E PRECISAVA FAZER DINHEIRO."},
 {"tipo":"foto","foto":P("35166184"),"foco_y":0.5,"faixa":"TESTE 1","texto":"CHINELO HAVAIANAS DECORADO COM PEQUENAS PÉROLAS.","destaque":"PARA VENDER."},
 {"tipo":"foto","foto":P("8049848"),"foco_y":0.5,"faixa":"TESTES 2 E 3","texto":"COSMÉTICO DE CATÁLOGO.","destaque":"DEPOIS, JOIAS."},
 {"tipo":"foto","foto":P("8980722"),"foco_y":0.45,"faixa":"TESTE 4","texto":"ÁGUA NA PRAIA, COM UMA BICICLETA ENFERRUJADA.","destaque":"ESSA FEZ UM BOM CAIXA."},
 {"tipo":"foto","foto":D("barra-praia"),"foco_y":0.3,"faixa":"POR QUÊ","texto":"NA PRAIA, NO CALOR, NINGUÉM PRECISA SER CONVENCIDO A COMPRAR ÁGUA.","destaque":"A PROCURA JÁ ESTAVA LÁ."},
 {"tipo":"branco","blocos":[["h","TESTE 1 OFERTA POR SEMANA ATÉ UMA FAZER CAIXA."],["esp",8],
  ["n","Exemplo ilustrativo de uma barbearia: semana 1, corte + barba às 7h para quem entra às 9h no trabalho. Semana 2, plano de 2 cortes por mês. Semana 3, corte infantil no sábado de manhã."],
  ["n","Mande cada oferta para 20 clientes e conte quantos marcam."]]},
 {"tipo":"foto","foto":D("carro-br"),"foco_y":0.45,"faixa":"COMENTE CLIENTES","texto":"E A OFERTA QUE VOCÊ VAI TESTAR ESTA SEMANA.","destaque":"EU TE CHAMO NO DIRECT."},
]}

anuncio={"slides":[
 {"tipo":"foto","foto":D("selfie-academia"),"foco_y":0.35,"grande":True,"arraste":True,"faixa":"PERSONAL, ACADEMIA, FISIO, BARBEARIA",
  "texto":"O PRIMEIRO ANÚNCIO QUE EU FARIA NO SEU LUGAR: 5 € POR DIA, DIRETO PARA O WHATSAPP."},
 {"tipo":"foto","foto":D("selfie-fone"),"foco_y":0.3,"faixa":"O QUE EU MAIS VEJO","texto":"O DONO IMPULSIONA O POST MAIS BONITO E ESPERA CURTIDA.","destaque":"CURTIDA NÃO MARCA HORÁRIO. CONVERSA MARCA."},
 {"tipo":"branco","blocos":[["t","PASSO 1"],["h","UMA OFERTA, UMA PESSOA, UM BAIRRO"],["esp",8],
  ["n","Exemplo ilustrativo de um personal: \"Mulheres de 30 a 45 anos em Alvalade que querem voltar a treinar: avaliação e primeiro treino esta semana.\""]]},
 {"tipo":"branco","blocos":[["t","PASSO 2"],["h","O OBJETIVO CERTO"],["esp",8],
  ["n","No Gerenciador de Anúncios, escolha o objetivo Engajamento e o WhatsApp como destino da conversa. O WhatsApp Business tem de estar ligado à sua página."],
  ["n","Público: o seu bairro e um raio pequeno à volta."]]},
 {"tipo":"branco","blocos":[["t","PASSO 3"],["h","VÍDEO DE 15 SEGUNDOS COM O SEU ROSTO"],["esp",8],
  ["n","Texto para copiar: \"Você voltou a treinar 3 vezes este ano e parou nas 3? Esta semana eu faço a sua avaliação e o primeiro treino. Toque no botão e me mande TREINO.\""]]},
 {"tipo":"branco","blocos":[["t","PASSO 4"],["h","A RESPOSTA PRONTA NO WHATSAPP"],["esp",8],
  ["n","\"Oi, [nome]! Aqui é o [seu nome]. Para eu te indicar o melhor horário: você quer treinar de manhã ou à noite? E qual é o seu objetivo para os próximos 3 meses?\""]]},
 {"tipo":"branco","blocos":[["h","A CONTA QUE MOSTRA SE FUNCIONOU"],["esp",8],
  ["n","Exemplo ilustrativo: 5 € por dia durante 7 dias = 35 €. 14 conversas, 2,50 € cada. 3 avaliações, 1 plano de 160 €. Os 35 € voltaram mais de 4 vezes."],
  ["n","Na massagem eu fiz assim: 252 € em anúncios de mensagem viraram 1.755 € em atendimentos, de 15 a 31/10/2026."]]},
 {"tipo":"foto","foto":D("mma9334"),"foco_y":0.25,"faixa":"SALVE E COMENTE CLIENTES","texto":"EU TE CHAMO NO DIRECT E A GENTE ESCREVE O SEU ANÚNCIO.","destaque":"QUAL É A SUA OFERTA DE 1 LINHA?"},
]}

legenda={"slides":[
 {"fotos":[D("recruta-noite"),HP("40")],"foco":[0.25,0.3],"textos":["Eu acho que o seu cliente","devia pagar o mês adiantado."]},
 {"fotos":[HP("42"),HP("41")],"foco":[0.3,0.3],"textos":["Quem paga aula a aula","falta quando chove."]},
 {"fotos":[HP("13"),HP("09")],"foco":[0.3,0.4],"textos":["O personal que cobra por sessão","só sabe quanto ganhou no fim do mês."]},
 {"fotos":[HP("43"),HP("44")],"foco":[0.3,0.4],"textos":["A fisio que vende sessão avulsa","vê o paciente sumir na terceira."]},
 {"fotos":[HP("05"),HP("32")],"foco":[0.35,0.25],"textos":["A barbearia sem plano mensal","espera o cliente lembrar do cabelo."]},
 {"fotos":[HP("60"),D("poco")],"foco":[0.3,0.4],"textos":["Com o mês pago no dia 1,","você planeja e o cliente aparece."]},
 {"fotos":[D("strike"),HP("70")],"foco":[0.45,0.3],"textos":["Hoje: ofereça a 5 clientes","o mês pago no dia 1, com 1 benefício."]},
 {"fotos":[HP("72"),D("tejo")],"foco":[0.45,0.55],"textos":["Envie para quem cobra por sessão","e comente CLIENTES."]},
]}

sucesso={"slides":[
 {"tipo":"foto","foto":D("estudio"),"foco_y":0.25,"grande":True,"arraste":True,"faixa":"SUCESSO SIMPLES",
  "texto":"HOJE EU ENTRO NO SUPERMERCADO E NÃO OLHO O PREÇO."},
 {"tipo":"foto","foto":D("tejo"),"foco_y":0.6,"faixa":"EM LISBOA, NO COMEÇO","texto":"EU PRECISAVA DE 800 A 900 € POR MÊS.","destaque":"E RECEBIA 700 €."},
 {"tipo":"foto","foto":P("29944198"),"foco_y":0.5,"faixa":"PARA COBRIR A DIFERENÇA","texto":"SAÍA DO RESTAURANTE À MEIA-NOITE E IA PARA UM CLUBE ATÉ AS 8 DA MANHÃ.","destaque":"POR 60 € A NOITE."},
 {"tipo":"foto","foto":D("cafe"),"foco_y":0.4,"faixa":"HOJE","texto":"TENHO RESERVA DE EMERGÊNCIA.","destaque":"E ESTOU CONSTRUINDO PATRIMÔNIO."},
 {"tipo":"foto","foto":D("mma9333"),"foco_y":0.3,"faixa":"EM 2026","texto":"SAÍ DE 1.500 € PARA 7.000 € POR MÊS.","destaque":"A MINHA VIDA MUDOU ESTE ANO, COM A MINHA ATITUDE."},
 {"tipo":"foto","foto":D("aeroporto"),"foco_y":0.5,"faixa":"A PRÓXIMA META","texto":"EU CREIO QUE EM 2027 VOU FATURAR 100 MIL EUROS POR MÊS.","destaque":"É A MINHA META, NÃO É PROMESSA PARA NINGUÉM."},
 {"tipo":"branco","blocos":[["h","DESCUBRA O SEU NÚMERO DE SUCESSO SIMPLES."],["esp",8],
  ["n","Some quanto custa a sua casa por mês, quanto custa a empresa e quanto você quer guardar. Esse é o mínimo que o negócio tem de faturar."],
  ["n","Exemplo ilustrativo de um personal: casa 1.400 € + empresa 600 € + reserva 300 € = 2.300 € por mês. Com planos de 230 €, são 10 alunos."]]},
 {"tipo":"foto","foto":D("selfie-fone"),"foco_y":0.3,"faixa":"COMENTE CLIENTES","texto":"E O SEU NÚMERO. EU TE CHAMO NO DIRECT.","destaque":"QUANTO O SEU NEGÓCIO PRECISA FATURAR?"},
]}

barato={"slides":[
 {"tipo":"foto","foto":D("mma9332"),"foco_y":0.25,"grande":True,"arraste":True,"faixa":"O QUE EU ACREDITO",
  "texto":"EU NÃO ACREDITO EM SER O MAIS BARATO DA CIDADE."},
 {"tipo":"foto","foto":D("punto"),"foco_y":0.35,"faixa":"O MEU PRIMEIRO CARRO EM PORTUGAL","texto":"UM FIAT PUNTO DE 1996, POR 450 €.","destaque":"BARATO."},
 {"tipo":"foto","foto":D("punto"),"foco_y":0.7,"faixa":"DUROU 2 MESES","texto":"O MOTOR AQUECIA E SÓ LIGAVA EMPURRANDO.","destaque":"DEPOIS O CABO DAS MUDANÇAS PARTIU."},
 {"tipo":"foto","foto":D("recruta-noite"),"foco_y":0.25,"faixa":"O BARATO PAGOU DUAS VEZES","texto":"TIVE DE COMPRAR OUTRO CARRO.","destaque":"O PREÇO BAIXO SAIU CARO."},
 {"tipo":"foto","foto":P("4854263"),"foco_y":0.4,"faixa":"O QUE EU VEJO","texto":"O PERSONAL QUE COBRA 20 € A AULA PORQUE O OUTRO COBRA 25 €.","destaque":"E ATRAI O ALUNO QUE SAI QUANDO APARECE UM DE 15 €."},
 {"tipo":"foto","foto":P("41122206"),"foco_y":0.4,"faixa":"E TAMBÉM","texto":"A BARBEARIA QUE FAZ CORTE A 8 € PARA ENCHER A AGENDA.","destaque":"NO FIM DO MÊS NÃO SOBRA PARA CONTRATAR."},
 {"tipo":"branco","blocos":[["h","PERGUNTE POR QUE O CLIENTE ESCOLHEU VOCÊ."],["esp",8],
  ["n","Mande hoje para os últimos 10 clientes: \"Estou melhorando o meu atendimento. Por que você escolheu treinar comigo?\" Se mais de 3 responderem \"preço\", o seu negócio está preso ao mais barato."],
  ["n","Exemplo ilustrativo de um personal: 6 de 10 disseram preço. A próxima oferta fala do resultado e do horário garantido, e o preço sobe para os alunos novos."]]},
 {"tipo":"foto","foto":D("strike"),"foco_y":0.45,"faixa":"ENVIE PARA QUEM BAIXOU O PREÇO ESTE ANO","texto":"E COMENTE CLIENTES. EU TE CHAMO NO DIRECT.","destaque":"POR QUE O SEU CLIENTE TE ESCOLHE?"},
]}

def run(cfg,out,script="render_faixa.py"):
    p=f"{S}/cfg28-{os.path.basename(out)}.json"; json.dump(cfg,open(p,"w"),ensure_ascii=False)
    r=subprocess.run(["python3",f"{R}/scripts/{script}",p,out],capture_output=True,text=True)
    if r.returncode: print(r.stdout,r.stderr); raise SystemExit(1)
O=lambda n:f"{R}/posts/{DIA}/liurialves-{n}"
run(chegada,O(2)); run(agua,O(3)); run(anuncio,O(4)); run(legenda,O(5),"render_legenda.py"); run(sucesso,O(6)); run(barato,O(7))
print("ok")
