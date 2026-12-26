"""06/12/2026, pedido do dono no chat: molde "Regra do caderno preto" (banco-de-ideias.md) hoje às 22:00, SEM IA ("esquece o IA
para sempre"). Autoridade real com fonte: Pennebaker & Beall (1986), 46 estudantes, 15 min em 4 dias seguidos, menos visitas ao
centro de saúde nos 6 meses seguintes (Harvard Health, 'Writing about emotions may ease stress and trauma'). Exclamação liberada
pelo dono só na capa e na virada deste formato. Fotos reais: IMG_9332 (capa) e IMG_9331 (CTA)."""
import sys; sys.path.insert(0, "/tmp/claude-0/dg")
from render import build_carousel
R = "/home/claude/carrosseis"
CONFIG = {
 "hook": "Um psicólogo pediu a estudantes que escrevessem 15 minutos por dia. Nos 6 meses seguintes, foram menos ao médico!",
 "hook_hl": "foram menos ao médico!",
 "logo_png": f"{R}/assets/logos/liuri-alves.png", "accent": "#F5C518", "logo_mode": "original",
 "slides": [
  "O psicólogo é o americano James Pennebaker. Em 1986, ele pediu a 46 estudantes que escrevessem 15 minutos por dia, 4 dias seguidos.\n\nQuem escreveu sobre o que mais pesava <span class='hl'>foi menos ao centro de saúde nos 6 meses seguintes.</span>",
  "Escrever obriga você a olhar para o que evita.\n\nNo negócio acontece o mesmo: <span class='hl'>quem não escreve os números decide por impressão.</span>",
  "Pegue um caderno e o extrato do mês. Meia hora, sozinho, com o celular longe.\n\n<span class='hl'>Responda 3 perguntas.</span>",
  "<strong>1. Onde o meu negócio está?</strong>\n\nQuanto entrou, quanto saiu, quanto sobrou e <span class='hl'>quanto falta receber de novembro.</span>",
  "<strong>2. Onde ele deveria estar?</strong>\n\nO faturamento e a agenda que você quer em março. <span class='hl'>Escreva o número, sem arredondar para baixo.</span>",
  "<strong>3. O que aconteceu?</strong>\n\nDe onde veio cada cliente, quem parou e por quê. <span class='hl'>Sem culpar o mercado.</span>",
  "Depois, o plano de 3 meses. Mês 1: oferta clara e perfil que diz o que você faz. Mês 2: uma campanha no ar e a mensagem de follow-up pronta.\n\nMês 3: <span class='hl'>chamar de volta os clientes antigos.</span>",
  "E a regra! A cada 15 dias, abra o caderno e responda: o que me trouxe cliente? Onde eu perdi dinheiro?\n\n<span class='hl'>O que eu ajusto amanhã?</span>",
  "Quer o modelo da página do caderno?\n\n<span class='hl'>Comente CLIENTES</span> que eu te mando no direct.",
 ],
 "images": {"cover": "/tmp/claude-0/v16/c1.jpg", 10: "/tmp/claude-0/v16/c2.jpg"},
}
if __name__ == "__main__":
    import os
    from PIL import Image
    out = f"{R}/posts/2026-12-06/liurialves-22h"
    build_carousel(CONFIG, out_dir=out)
    for f in sorted(os.listdir(out)):
        if f.endswith(".png"):
            Image.open(f"{out}/{f}").convert("RGB").save(f"{out}/{f[:-4]}.jpg", quality=92); os.remove(f"{out}/{f}")
    print("ok")
