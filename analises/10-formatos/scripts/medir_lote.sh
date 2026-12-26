#!/bin/bash
# Baixa do Drive, mede frame a frame (todos os frames) e transcreve cada vídeo da lista.
# Uso: PASTA=/algum/lugar bash analises/10-formatos/scripts/medir_lote.sh
# Não use dentro do repositório (os vídeos são de terceiros e pesados). Criado em 26/12/2026.
# Bíblia padrão (26/12/2026): R25 o caminho do repositório sai do próprio script (sem caminho fixo); R14 a lista tem de
# existir, um marcador "pronto" só vale se tiver o hash do vídeo e a versão dos programas atuais, e o fim diz quantos
# ficaram pendentes e sai com erro se faltar algum; pastas com espaço funcionam.
set -u
RAIZ="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../.." && pwd)"
S="${PASTA:?defina PASTA com lista.txt (id|canal|id_do_drive por linha)}"
[ -s "$S/lista.txt" ] || { echo "não achei $S/lista.txt"; exit 2; }
mkdir -p "$S/videos" "$S/medidas"
VERSAO="$(cd "$RAIZ" && git log -1 --format=%h -- ferramentas/quadro_a_quadro.py ferramentas/transcrever_local.py ferramentas/biblia_comum.py 2>/dev/null || echo sem-git)"
total=0; feitos=0; falhas=()
while IFS="|" read -r id canal drive <&3; do
  [ -z "$id" ] && continue
  total=$((total+1))
  v="$S/videos/$id.mp4"; m="$S/medidas/$id"
  [ -s "$v" ] || python3 -I "$RAIZ/ferramentas/drive.py" baixar "$drive" "$v" > /dev/null < /dev/null || { falhas+=("$id: download"); continue; }
  marca="$(sha256sum "$v" | cut -c1-16) $VERSAO"
  if [ -s "$m-pronto" ] && [ "$(cat "$m-pronto")" = "$marca" ]; then feitos=$((feitos+1)); continue; fi
  rm -f "$m-pronto"
  python3 -I "$RAIZ/ferramentas/quadro_a_quadro.py" "$v" "$m-quadros.csv" > "$m-log.txt" 2>&1 < /dev/null && \
  python3 -I "$RAIZ/ferramentas/quadro_a_quadro.py" --planos "$m-quadros.csv" "$m-planos.csv" >> "$m-log.txt" 2>&1 < /dev/null || { falhas+=("$id: frames"); continue; }
  python3 -I "$RAIZ/ferramentas/transcrever_local.py" "$v" "$m-fala.json" >> "$m-log.txt" 2>&1 < /dev/null || { falhas+=("$id: fala"); continue; }
  echo "$marca" > "$m-pronto"; feitos=$((feitos+1)); echo "$id pronto $(date +%H:%M)"
done 3< "$S/lista.txt"
echo "FIM: $feitos de $total prontos"
if [ ${#falhas[@]} -gt 0 ]; then printf 'PENDENTE: %s\n' "${falhas[@]}"; exit 1; fi
