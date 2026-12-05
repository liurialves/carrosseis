"""Plano 100 mil, semana 3 recomeçada (29/11 a 05/12), dia 3: 01/12/2026, terça-feira.
Grade do topo do PLAYBOOK (diagnóstico de 29/11, 7 posts). Testes do dia: T3 + T5 (+ T2 extra, remodelado do "Amo vocês todos").
10:30 T3 curto (valor, pilar 4) · 12:40 vencedor (meta 2027, item 22 + item 6) · 14:20 T5 pai (o post de 30/11 14:20 deu erro
de mídia no Buffer e NÃO saiu; volta hoje, mesmas imagens reencodadas) · 17:40 valor híbrido ("quanto custa?", pilar 3) ·
19:10 legenda (bandeira, "de onde veio o último cliente", toca indicação) · 20:30 CONEXÃO (terça; A/B dia ímpar = B direct):
a assinatura de 9,90 € (item 20a) · 22:15 T2 foto única (IMG_0410, nunca usada).
Sem material novo no Drive (prova-social, clonar-ia, referencias-99hud, repost-modocaverna) nem fotos novas: sem repost, sem IA.
Fotos nunca usadas hoje: drive IMG_9149, IMG_0298, IMG_0264, IMG_0410 (+ print stripe 07/11 pela 1ª vez num post).
Indicação: 1 de 7 (19:10). Mentoria pelo nome: só no 17:40.
"""
import json, os, subprocess, shutil
from PIL import Image, ImageOps
R = "/home/claude/carrosseis"
S = "/tmp/claude-0/-home-claude-carrosseis/712752b5-f3eb-5b18-9130-1545e157956d/scratchpad"
DIA = "2026-12-01"
D = lambda x: f"/tmp/d01/{x}.jpg"
P = lambda x: f"/tmp/px01/pexels-{x}.jpg"

# 1) 10:30 T3 CURTO (3 slides), VALOR pilar 4, CTA = SALVAR + CLIENTES
balanca = {"slides": [
  {"tipo": "foto", "foto": D("img0298"), "foco_y": 0.35, "grande": True, "arraste": True, "faixa": "O NÚMERO QUE VOCÊ NÃO OLHA",
   "texto": "EU SEI QUE PESO 83,55 KG PORQUE SUBO NA BALANÇA. VOCÊ SABE QUANTO SOBROU EM NOVEMBRO?"},
  {"tipo": "branco", "blocos": [
   ["h", "A BALANÇA DO NEGÓCIO SÃO 4 NÚMEROS."], ["esp", 8],
   ["n", "Hoje, em 15 minutos, abra o extrato de novembro e escreva: quanto entrou, quanto saiu, quanto sobrou e quanto falta receber."],
   ["n", "Exemplo ilustrativo de uma barbearia: entrou 3.200 €, saiu 2.100 €, sobrou 1.100 €, faltam 240 € de dois planos que ainda não pagaram."],
   ["n", "Se você não consegue escrever os 4, o problema não é o faturamento. É que você não está vendo."]]},
  {"tipo": "foto", "foto": P("5717455"), "foco_y": 0.45, "faixa": "SALVE E FAÇA HOJE",
   "texto": "OS 4 NÚMEROS DE NOVEMBRO, NUM PAPEL.", "destaque": "E COMENTE CLIENTES QUE EU TE CHAMO NO DIRECT."},
]}

# 2) 12:40 VENCEDOR (conexão, pilar 6 + lição pilar 4), CTA = COMENTÁRIO + CLIENTES
meta = {"slides": [
  {"tipo": "foto", "foto": D("h11"), "foco_y": 0.3, "grande": True, "arraste": True, "faixa": "AOS 18 E AGORA",
   "texto": "AOS 18 EU DISSE: VOU ESTAR ENTRE OS MELHORES. HOJE EU DIGO: 100 MIL € POR MÊS EM 2027."},
  {"tipo": "foto", "foto": D("h41"), "foco_y": 0.35, "faixa": "ANTES DOS TESTES",
   "texto": "EU FALEI EM VOZ ALTA QUE IA SER ESCOLHIDO NA AERONÁUTICA.", "destaque": "PASSEI COMO 13º MELHOR NO TESTE FÍSICO."},
  {"tipo": "foto", "foto": P("34639577"), "foco_y": 0.45, "faixa": "EM 2026",
   "texto": "NO COMEÇO DO ANO, NA MASSAGEM, ERAM 1.500 € POR MÊS.", "destaque": "EM OUTUBRO, 6.965 €."},
  {"tipo": "foto", "foto": D("img0264"), "foco_y": 0.4, "faixa": "A PRÓXIMA",
   "texto": "EU CREIO QUE AINDA EM 2027 VOU FATURAR 100 MIL € POR MÊS.", "destaque": "FALO DE NOVO EM VOZ ALTA. É ASSIM QUE EU ME COBRO."},
  {"tipo": "branco", "blocos": [
   ["h", "A SUA META DE JANEIRO PRECISA DE 3 NÚMEROS."], ["esp", 8],
   ["n", "Quanto você quer faturar, quanto cada cliente paga e quantos clientes faltam. Divida pelos dias de dezembro que sobram."],
   ["n", "Exemplo ilustrativo de um personal: meta de 4.000 € por mês, plano de 160 €. São 25 alunos. Hoje ele tem 18. Faltam 7: dois por semana até o Natal."]]},
  {"tipo": "foto", "foto": P("29509530"), "foco_y": 0.5, "faixa": "ESCREVA A SUA AQUI EMBAIXO",
   "texto": "A META, EM NÚMERO, E A PALAVRA CLIENTES.", "destaque": "EU RESPONDO CADA UMA NO DIRECT."},
]}

# 4) 17:40 VALOR HÍBRIDO, pilar 3, CTA = ENVIO + CLIENTES
quanto = {"slides": [
  {"tipo": "foto", "foto": D("img9149"), "foco_y": 0.3, "grande": True, "arraste": True,
   "faixa": "PERSONAL, FISIO, BARBEARIA", "texto": "O CLIENTE PERGUNTOU \"QUANTO CUSTA?\". VOCÊ PERDEU ELE NA RESPOSTA."},
  {"tipo": "foto", "foto": P("20860585"), "foco_y": 0.35, "faixa": "O QUE EU VEJO NA MASSAGEM",
   "texto": "TENHO CLIENTE QUE PAGA CERCA DE 300 € POR MÊS, 2 A 3 VEZES POR SEMANA.", "destaque": "ELE NÃO COMPRA PELO PREÇO."},
  {"tipo": "foto", "foto": P("9902413"), "foco_y": 0.4, "faixa": "O ERRO",
   "texto": "QUEM PERGUNTA O PREÇO JÁ QUER COMPRAR.", "destaque": "O ERRO É MANDAR SÓ O NÚMERO E ESPERAR."},
  {"tipo": "branco", "blocos": [["t", "PASSO 1"], ["h", "RESPONDA COM UMA PERGUNTA"], ["esp", 8],
   ["n", "Copie: \"Te passo já. Antes, me conta: o que você quer resolver e há quanto tempo isso te incomoda?\""],
   ["n", "Exemplo ilustrativo de uma fisio: \"Dor no joelho quando corro, há 4 meses.\""]]},
  {"tipo": "branco", "blocos": [["t", "PASSO 2"], ["h", "REPITA O PROBLEMA DELE"], ["esp", 8],
   ["n", "\"Entendi: você quer voltar a correr sem dor. Para isso eu faço uma avaliação e um plano de 8 sessões.\""],
   ["n", "Quem ouve o próprio problema dito em voz alta presta atenção no resto."]]},
  {"tipo": "branco", "blocos": [["t", "PASSO 3"], ["h", "DUAS OPÇÕES, COM PREÇO"], ["esp", 8],
   ["n", "\"Avulsa, a sessão fica 45 €. O plano de 8 sessões fica 320 € e inclui a avaliação.\""],
   ["n", "Uma opção sozinha vira sim ou não. Duas viram qual."]]},
  {"tipo": "branco", "blocos": [["t", "PASSO 4"], ["h", "FECHE COM DOIS HORÁRIOS"], ["esp", 8],
   ["n", "\"Tenho quinta às 18h ou sábado às 10h para a avaliação. Qual fica melhor?\""],
   ["n", "Na mentoria, esse script entra no mês 1, junto com a oferta revista."]]},
  {"tipo": "foto", "foto": P("7054507"), "foco_y": 0.45, "faixa": "ENVIE PARA QUEM RESPONDE SÓ COM O PREÇO",
   "texto": "E COMENTE CLIENTES. EU TE CHAMO NO DIRECT.", "destaque": "COMO VOCÊ RESPONDE HOJE?"},
]}

# 5) 19:10 LEGENDA, bandeira falada, pilar 1, CTA = SALVAR + CLIENTES (rosto do Liuri em cima, em todos)
legenda = {"slides": [
 {"fotos": [D("h47"), P("19664865")], "foco": [0.25, 0.4], "textos": ["Eu acho que todo dono de negócio", "devia saber de onde veio o último cliente."]},
 {"fotos": [D("h49"), P("6956293")], "foco": [0.2, 0.5], "textos": ["Foi o Instagram? O Google?", "A placa na porta? Um amigo?"]},
 {"fotos": [D("h43"), P("30672394")], "foco": [0.25, 0.3], "textos": ["Se você não sabe de onde ele veio,", "não sabe onde colocar o seu esforço."]},
 {"fotos": [D("h13"), P("4587354")], "foco": [0.3, 0.4], "textos": ["O personal posta todo dia", "e o aluno chegou pela placa da academia."]},
 {"fotos": [D("h46"), P("29807423")], "foco": [0.3, 0.5], "textos": ["A fisio paga anúncio", "e o paciente veio pelo médico do bairro."]},
 {"fotos": [D("mma"), P("32329615")], "foco": [0.6, 0.4], "textos": ["O barbeiro troca tudo no perfil", "e o cliente veio porque passou na rua."]},
 {"fotos": [D("h44"), P("5709599")], "foco": [0.45, 0.4], "textos": ["Na próxima marcação, pergunte:", "\"Como você me achou?\" E anote."]},
 {"fotos": [D("h09"), P("10155095")], "foco": [0.5, 0.4], "textos": ["Salve para lembrar amanhã", "e comente CLIENTES."]},
]}

# 6) 20:30 CONEXÃO (terça), pilar 5 com lição pilar 3, A/B dia ímpar = B "Me manda CLIENTES no direct"
assinatura = {"slides": [
  {"tipo": "foto", "foto": D("lagoa-crop"), "foco_y": 0.62, "grande": True, "arraste": True, "faixa": "SÁBADO, 7 DE NOVEMBRO",
   "texto": "CAIU UMA ASSINATURA DE 9,90 € NO MEU CELULAR. FOI ALI QUE EU ENTENDI O PLANO MENSAL."},
  {"tipo": "foto", "foto": "/tmp/d01/prova-stripe0711.png", "foco_y": 0.97, "faixa": "O PRINT",
   "texto": "16:25. \"VOCÊ RECEBEU UM PAGAMENTO DE €9.90.\"", "destaque": "ASSINATURA DA MINHA PLATAFORMA."},
  {"tipo": "foto", "foto": P("35273151"), "foco_y": 0.45, "faixa": "EM 2026",
   "texto": "EU CONSTRUÍ DUAS PLATAFORMAS DO ZERO.", "destaque": "A LISBOA MASSAGEM TEM MAIS DE 90 TERAPEUTAS."},
  {"tipo": "foto", "foto": D("h33"), "foco_y": 0.3, "faixa": "ANTES",
   "texto": "NO BRASIL, MILITAR, EU TINHA UMA LOJA DE MODA PRAIA.", "destaque": "VENDIA BEM NO VERÃO. NO RESTO DO ANO, CAÍA."},
  {"tipo": "foto", "foto": P("15228805"), "foco_y": 0.45, "faixa": "A DIFERENÇA",
   "texto": "A ASSINATURA ENTRA TODO MÊS.", "destaque": "EU NÃO PRECISO VENDER DE NOVO PARA ELA VOLTAR."},
  {"tipo": "branco", "blocos": [
   ["h", "ESTA SEMANA, TRANSFORME 1 SERVIÇO AVULSO EM PLANO."], ["esp", 8],
   ["n", "Pegue o serviço que o cliente mais repete. Junte 2 a 4 por mês, cobre no começo do mês e mande para 10 clientes antigos."],
   ["n", "Exemplo ilustrativo de uma barbearia: o corte avulso custa 18 €. O plano de 2 cortes por mês sai 32 €, pago no dia 1. Com 30 clientes no plano, 960 € já entram antes do mês começar."]]},
  {"tipo": "foto", "foto": P("5077054"), "foco_y": 0.3, "faixa": "ME MANDA CLIENTES NO DIRECT",
   "texto": "E O SERVIÇO QUE VOCÊ VAI VIRAR PLANO.", "destaque": "EU TE AJUDO A MONTAR O PREÇO."},
]}

LEGENDAS = {
 1: """Eu sei que peso 83,55 kg porque subo na balança. Você sabe quanto sobrou em novembro?

A balança do negócio são 4 números. Hoje, em 15 minutos, abra o extrato de novembro e escreva: quanto entrou, quanto saiu, quanto sobrou e quanto falta receber.

Exemplo ilustrativo de uma barbearia: entrou 3.200 €, saiu 2.100 €, sobrou 1.100 €, faltam 240 € de dois planos que ainda não pagaram.

Se você não consegue escrever os 4, o problema não é o faturamento. É que você não está vendo.

🔻 Salve e faça hoje. E comente CLIENTES que eu te chamo no direct.

#gestaofinanceira #donodenegocio #barbearia #personaltrainer #fisioterapia""",
 2: """Aos 18 eu disse: vou estar entre os melhores. Hoje eu digo: 100 mil € por mês em 2027.

Antes dos testes da Aeronáutica, eu falei em voz alta que ia ser escolhido. Passei como 13º melhor no teste físico.

Em 2026, no começo do ano, a massagem me rendia 1.500 € por mês. Em outubro, 6.965 €.

Eu creio que ainda em 2027 vou faturar 100 mil € por mês. Falo de novo em voz alta, porque é assim que eu me cobro.

A sua meta de janeiro precisa de 3 números: quanto você quer faturar, quanto cada cliente paga e quantos clientes faltam.

Exemplo ilustrativo de um personal: meta de 4.000 € por mês, plano de 160 €. São 25 alunos. Hoje ele tem 18. Faltam 7: dois por semana até o Natal.

🔻 Escreva a sua meta aqui embaixo, em número, com a palavra CLIENTES. Eu respondo cada uma no direct.

Fotos da Aeronáutica: Robério Castro Fotografia.

#metas #donodenegocio #personaltrainer #brasileirosemportugal #historiareal""",
 4: """O cliente perguntou "quanto custa?". Você perdeu ele na resposta.

Na massagem, eu tenho cliente que paga cerca de 300 € por mês, 2 a 3 vezes por semana. Ele não compra pelo preço. Quem pergunta o preço já quer comprar. O erro é mandar só o número e esperar.

Os 4 passos, com o texto para copiar:

1. Responda com uma pergunta: "Te passo já. Antes, me conta: o que você quer resolver e há quanto tempo isso te incomoda?"
2. Repita o problema dele: "Entendi: você quer voltar a correr sem dor. Para isso eu faço uma avaliação e um plano de 8 sessões."
3. Duas opções, com preço: "Avulsa, a sessão fica 45 €. O plano de 8 sessões fica 320 € e inclui a avaliação."
4. Feche com dois horários: "Tenho quinta às 18h ou sábado às 10h para a avaliação. Qual fica melhor?"

Os valores são um exemplo ilustrativo de fisioterapia. No personal, troque por avaliação e plano de treino; na barbearia, por corte avulso e plano mensal.

Na mentoria, esse script entra no mês 1, junto com a oferta revista.

🔻 Envie para quem responde só com o preço. E comente CLIENTES que eu te chamo no direct.

#vendas #fisioterapia #personaltrainer #barbearia #whatsappbusiness""",
 5: """Eu acho que todo dono de negócio devia saber de onde veio o último cliente.

Foi o Instagram? O Google? A placa na porta? Um amigo? Se você não sabe de onde ele veio, não sabe onde colocar o seu esforço.

O personal posta todo dia e o aluno chegou pela placa da academia. A fisio paga anúncio e o paciente veio pelo médico do bairro. O barbeiro troca tudo no perfil e o cliente veio porque passou na rua.

Na próxima marcação, pergunte: "Como você me achou?" E anote numa lista. Em 30 dias você sabe onde está o seu cliente.

🔻 Salve para lembrar amanhã. E comente CLIENTES que eu te chamo no direct.

Fotos da Aeronáutica: Robério Castro Fotografia.

#donodenegocio #personaltrainer #fisioterapia #barbearia #marketinglocal""",
 6: """Sábado, 7 de novembro, 16:25. Caiu uma assinatura de 9,90 € no meu celular. Foi ali que eu entendi o plano mensal.

Em 2026 eu construí duas plataformas do zero. A Lisboa Massagem tem mais de 90 terapeutas. As plataformas cobram assinatura.

Antes, no Brasil, ainda militar, eu tive uma loja de moda praia. Ela vendia bem no verão. No resto do ano, caía.

A diferença: a assinatura entra todo mês. Eu não preciso vender de novo para ela voltar.

Esta semana, transforme 1 serviço avulso em plano. Pegue o serviço que o cliente mais repete, junte 2 a 4 por mês, cobre no começo do mês e mande para 10 clientes antigos.

Exemplo ilustrativo de uma barbearia: o corte avulso custa 18 €. O plano de 2 cortes por mês sai 32 €, pago no dia 1. Com 30 clientes no plano, 960 € já entram antes do mês começar.

🔻 Me manda CLIENTES no direct com o serviço que você vai virar plano. Eu te ajudo a montar o preço.

#planomensal #donodenegocio #barbearia #personaltrainer #brasileirosemportugal""",
 7: """Dezembro começou.

Eu não esperei janeiro para mudar. Em 2026 a minha vida mudou com a minha atitude, não com uma data no calendário.

Se o seu negócio está no mesmo faturamento há meses, escolha hoje 1 coisa para fazer até o dia 31 e escreva aqui embaixo.

🔻 Comente CLIENTES junto com ela. Eu te chamo no direct.

#dezembro #donodenegocio #disciplina #brasileirosemportugal #personaltrainer""",
}
LEGENDAS[3] = None  # 14:20 T5: legenda de 30/11 (post que não saiu), ver agendamento


def run(cfg, out, script="render_faixa.py"):
    if script == "render_faixa.py":
        for sl in cfg["slides"]:
            for k in ("texto", "destaque"):
                if k in sl: sl[k] = sl[k].replace(" €", " €")
    p = f"{S}/cfg-{DIA}-{os.path.basename(out)}.json"
    json.dump(cfg, open(p, "w"), ensure_ascii=False, indent=1)
    r = subprocess.run(["python3", f"{R}/scripts/{script}", p, out], capture_output=True, text=True)
    if r.returncode:
        print(r.stdout, r.stderr); raise SystemExit(1)


def foto_unica(src, out_dir):
    """T2: 1 foto real, 1080x1350, com o preset do dono."""
    import sys; sys.path.insert(0, f"{R}/scripts")
    from preset_liuri import aplicar
    os.makedirs(out_dir, exist_ok=True)
    im = ImageOps.fit(Image.open(src).convert("RGB"), (1080, 1350), centering=(0.5, 0.5))
    aplicar(im).save(f"{out_dir}/CAPA.jpg", quality=92)


def t5_reencode(out_dir):
    """O post das 14:20 de 30/11 deu erro de mídia no Buffer e não saiu. Reencoda as mesmas imagens (JPEG baseline simples)."""
    src = f"{R}/posts/2026-11-30/liurialves-3"
    os.makedirs(out_dir, exist_ok=True)
    for f in sorted(os.listdir(src)):
        Image.open(f"{src}/{f}").convert("RGB").save(f"{out_dir}/{f}", quality=90, optimize=True)


if __name__ == "__main__":
    os.makedirs(S, exist_ok=True)
    O = lambda n: f"{R}/posts/{DIA}/liurialves-{n}"
    for n in range(1, 8):
        if os.path.isdir(O(n)): shutil.rmtree(O(n))
    run(balanca, O(1)); run(meta, O(2)); t5_reencode(O(3)); run(quanto, O(4))
    run(legenda, O(5), "render_legenda.py")
    run(assinatura, O(6)); foto_unica(D("img0410"), O(7))
    json.dump(LEGENDAS, open(f"{S}/legendas-{DIA}.json", "w"), ensure_ascii=False, indent=1)
    print("ok")
