#!/usr/bin/env bash
# Faz de novo todas as imagens deste teste, só com código (three.js no Chromium da máquina).
# Uso: bash producao/testes/2026-12-03-imagens-por-codigo/codigo/renderizar.sh PASTA_DE_TRABALHO
# A pasta de trabalho recebe uma cópia do código, o three.js e os renders; as imagens
# finais vão para a pasta imagens/ do teste.
set -euo pipefail
AQUI="$(cd "$(dirname "$0")" && pwd)"
RAIZ="$(cd "$AQUI/../../../.." && pwd)"
T="$(mkdir -p "${1:?diga a pasta de trabalho}" && cd "$1" && pwd)"
mkdir -p "$T/r3d-deps" "$T/renders"
rm -rf "$T/r3d" && cp -r "$AQUI" "$T/r3d"
if [ ! -d "$T/r3d-deps/node_modules/three" ]; then
  (cd "$T/r3d-deps" && npm init -y >/dev/null && npm i three@0.170.0 --no-audit --no-fund >/dev/null)
fi
python3 -I -m http.server 8765 --bind 127.0.0.1 --directory "$T" >/dev/null 2>&1 &
SERVIDOR=$!
trap 'kill $SERVIDOR' EXIT
sleep 1
cd "$T/r3d"
U=http://127.0.0.1:8765/r3d
node render.js "$U/folha.html" "$T/renders/folha-2x.png"
node render.js "$U/corredor.html" "$T/renders/corredor-2x.png"
node render.js "$U/corredor.html?kromo=1" "$T/renders/corredor-kromo-2x.png"
node render.js "$U/zumbi.html" "$T/renders/zumbi-2x.png"
python3 -I "$AQUI/finalizar.py" "$T/renders" "$RAIZ/producao/avatar/oficial/folha-4-vistas.png" "$AQUI/../imagens"
