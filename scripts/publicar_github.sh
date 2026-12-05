#!/usr/bin/env bash
# Publica as imagens do dia no GitHub mantendo o repositório leve.
# Mantém só as pastas posts/ dos últimos 4 dias e reescreve o histórico
# num único commit (as imagens antigas já foram puxadas pelo Buffer).
#
# Uso: bash scripts/publicar_github.sh
set -euo pipefail
cd "$(dirname "$0")/.."

# PROTEÇÃO (28/11/2026): este script reescreve o histórico com um commit órfão. Se o clone local estiver desatualizado,
# ele apagava do GitHub o que outra sessão publicou (foi o que derrubou os posts de 28/11). Antes de publicar:
# 1) traz de volta qualquer arquivo de posts/ ou estado/dias/ que existe no GitHub e falta aqui;
# 2) aborta se o historico.json do GitHub tiver mais posts do que o local (outra sessão publicou e este clone não tem).
git fetch -q origin main
for f in $(git ls-tree -r --name-only FETCH_HEAD -- posts estado/dias); do
  [[ -e "$f" ]] || git checkout -q FETCH_HEAD -- "$f"
done
REMOTO=$(git show FETCH_HEAD:estado/historico.json 2>/dev/null | python3 -c "import json,sys;print(len(json.load(sys.stdin)['posts']))" 2>/dev/null || echo 0)
LOCAL=$(python3 -c "import json;print(len(json.load(open('estado/historico.json'))['posts']))")
if (( REMOTO > LOCAL )); then
  echo "ABORTADO: o historico.json do GitHub tem $REMOTO posts e o local $LOCAL. Rode: git fetch origin main && git reset --hard FETCH_HEAD, refaça as mudanças e publique de novo." >&2
  exit 1
fi

LIMITE=$(date -u -d '4 days ago' +%F)
for d in posts/*/; do
  [[ -d "$d" ]] || continue
  dia=$(basename "$d")
  [[ "$dia" < "$LIMITE" ]] && rm -rf "$d"
done
LIMITE_REELS=$(date -u -d '7 days ago' +%F)
for d in reels/*/; do
  [[ -d "$d" ]] || continue
  dia=$(basename "$d")
  [[ "$dia" < "$LIMITE_REELS" ]] && rm -rf "$d"
done

git checkout -q --orphan tmp-publicacao
git add -A
git -c user.name="liurialves" -c user.email="liurialves@outlook.com" \
  commit -qm "Carrosséis $(date -u +%F)"
git branch -D main -q 2>/dev/null || true
git branch -m main
git push -f -q origin main
echo "OK: publicado em https://raw.githubusercontent.com/liurialves/carrosseis/main/posts/"
