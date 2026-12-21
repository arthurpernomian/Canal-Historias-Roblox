#!/bin/bash
# Render do S11 em 1080x1920: cada trabalhador pega o próximo pedaço livre (pasta trava-1080/). Uso: fatia-1080.sh NOME (um por Blender)
# Quadros prontos são pulados; a 2ª volta repete o que a 1ª deixou para trás (Blender caído). Para retomar do zero, esvaziar trava-1080/.
export PATH=/usr/bin:/bin:$PATH
R=C:/Users/Pichau/Desktop/Projetos/Kromo3D/render-s11
C=C:/Users/Pichau/Desktop/Projetos/Kromo3D/Canal-Historias-Roblox/producao/3d/s11-rolo
B="/c/Program Files/Blender Foundation/Blender 5.3/blender.exe"
Q=$R/quadros-1080
cd $R; mkdir -p quadros-1080 trava-1080
for volta in 1 2; do
  for s in refaz2 refaz subida; do
    mkdir trava-1080/$s-$volta 2>/dev/null && "$B" -b cena-s11-leve.blend --python $C/$s.py -- $Q todos 150 >> r1080-$1.log 2>&1
  done
  for faixa in "1 320" "321 640" "641 943" "1061 1500" "1501 1925" "2010 2330" "2331 2715" "2813 3130" "3131 3430" "3497 3648"; do
    mkdir "trava-1080/${faixa/ /-}-$volta" 2>/dev/null || continue
    "$B" -b cena-s11-leve.blend --python $C/lote.py -- $Q 24 $faixa OPTIX - 150 >> r1080-$1.log 2>&1
  done
done
echo "FIM $(date +%H:%M)" >> r1080-$1.log
