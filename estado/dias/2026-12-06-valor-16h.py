"""06/12/2026, pedido do dono no chat: montar aqui o carrossel das 16:00 (valor, venda janeiro em dezembro), que a tarefa do
Darkgram não montou. Render da skill um-clique-darkgram (render.py), logo do Liuri, destaque amarelo. Fotos reais: IMG_0300
(calendário de dezembro, abas borradas) e IMG_9543 (selfie na academia). IMG_9513 saiu (close de tronco, não funcionou)."""
import sys; sys.path.insert(0, "/tmp/claude-0/dg")
from render import build_carousel
R = "/home/claude/carrosseis"
CONFIG = {
 "hook": "O aluno que some no Natal volta em fevereiro, quando volta. Venda janeiro agora, em dezembro.",
 "hook_hl": "Venda janeiro agora, em dezembro.",
 "logo_png": f"{R}/assets/logos/liuri-alves.png", "accent": "#F5C518", "logo_mode": "original",
 "slides": [
  "<strong>Passo 1.</strong> Abra a agenda e liste quem treina com você em dezembro.\n\nMarque quem tem o plano acabando em janeiro. <span class='hl'>É por eles que você começa.</span>",
  "<strong>Passo 2.</strong> Monte o pacote de janeiro a março pelo preço cheio, pago até 20/12.\n\nExemplo ilustrativo: plano de 160 € por mês, <span class='hl'>pacote de 480 €.</span>",
  "<strong>Passo 3.</strong> No lugar do desconto, dê um bônus que custa o seu tempo: uma avaliação em janeiro e um treino para as férias.\n\nNa fisioterapia, uma reavaliação. <span class='hl'>Na barbearia, a barba no 3º corte.</span>",
  "<strong>Passo 4.</strong> Mande hoje no WhatsApp:\n\n\"Oi, [nome]. Estou fechando a agenda de janeiro a março. Quem pagar até 20/12 garante o horário e a avaliação de janeiro. <span class='hl'>Reservo o seu?</span>\"",
  "<strong>Passo 5.</strong> Guarde o dinheiro na conta da empresa e tire 160 € por mês. Fevereiro e março ainda não são seus.\n\n<span class='hl'>Eu já quebrei uma loja por gastar o caixa antes da hora.</span>",
  "Quer que eu revise a sua mensagem antes de você mandar?\n\n<span class='hl'>Comente CLIENTES</span> que eu te chamo no direct.",
 ],
 "images": {"cover": "/tmp/claude-0/v16/cal.jpg", 7: "/tmp/claude-0/v16/selfie.jpg"},
}
if __name__ == "__main__":
    build_carousel(CONFIG, out_dir=f"{R}/posts/2026-12-06/liurialves-16h")
    print("ok")
