#!/bin/bash
# Render do S11: cada trabalhador pega o próximo pedaço livre (pasta trava/). Máquina toda liberada (pedido do usuário, 20/12). Uso: fatia.sh NOME
export PATH=/usr/bin:/bin:$PATH
R=C:/Users/Pichau/Desktop/Projetos/Kromo3D/render-s11
B="/c/Program Files/Blender Foundation/Blender 5.3/blender.exe"
cd $R
for modo in OPTIX CUDA; do
  mkdir trava/subida-$modo 2>/dev/null && "$B" -b cena-s11-leve.blend --python subida.py -- $R/quadros todos >> render-$1.log 2>&1
  for faixa in "1 320" "321 640" "641 960" "961 1280" "1281 1600" "1601 1925" "2010 2330" "2331 2650" "2651 2970" "2971 3290" "3291 3648"; do
    mkdir "trava/${faixa/ /-}-$modo" 2>/dev/null || continue
    "$B" -b cena-s11-leve.blend --python lote.py -- $R/quadros 24 $faixa $modo >> render-$1.log 2>&1
  done
done
echo FIM >> render-$1.log
