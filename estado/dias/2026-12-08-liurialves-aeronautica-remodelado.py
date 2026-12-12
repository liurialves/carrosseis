"""Pedido do dono no chat (08/12/2026): remodelar e repostar o carrossel "Eu não entrei na Aeronáutica por patriotismo.
Entrei porque precisava de dinheiro." (2 mil visualizações). Render com a skill Darkgram (render.py), só fotos reais.
Fatos: historia-liuri.md parte 1 itens 2, 3, 6, 7, 8, 10; parte 2 itens 11, 12, 13, 15, 17, 19; playbook (Lisboa Massagem do zero)."""
import sys
sys.path.insert(0, "/root/.claude/skills/synced/e01df20c-de28-4a9e-90e8-525c5bbad762_6fda572c-ae22-45da-a3c4-2bf0d4b6cb62/um-clique-darkgram/references")
from render import build_carousel
R = "/home/claude/carrosseis"
def s(a, b, hl): return f"<strong>{a}</strong><br><br>{b}<br><br><span class='hl'>{hl}</span>"
CONFIG = {
  "hook": "Eu não entrei na Aeronáutica por patriotismo. Entrei porque precisava de dinheiro.",
  "hook_hl": "precisava de dinheiro.",
  "logo_png": f"{R}/assets/logos/liuri-alves.png",
  "slides": [
    s("Aos 18 anos eu perdi os dois empregos ao mesmo tempo. Eu e a minha namorada vendíamos água na praia, com uma bicicleta enferrujada.",
      "O quartel pagava todo mês, com data certa.", "Eu entrei pela conta que precisava pagar."),
    s("Antes dos testes eu disse a ela: vou ser escolhido, vou estar entre os melhores e a gente vai mudar de vida.",
      "Passei no teste físico como o 13º melhor.", "Eu decidi antes de ter qualquer resultado."),
    s("Quarentena de mais de 40 dias longe da família. Grito, correria, cama perfeita, barba feita e farda engraxada todo dia.",
      "Ninguém perguntava se você estava com vontade.", "Disciplina é rotina chata repetida. Só isso."),
    s("No dia da formatura eu pedi a minha namorada em casamento, no meio da tropa.",
      "Hoje ela é a minha esposa e a mãe dos meus filhos.", "Eu não estava aguentando aquilo só por mim."),
    s("Depois de 4 anos eu pedia autorização até para tirar férias. Saí.",
      "Vim para Portugal sozinho, com 300 €. Restaurante, clube de madrugada, Uber.", "A farda ficou no Brasil. A disciplina veio comigo."),
    s("Hoje eu vivo de trazer cliente para negócio de serviço, com página e anúncio. E construí a Lisboa Massagem do zero.",
      "Ninguém em Portugal quis saber o que eu fui no Brasil.", "Aqui só conta o que você entrega."),
    s("E você? Espera ter vontade para postar, para chamar o cliente antigo, para rever o preço.",
      "No quartel ninguém esperava vontade. Fazia.", "Você não está sem motivação. Está sem obrigação, e o seu faturamento mostra isso todo mês."),
    s("Se você trabalha pesado, sustenta uma casa e quer um negócio que não dependa do seu humor, segue o perfil.",
      "Comente CLIENTES que eu te mostro por onde começar.", "Eu comecei pela conta que precisava pagar. Você começa pela sua."),
  ],
  "images": {"cover": "/tmp/claude-0/aero/41.jpg", 2: "/tmp/claude-0/aero/44.jpg", 5: "/tmp/claude-0/aero/26.jpg",
             7: f"{R}/assets/foto-perfil-liuri.jpg", 8: f"{R}/assets/fotos-liuri/selfie-sem-camisa-serio.jpg",
             9: f"{R}/assets/fotos-liuri/dunas-punhos-camisa-preta-2.jpg"},
}
if __name__ == "__main__":
    out = f"{R}/posts/2026-12-08/liurialves-aeronautica-v2"
    build_carousel(CONFIG, out_dir=out); print("ok")
