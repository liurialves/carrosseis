# Formato Clássico (@liurialves) — intercalado com o Formato Kênia (dono, 12/12/2026)

**20/12/2026 (dono): NOVOS HORÁRIOS dos 2 carrosséis do @liurialves feitos pela rotina: ALCANCE 12:00 (antes 15:00) e CONFRONTO 18:00 (antes 21:00). Só em 24 e 31/12/2026: 15:00 e 20:00. Motivo: 28 carrosséis do Dark Creator, até 31/12, saem às 15:00 e 21:00 (24 e 31/12: 12:00 e 17:00) e não aparecem no Buffer antes de publicados. Nunca agendar nesses horários nem mexer nesses posts. Pastas e specs continuam com -1500 e -2100; o campo horario leva a hora nova. Os dois posts em Formato Kênia (texto atual da tarefa).**

Molde: o carrossel "Eu não entrei na Aeronáutica por patriotismo. Entrei porque precisava de dinheiro." (08/12/2026, 2,1 mil
visualizações, 77 curtidas, 14 comentários; prints do dono em 12/12). O dono pediu para intercalar com o Formato Kênia.

## Alternância
- Todo dia: **15:00 = Formato Clássico** (papel de ALCANCE: gancho contraditório, corpo aplicável, CTA de envio/salvamento ou
  CLIENTES) e **21:00 = Formato Kênia** (confronto + conversão, ou história pessoal quando o dono pedir).
  Assim o feed alterna Clássico, Kênia, Clássico, Kênia.

## Visual (não mudar)
- Capa: foto real do Liuri ocupando ~56% de cima, escurecendo até o preto; no meio, **dois tracinhos com a logo LA + LIURI ALVES
  entre eles** (pedido do dono: só a logo/nome entre os tracinhos, nada mais); título em letra condensada (Bebas) maiúscula,
  branco, com o golpe final em amarelo.
- Fatias: **foto real em todas** (cada fatia uma foto diferente do Liuri), escurecendo até o preto; texto em 3 blocos:
  frase em negrito branco, frase normal branca e frase de impacto em amarelo. **Sem logo no topo das fatias.**
- 1 capa + 7 a 8 fatias. Última fatia com CTA (Comente CLIENTES e/ou segue o @liurialves).
- Gerar com: `python3 scripts/render_formato_classico.py spec.json` (spec: saida, hook, hook_hl, slides [[negrito, normal,
  amarelo], ...], images {"cover": foto, "2": foto, ... "9": foto}). Olhar a prancha.jpg antes de publicar.
- Saída: posts/AAAA-MM-DD/classico-1500 (CAPA.jpg, fatia-1..). Histórico: formato "classico".
- Fotos: reais, rosto visível, sem criança na capa; não repetir a foto da capa em 7 dias; as fatias podem reaproveitar fotos de
  bastidor (assets/fotos-liuri, Drive fotos e historia-portugal). Crédito "Robério Castro Fotografia" na legenda quando usar -WM.
