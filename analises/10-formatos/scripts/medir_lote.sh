#!/bin/bash
# Baixa do Drive, mede frame a frame (todos os frames) e transcreve cada vídeo da lista. Uso: PASTA=/algum/lugar bash analises/10-formatos/scripts/medir_lote.sh
# Não use dentro do repositório (os vídeos são de terceiros e pesados). Criado em 26/12/2026.
cd /home/user/Canal-Historias-Roblox
S=${PASTA:?defina PASTA com lista.txt (id|canal|id_do_drive por linha)}
mkdir -p $S/videos $S/medidas
while IFS="|" read -r id canal drive <&3; do
  v=$S/videos/$id.mp4; m=$S/medidas/$id
  [ -s $m-pronto ] && continue
  [ -s $v ] || python3 -I ferramentas/drive.py baixar $drive $v > /dev/null < /dev/null || { echo "$id FALHOU download"; continue; }
  python3 -I ferramentas/quadro_a_quadro.py $v $m-quadros.csv > $m-log.txt 2>&1 < /dev/null && \
  python3 -I ferramentas/quadro_a_quadro.py --planos $m-quadros.csv $m-planos.csv >> $m-log.txt 2>&1 || { echo "$id FALHOU frames"; continue; }
  python3 -I ferramentas/transcrever_local.py $v $m-fala.json >> $m-log.txt 2>&1 || { echo "$id FALHOU fala"; continue; }
  echo ok > $m-pronto; echo "$id pronto $(date +%H:%M)"
done 3< $S/lista.txt
echo FIM
