# Formato Kênia (@liurialves) — 21:00 (desde 12/12 intercalado: 15:00 no Formato Clássico, ver estado/formato-classico.md)

**20/12/2026 (dono): NOVOS HORÁRIOS dos 2 carrosséis do @liurialves feitos pela rotina: ALCANCE 12:00 (antes 15:00) e CONFRONTO 18:00 (antes 21:00). Só em 24 e 31/12/2026: 15:00 e 20:00. Motivo: 28 carrosséis do Dark Creator, até 31/12, saem às 15:00 e 21:00 (24 e 31/12: 12:00 e 17:00) e não aparecem no Buffer antes de publicados. Nunca agendar nesses horários nem mexer nesses posts. Pastas e specs continuam com -1500 e -2100; o campo horario leva a hora nova. Os dois posts em Formato Kênia (texto atual da tarefa).**

Pedido do dono em 11/12/2026: estes são os ÚNICOS carrosséis do dia (o Darkgram e os posts das 12:00, 14:00 e 20:00 saíram; o Reels das 19:00 é só roteiro). Todo dia saem 2 carrosséis no formato dos carrosséis da @keniabittencourtt, adaptados ao nicho dele, às 15:00 e às 21:00 (Lisboa). Ganchos SEMPRE polêmicos, contraditórios e agressivos.

## Visual (não mudar)
- Uma única foto real do Liuri por carrossel, ocupando o slide inteiro; os slides mudam só o recorte (largo, médio, perto). Rosto visível no terço de cima, caixas no peito, nunca em cima do rosto.
- Texto em caixas brancas retas, fonte serifada Lora, tinta quase preta; palavra-chave em vermelho (marcar com *asteriscos*).
- Penúltimo slide: retenção ("dá 2 toques na tela ❤️", "salva antes de continuar", etc.).
- Último slide: foto escurecida (0,42), frase em branco com sombra + caixa branca com o CTA.
- Pode ter enquete desenhada (bloco "enquete") quando o conteúdo ensinar stories.
- Gerar com: python3 scripts/render_formato_kenia.py spec.json (exemplos: estado/kenia/exemplo-2026-12-11.json para o das 15:00 e estado/kenia/2026-12-11-2100.json para o das 21:00, o nível de agressividade certo). As larguras das caixas se ajustam sozinhas. Olhar a prancha.jpg antes de publicar.

## Estratégia
- 15:00 ALCANCE (não seguidores): gancho CONTRADITÓRIO, que vai contra o que o mercado repete ("Postar todo dia está afundando o seu negócio.", "Desconto não traz cliente. Traz cliente ruim."). Corpo em passo a passo curto e aplicável no estilo "faça isso..." (uma frase por caixa). CTA de envio ou salvamento ("Envia para o amigo que ainda faz isso"). 7 a 9 slides.
- 21:00 CONFRONTO + CONVERSÃO: gancho AGRESSIVO que acusa o leitor e dói (nível do TOM da tarefa Plano 100k), o Liuri entra como prova (só fatos de estado/historia-liuri.md e da lista de prova social), lição dura e "Comente *CLIENTES*". 6 a 8 slides.
- Teste da capa: dói? o leitor pensa "é comigo"? contradiz algo que ele acredita? tem golpe final? Se não, reescreve.
- Limites: agressivo contra comportamentos e mitos, nunca contra pessoas reais, grupos ou clientes; sem palavrão, gíria, promessa de faturamento ou fato inventado; usar "extra", nunca "bico"; não repetir "não depender de indicação".

## Correção do dono (11/12/2026): nada de "fofo"
- A primeira versão do 21:00 ("Você chama de liberdade trabalhar 12 horas..." com foto sorrindo no miradouro) foi REPROVADA por ser fofa. O padrão aprovado é estado/kenia/2026-12-11-2100.json: capa de contradição que choca ("Trabalhar duro é exatamente o que está te mantendo pobre.") e TODOS os slides no mesmo nível, sem amaciar no meio: frases curtas que cutucam ("Parabéns. Você virou a peça mais barata da sua própria empresa.", "Esforço não paga boleto."), pergunta que dói antes do CTA ("Se você sumir 30 dias, o seu negócio sobrevive?") e golpe final no último slide.
- A capa tem de fazer a pessoa parar e querer deslizar: uma afirmação que parece errada ou ofensiva à primeira leitura e que o carrossel prova.
- Foto: expressão séria ou intensa, olhos abertos e olhando firme. Nada de foto sorrindo, de olhos fechados ou semicerrados, ou com cara de passeio, nos posts de confronto. Antes de usar, olha o rosto ampliado.

## Fotos
- Pastas do Drive: fotos/historia-portugal (1IJ33gS48q2OxlpBzNcJg51U_0xTmoppe) e fotos (1K4KOqLK6tOCobjrpUVqCEZ-v686CwSpz). Preferir retrato em plano médio, ele de frente, sem outra pessoa no recorte; criança nunca na capa.
- Não repetir a mesma foto nos 2 posts do dia nem em 7 dias (ver historico.json, formato "kenia").
- Baixar com download_file_content (o arquivo fica salvo em /tmp/claude-tool-results/...), olhar, e calcular os recortes 4:5 [x0, y0, largura] em pixels.

## Publicação
- Se refizer um post que já estava publicado no GitHub (mesmo caminho), use no upload_asset o link fixado no commit (https://raw.githubusercontent.com/liurialves/carrosseis/<sha do commit>/posts/...), porque o link com main pode devolver a versão antiga por alguns minutos.
- Salvar em posts/AAAA-MM-DD/kenia-1500 e posts/AAAA-MM-DD/kenia-2100 (CAPA.jpg, fatia-1..).
- Registrar em estado/historico.json (formato "kenia", horario, gancho, tema, foto) e publicar com bash scripts/publicar_github.sh; conferir 200 em https://raw.githubusercontent.com/liurialves/carrosseis/main/posts/AAAA-MM-DD/kenia-1500/CAPA.jpg.
- Buffer: primeiro upload_asset (url = cada imagem raw.githubusercontent, name com .jpg) e usar os ids devolvidos em assets; depois organização 6a7f1a6904f03a7114bc637d, canal 6ac788306a5c39ccb6502999, create_post mode customScheduled, schedulingType automatic, dueAt 15:00 e 21:00 de Lisboa com o offset certo, metadata.instagram {type: post, shouldShareToFeed: true}, imagens na ordem com alt text, legenda com gancho na 1ª linha, 2 a 3 parágrafos curtos, CTA e 5 hashtags. Sem isAiGenerated (só fotos reais).
